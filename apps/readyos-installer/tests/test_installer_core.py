from __future__ import annotations

import unittest

from installer_core import (
    DiskLayout,
    FreeSpace,
    GIB,
    MIB,
    Partition,
    PlanError,
    build_archinstall_config,
    parse_parted_machine,
    validate_archinstall_config,
)


PARTED_WINDOWS_DISK = """BYT;
/dev/sda:161061273600B:scsi:512:4096:gpt:Example SSD:;
1:1048576B:538968063B:537919488B:fat32:EFI System Partition:boot, esp;
2:538968064B:50000000000B:49461031937B:ntfs:Windows:msftdata;
:50000001024B:161060225023B:111060224000B:free;
"""


class InstallerStoragePlannerTests(unittest.TestCase):
    def test_parted_parser_identifies_esp_windows_and_free_space(self) -> None:
        disk = parse_parted_machine(
            "/dev/sda",
            PARTED_WINDOWS_DISK,
            model="Example SSD",
            serial="VM-DISK-01",
        )

        self.assertEqual(disk.table, "gpt")
        self.assertEqual(disk.sector_size, 512)
        self.assertEqual(len(disk.partitions), 2)
        self.assertEqual(disk.partitions[0].path, "/dev/sda1")
        self.assertTrue(disk.partitions[0].is_esp)
        self.assertTrue(disk.contains_windows)
        self.assertEqual(len(disk.free_spaces), 1)
        self.assertGreater(disk.free_spaces[0].size, 100 * GIB)

    def test_windows_disk_plan_is_no_wipe_and_reuses_only_esp(self) -> None:
        disk = parse_parted_machine("/dev/sda", PARTED_WINDOWS_DISK)
        config = build_archinstall_config(
            disk,
            disk.free_spaces[0],
            username="readyuser",
            hostname="ready-os",
            recovery_gib=24,
        )

        validate_archinstall_config(config, disk)
        modification = config["disk_config"]["device_modifications"][0]
        self.assertIs(modification["wipe"], False)

        partitions = modification["partitions"]
        existing = [part for part in partitions if part["status"] == "existing"]
        created = [part for part in partitions if part["status"] == "create"]

        self.assertEqual(len(existing), 1)
        self.assertEqual(existing[0]["dev_path"], "/dev/sda1")
        self.assertEqual(existing[0]["mountpoint"], "/boot")
        self.assertEqual(len(created), 2)
        self.assertNotIn("/dev/sda2", [part.get("dev_path") for part in partitions])
        self.assertEqual(
            [part["mountpoint"] for part in created],
            [None, "/var/lib/readyos-recovery"],
        )

    def test_blank_uefi_disk_plan_creates_efi_root_and_recovery(self) -> None:
        disk = DiskLayout(
            device="/dev/nvme0n1",
            size=120 * GIB,
            table=None,
            sector_size=512,
            model="Blank VM disk",
            serial="VM-BLANK-01",
            partitions=(),
            free_spaces=(FreeSpace(MIB, 120 * GIB - 2 * MIB),),
        )
        config = build_archinstall_config(
            disk,
            disk.free_spaces[0],
            username="readyuser",
            hostname="ready-os",
            recovery_gib=24,
            encrypted=True,
        )
        validate_archinstall_config(config, disk)

        modification = config["disk_config"]["device_modifications"][0]
        self.assertFalse(modification["wipe"])
        partitions = modification["partitions"]
        self.assertEqual(len(partitions), 3)
        self.assertEqual(partitions[0]["fs_type"], "fat32")
        self.assertEqual(partitions[0]["mountpoint"], "/boot")
        self.assertEqual(partitions[1]["fs_type"], "btrfs")
        self.assertEqual(partitions[2]["mountpoint"], "/var/lib/readyos-recovery")
        encryption = config["disk_config"]["disk_encryption"]
        self.assertEqual(encryption["encryption_type"], "luks")
        self.assertEqual(len(encryption["partitions"]), 2)

    def test_existing_disk_without_esp_is_rejected(self) -> None:
        disk = DiskLayout(
            device="/dev/sdb",
            size=100 * GIB,
            table="gpt",
            sector_size=512,
            model="Data disk",
            serial="VM-DATA-01",
            partitions=(
                Partition(
                    number=1, path="/dev/sdb1", start=MIB, size=20 * GIB,
                    fs_type="ntfs", name="Data", flags=("msftdata",),
                ),
            ),
            free_spaces=(FreeSpace(21 * GIB, 79 * GIB),),
        )
        with self.assertRaises(PlanError):
            build_archinstall_config(
                disk, disk.free_spaces[0],
                username="readyuser", hostname="ready-os",
            )

    def test_small_free_space_is_rejected(self) -> None:
        disk = parse_parted_machine("/dev/sda", PARTED_WINDOWS_DISK)
        small = FreeSpace(disk.free_spaces[0].start, 20 * GIB)
        with self.assertRaises(PlanError):
            build_archinstall_config(
                disk, small,
                username="readyuser", hostname="ready-os",
            )

    def test_removable_or_current_system_disk_is_rejected(self) -> None:
        disk = DiskLayout(
            device="/dev/sda", size=100 * GIB, table="gpt",
            sector_size=512, model="USB disk", serial="USB",
            free_spaces=(FreeSpace(MIB, 100 * GIB - MIB),),
            removable=True,
        )
        with self.assertRaises(PlanError):
            build_archinstall_config(
                disk, disk.free_spaces[0],
                username="readyuser", hostname="ready-os",
            )


if __name__ == "__main__":
    unittest.main()
