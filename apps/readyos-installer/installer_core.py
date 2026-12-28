#!/usr/bin/env python3
"""Read-only storage discovery and conservative Archinstall plan generation.

This module never executes partitioning or formatting commands. It only turns
a previously inspected disk layout into a reviewed Archinstall JSON plan.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import uuid
from dataclasses import dataclass, replace
from typing import Any

MIB = 1024 * 1024
GIB = 1024 * MIB
ROOT_MIN = 40 * GIB


class PlanError(ValueError):
    """Raised when a disk layout cannot be handled without guessing."""


@dataclass(frozen=True)
class Partition:
    number: int
    path: str
    start: int
    size: int
    fs_type: str
    name: str
    flags: tuple[str, ...] = ()
    mounted_at: tuple[str, ...] = ()

    @property
    def end(self) -> int:
        return self.start + self.size

    @property
    def is_esp(self) -> bool:
        return "esp" in {x.lower() for x in self.flags}


@dataclass(frozen=True)
class FreeSpace:
    start: int
    size: int

    @property
    def end(self) -> int:
        return self.start + self.size


@dataclass(frozen=True)
class DiskLayout:
    device: str
    size: int
    table: str | None
    sector_size: int
    model: str
    serial: str
    partitions: tuple[Partition, ...] = ()
    free_spaces: tuple[FreeSpace, ...] = ()
    removable: bool = False
    read_only: bool = False
    current_system_disk: bool = False

    @property
    def has_partitions(self) -> bool:
        return bool(self.partitions)

    @property
    def existing_esps(self) -> tuple[Partition, ...]:
        return tuple(p for p in self.partitions if p.is_esp)

    @property
    def contains_windows(self) -> bool:
        return any(
            p.fs_type.lower() == "ntfs"
            or "msftdata" in {x.lower() for x in p.flags}
            for p in self.partitions
        )


def _bytes(value: str) -> int:
    match = re.fullmatch(r"([0-9]+)(?:B)?", value.strip())
    if not match:
        raise PlanError(f"Unexpected byte size from parted: {value!r}")
    return int(match.group(1))


def _partition_path(device: str, number: int) -> str:
    name = device.rsplit("/", 1)[-1]
    separator = "p" if name[-1:].isdigit() else ""
    return f"{device}{separator}{number}"


def parse_parted_machine(
    device: str,
    output: str,
    *,
    model: str = "",
    serial: str = "",
    removable: bool = False,
    read_only: bool = False,
    current_system_disk: bool = False,
) -> DiskLayout:
    """Parse machine output from a read-only parted print-free operation."""
    disk_header: list[str] | None = None
    partitions: list[Partition] = []
    free_spaces: list[FreeSpace] = []

    for raw in output.splitlines():
        line = raw.strip()
        if not line or line == "BYT;":
            continue
        if not line.endswith(";"):
            raise PlanError(f"Malformed parted machine row: {line!r}")
        fields = line[:-1].split(":")
        if fields[0] == device:
            disk_header = fields
            continue

        lowered = [field.strip().lower() for field in fields]
        if "free" in lowered:
            index = lowered.index("free")
            if index < 3:
                raise PlanError(f"Malformed free-space row: {line!r}")
            start = _bytes(fields[index - 3])
            size = _bytes(fields[index - 1])
            if size > 0:
                free_spaces.append(FreeSpace(start, size))
            continue

        if fields[0].isdigit():
            if len(fields) < 4:
                raise PlanError(f"Malformed partition row: {line!r}")
            number = int(fields[0])
            start = _bytes(fields[1])
            size = _bytes(fields[3])
            fs_type = fields[4].strip() if len(fields) > 4 else ""
            name = fields[5].strip() if len(fields) > 5 else ""
            flags = tuple(
                x.strip().lower()
                for x in (fields[6] if len(fields) > 6 else "").split(",")
                if x.strip()
            )
            partitions.append(
                Partition(
                    number=number,
                    path=_partition_path(device, number),
                    start=start,
                    size=size,
                    fs_type=fs_type,
                    name=name,
                    flags=flags,
                )
            )

    if disk_header is None or len(disk_header) < 6:
        raise PlanError(f"Could not read the parted disk header for {device}")

    total_size = _bytes(disk_header[1])
    sector_size = int(disk_header[3]) if disk_header[3].isdigit() else 512
    table = disk_header[5].strip().lower() or None

    # Some blank disks have no partition label, so parted reports no free rows.
    # Treat the device as free only if there are no existing partitions.
    if not partitions and not free_spaces and table in (None, "", "unknown"):
        start = MIB
        usable_end = total_size - MIB
        if usable_end > start:
            free_spaces.append(FreeSpace(start, usable_end - start))

    return DiskLayout(
        device=device,
        size=total_size,
        table=table,
        sector_size=sector_size,
        model=model.strip(),
        serial=serial.strip(),
        partitions=tuple(partitions),
        free_spaces=tuple(sorted(free_spaces, key=lambda x: x.start)),
        removable=removable,
        read_only=read_only,
        current_system_disk=current_system_disk,
    )


def _size_object(value: int, sector_size: int = 512) -> dict[str, Any]:
    return {
        "value": int(value),
        "unit": "B",
        "sector_size": {"value": int(sector_size), "unit": "B"},
    }


def _partition(
    *,
    status: str,
    start: int,
    size: int,
    fs_type: str,
    mountpoint: str | None,
    flags: list[str] | None = None,
    dev_path: str | None = None,
    btrfs: list[dict[str, str]] | None = None,
    mount_options: list[str] | None = None,
    sector_size: int = 512,
) -> dict[str, Any]:
    return {
        "obj_id": str(uuid.uuid4()),
        "status": status,
        "type": "primary",
        "start": _size_object(start, sector_size),
        "size": _size_object(size, sector_size),
        "fs_type": fs_type,
        "mountpoint": mountpoint,
        "mount_options": list(mount_options or []),
        "flags": list(flags or []),
        "btrfs": list(btrfs or []),
        "dev_path": dev_path,
    }


def build_archinstall_config(
    disk: DiskLayout,
    free_space: FreeSpace,
    *,
    username: str,
    hostname: str,
    recovery_gib: int = 32,
    encrypted: bool = False,
    keyboard: str = "it",
    locale: str = "it_IT.UTF-8",
    timezone: str = "Europe/Rome",
) -> dict[str, Any]:
    """Build a no-wipe UEFI/GPT plan from one confirmed free-space range."""
    if disk.removable or disk.read_only or disk.current_system_disk:
        raise PlanError("This device is removable, read-only or hosts the live system.")
    if not re.fullmatch(r"[a-z_][a-z0-9_-]{0,30}", username):
        raise PlanError("Username must use lowercase letters, digits, _ or -.")
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9.-]{0,62}", hostname):
        raise PlanError("Hostname is invalid.")
    if disk.table not in (None, "", "unknown", "gpt"):
        raise PlanError("The first installer preview supports GPT disks only.")
    if recovery_gib < 16 or recovery_gib > 512:
        raise PlanError("Recovery partition size must be between 16 and 512 GiB.")
    if free_space not in disk.free_spaces:
        raise PlanError("The selected free-space range does not belong to this disk.")
    if free_space.start < MIB or free_space.size < ROOT_MIN + 16 * GIB:
        raise PlanError("The selected free-space range is too small or starts in reserved sectors.")

    esps = disk.existing_esps
    if disk.has_partitions and len(esps) != 1:
        raise PlanError(
            "Existing disks must have exactly one recognizable EFI System Partition. "
            "No existing partition will be changed to create one."
        )
    if disk.has_partitions and not esps:
        raise PlanError("An existing disk without an EFI System Partition is not eligible for automatic installation.")
    if free_space.size < ROOT_MIN + recovery_gib * GIB:
        raise PlanError("Not enough unallocated space for the system and recovery partitions.")

    sector_size = disk.sector_size or 512
    start = ((free_space.start + MIB - 1) // MIB) * MIB
    recovery_size = recovery_gib * GIB
    root_size = ((free_space.end - start - recovery_size) // MIB) * MIB
    recovery_start = start + root_size
    recovery_size = free_space.end - recovery_start

    if root_size < ROOT_MIN or recovery_size < recovery_gib * GIB:
        raise PlanError("The selected free-space range cannot fit aligned system and recovery partitions.")

    partitions: list[dict[str, Any]] = []
    if esps:
        esp = esps[0]
        if any(mount in ("/", "/boot", "/boot/efi") for mount in esp.mounted_at):
            raise PlanError("The selected EFI partition is already mounted by the current environment.")
        partitions.append(
            _partition(
                status="existing",
                start=esp.start,
                size=esp.size,
                fs_type="fat32",
                mountpoint="/boot",
                flags=["esp"],
                dev_path=esp.path,
                sector_size=sector_size,
            )
        )
    else:
        if disk.has_partitions:
            raise PlanError("Refusing to create or replace an EFI System Partition on a non-empty disk.")
        esp_size = GIB
        if root_size < ROOT_MIN + esp_size:
            raise PlanError("The blank disk is too small after reserving the EFI partition.")
        partitions.append(
            _partition(
                status="create",
                start=start,
                size=esp_size,
                fs_type="fat32",
                mountpoint="/boot",
                flags=["esp"],
                sector_size=sector_size,
            )
        )
        start += esp_size
        root_size = ((free_space.end - start - recovery_size) // MIB) * MIB
        recovery_start = start + root_size
        recovery_size = free_space.end - recovery_start
        if root_size < ROOT_MIN:
            raise PlanError("The blank disk is too small for the system and recovery partitions.")

    root_id = str(uuid.uuid4())
    recovery_id = str(uuid.uuid4())
    partitions.append(
        _partition(
            status="create",
            start=start,
            size=root_size,
            fs_type="btrfs",
            mountpoint=None,
            mount_options=["compress=zstd"],
            btrfs=[
                {"name": "@", "mountpoint": "/"},
                {"name": "@home", "mountpoint": "/home"},
                {"name": "@snapshots", "mountpoint": "/.snapshots"},
                {"name": "@log", "mountpoint": "/var/log"},
            ],
            sector_size=sector_size,
        )
    )
    partitions[-1]["obj_id"] = root_id
    partitions.append(
        _partition(
            status="create",
            start=recovery_start,
            size=recovery_size,
            fs_type="btrfs",
            mountpoint="/var/lib/readyos-recovery",
            mount_options=["compress=zstd", "noauto"],
            sector_size=sector_size,
        )
    )
    partitions[-1]["obj_id"] = recovery_id

    disk_config: dict[str, Any] = {
        "config_type": "manual_partitioning",
        "device_modifications": [
            {
                "device": disk.device,
                "wipe": False,
                "partitions": partitions,
            }
        ],
    }
    if encrypted:
        disk_config["disk_encryption"] = {
            "encryption_type": "luks",
            "partitions": [root_id, recovery_id],
            "lvm_volumes": [],
        }

    return {
        "archinstall-language": "English",
        "script": "guided",
        "silent": True,
        "debug": False,
        "disk_config": disk_config,
        "bootloader_config": {
            "bootloader": "Grub",
            "uki": False,
            "removable": True,
        },
        "locale_config": {
            "kb_layout": keyboard,
            "sys_lang": locale,
            "sys_enc": "UTF-8",
        },
        "timezone": timezone,
        "hostname": hostname,
        "kernels": ["linux"],
        "network_config": {"type": "nm"},
        "packages": [
            "plasma-desktop", "plasma-workspace", "sddm",
            "dolphin", "konsole", "kate", "ark",
            "spectacle", "gwenview", "vlc", "kcalc",
            "systemsettings", "plasma-systemmonitor",
            "networkmanager", "bluez", "bluez-utils", "bluedevil",
            "plasma-keyboard", "plasma-firewall", "firewalld",
            "pipewire", "pipewire-audio", "pipewire-pulse", "wireplumber",
            "alsa-utils", "xdg-user-dirs", "xdg-desktop-portal",
            "xdg-desktop-portal-kde", "noto-fonts", "noto-fonts-emoji",
            "wine", "libreoffice-fresh", "libreoffice-fresh-it", "rust",
            "btrfs-progs", "cryptsetup", "snapper", "snap-pac",
        ],
        "services": [
            "NetworkManager.service", "bluetooth.service", "sddm.service",
        ],
        "ntp": True,
    }



def list_disk_layouts() -> list[DiskLayout]:
    """Inspect candidate disks using read-only lsblk and parted commands."""
    if not shutil.which("lsblk") or not shutil.which("parted"):
        raise PlanError("lsblk and parted are required for disk inspection.")

    command = [
        "lsblk", "--json", "--bytes",
        "--output",
        "PATH,NAME,SIZE,TYPE,FSTYPE,PARTTYPE,PARTFLAGS,PARTUUID,PARTLABEL,"
        "MOUNTPOINTS,RO,RM,MODEL,SERIAL,TRAN,PTTYPE",
    ]
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=10, check=True
        )
        tree = json.loads(result.stdout)
    except (OSError, subprocess.SubprocessError, json.JSONDecodeError) as error:
        raise PlanError(f"Unable to inspect disks: {error}") from error

    layouts: list[DiskLayout] = []
    for item in tree.get("blockdevices", []):
        if item.get("type") != "disk" or not item.get("path"):
            continue
        path = str(item["path"])
        if path.startswith(("/dev/loop", "/dev/ram", "/dev/zram")):
            continue
        if bool(item.get("rm")) or bool(item.get("ro")):
            continue

        children = item.get("children") or []
        mounted_current = any(
            mount in ("/", "/boot", "/boot/efi", "/run/archiso/bootmnt")
            for child in children
            for mount in (child.get("mountpoints") or [])
            if mount
        )
        if mounted_current:
            continue

        model = str(item.get("model") or "").strip()
        serial = str(item.get("serial") or "").strip()
        removable = bool(item.get("rm"))
        read_only = bool(item.get("ro"))
        parted_command = ["parted", "--machine", "--script", path, "unit", "B", "print", "free"]

        try:
            parted = subprocess.run(
                parted_command, capture_output=True, text=True, timeout=10, check=True
            )
            layout = parse_parted_machine(
                path,
                parted.stdout,
                model=model,
                serial=serial,
                removable=removable,
                read_only=read_only,
            )
        except subprocess.CalledProcessError:
            # A disk with no partition table may make parted exit non-zero.
            # Accept it as blank only if lsblk independently reports no child
            # partitions and no partition table.
            if children or item.get("pttype"):
                continue
            try:
                total = int(item.get("size") or 0)
            except (TypeError, ValueError):
                continue
            if total < ROOT_MIN + 2 * GIB:
                continue
            start = MIB
            end = total - MIB
            layout = DiskLayout(
                device=path,
                size=total,
                table=None,
                sector_size=512,
                model=model,
                serial=serial,
                partitions=(),
                free_spaces=(FreeSpace(start, end - start),),
                removable=removable,
                read_only=read_only,
            )
        except (OSError, subprocess.SubprocessError, PlanError):
            continue

        mount_map: dict[str, tuple[str, ...]] = {}
        for child in children:
            child_path = child.get("path")
            mountpoints = tuple(
                str(mount) for mount in (child.get("mountpoints") or []) if mount
            )
            if child_path:
                mount_map[str(child_path)] = mountpoints

        partitions = tuple(
            replace(part, mounted_at=mount_map.get(part.path, ()))
            for part in layout.partitions
        )
        layouts.append(replace(layout, partitions=partitions))

    return layouts

def validate_archinstall_config(config: dict[str, Any], disk: DiskLayout) -> None:
    """Fail closed if a generated plan asks Archinstall to wipe the disk."""
    try:
        disk_config = config["disk_config"]
        mods = disk_config["device_modifications"]
    except (KeyError, TypeError) as error:
        raise PlanError("Generated configuration has no manual disk layout.") from error

    if disk_config.get("config_type") != "manual_partitioning":
        raise PlanError("Only manual partitioning plans are supported.")
    if len(mods) != 1 or mods[0].get("device") != disk.device:
        raise PlanError("The generated plan refers to an unexpected disk.")
    if mods[0].get("wipe") is not False:
        raise PlanError("The generated plan must never wipe the selected disk.")

    existing_paths = {part.path for part in disk.partitions}
    for partition in mods[0].get("partitions", []):
        status = partition.get("status")
        if status == "existing":
            path = partition.get("dev_path")
            if path not in existing_paths:
                raise PlanError(f"Existing partition path does not match the inspected disk: {path}")
            if partition.get("mountpoint") != "/boot":
                raise PlanError("Only the selected EFI System Partition may be reused.")
        elif status == "create":
            if partition.get("fs_type") not in {"fat32", "btrfs"}:
                raise PlanError("Unexpected filesystem in the automatic layout.")
        else:
            raise PlanError(f"Unexpected partition action: {status!r}")
