#!/usr/bin/env python3
"""Read-only GTK 4 system utilities for Ready OS."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gdk, Gio, Gtk


APP_ID = "org.readyos.SystemCenter"


def query(argv: list[str]) -> str:
    """Run a fixed read-only command without a shell or elevated privileges."""
    try:
        result = subprocess.run(argv, capture_output=True, text=True, timeout=3, check=False)
        return (result.stdout or result.stderr).strip() or "No information available"
    except (OSError, subprocess.TimeoutExpired):
        return "Information unavailable"


def memory_info() -> str:
    try:
        values = {}
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition(":")
            if key in {"MemTotal", "MemAvailable"}:
                values[key] = int(value.split()[0]) * 1024
        total, available = values["MemTotal"], values["MemAvailable"]
        return f"{total / 1024**3:.1f} GiB total · {available / 1024**3:.1f} GiB available"
    except (OSError, KeyError, ValueError, IndexError):
        return "Memory information unavailable"


def storage_info() -> str:
    try:
        usage = shutil.disk_usage("/")
        return f"{usage.free / 1024**3:.1f} GiB free of {usage.total / 1024**3:.1f} GiB on /"
    except OSError:
        return "Storage information unavailable"


def os_name() -> str:
    try:
        for line in Path("/etc/os-release").read_text(encoding="utf-8").splitlines():
            if line.startswith("PRETTY_NAME="):
                return line.partition("=")[2].strip().strip('"')
    except OSError:
        pass
    return "Unknown Linux"


def report(page: str) -> str:
    if page == "optimizer":
        try:
            load = ", ".join(f"{n:.2f}" for n in os.getloadavg())
        except (AttributeError, OSError):
            load = "Unavailable"
        return "\n".join([
            "READY OS · OPTIMIZER",
            "",
            f"Load average (1 / 5 / 15 min): {load}",
            f"Memory: {memory_info()}",
            f"Root filesystem: {storage_info()}",
            "",
            "SAFE RECOMMENDATIONS",
            "• If memory pressure persists, close unused applications before changing system services.",
            "• Keep enough free storage for package downloads and system updates.",
            "• Review failed units individually; do not disable services just to reduce process count.",
            "",
            "Read-only preview: no settings, services, processes or files were changed.",
        ])
    if page == "system":
        return "\n".join([
            "READY OS · HARDWARE & DIAGNOSTICS",
            "",
            f"Operating system: {os_name()}",
            f"Kernel: {platform.release()}",
            f"Architecture: {platform.machine()}",
            f"Processor: {platform.processor() or 'Not reported'}",
            f"Memory: {memory_info()}",
            f"Root filesystem: {storage_info()}",
            "",
            "FAILED SYSTEM UNITS",
            query(["systemctl", "--failed", "--no-legend"]),
        ])
    return "\n".join([
        "Welcome to Ready OS",
        "",
        "An Arch Linux-based desktop project focused on choice, clarity and sensible defaults.",
        "",
        "This preview provides:",
        "• A system and hardware overview",
        "• Read-only optimization recommendations",
        "• KDE Plasma as the current default desktop",
        "• XFCE as the Oh My PC desktop option",
        "",
        "This is experimental live media, not an installer.",
    ])


class Window(Gtk.ApplicationWindow):
    def __init__(self, app: Gtk.Application, page: str) -> None:
        super().__init__(application=app, title="Ready OS")
        self.set_default_size(720, 520)
        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        root.set_margin_top(20)
        root.set_margin_bottom(20)
        root.set_margin_start(22)
        root.set_margin_end(22)
        self.set_child(root)

        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        root.append(header)
        mark = Gtk.Label(label="R")
        mark.add_css_class("ready-mark")
        header.append(mark)
        heading = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        header.append(heading)
        title = Gtk.Label(label="Ready OS")
        title.add_css_class("title-1")
        title.set_halign(Gtk.Align.START)
        heading.append(title)
        subtitle = Gtk.Label(label="SYSTEM TOOLS · PREVIEW")
        subtitle.add_css_class("dim-label")
        subtitle.set_halign(Gtk.Align.START)
        heading.append(subtitle)

        navigation = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        root.append(navigation)
        self.view = Gtk.TextView()
        self.view.set_editable(False)
        self.view.set_cursor_visible(False)
        self.view.set_wrap_mode(Gtk.WrapMode.WORD_CHAR)
        self.view.add_css_class("ready-report")
        scroller = Gtk.ScrolledWindow()
        scroller.set_vexpand(True)
        scroller.set_child(self.view)
        root.append(scroller)

        for key, label in (("welcome", "Welcome"), ("system", "Hardware"), ("optimizer", "Optimizer")):
            button = Gtk.Button(label=label)
            button.connect("clicked", self.navigate, key)
            if key == page:
                button.add_css_class("suggested-action")
            navigation.append(button)
        self.navigate(None, page)
        self.apply_css()

    def navigate(self, _button: Gtk.Button | None, page: str) -> None:
        self.view.get_buffer().set_text(report(page))

    @staticmethod
    def apply_css() -> None:
        provider = Gtk.CssProvider()
        provider.load_from_data(b"""
            window { background: #101820; color: #edf5f5; }
            .ready-mark {
                background: #183c3b; color: #78e2d0; border-radius: 12px;
                padding: 8px 14px; font-size: 22px; font-weight: 800;
            }
            .title-1 { color: #edf5f5; font-size: 23px; font-weight: 700; }
            .ready-report { background: #17232c; color: #e5eeee; padding: 18px; }
        """)
        display = Gdk.Display.get_default()
        if display is not None:
            Gtk.StyleContext.add_provider_for_display(
                display, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
            )


class ReadyOSApp(Gtk.Application):
    def __init__(self, page: str) -> None:
        super().__init__(application_id=APP_ID, flags=Gio.ApplicationFlags.DEFAULT_FLAGS)
        self.page = page

    def do_activate(self) -> None:
        Window(self, self.page).present()


def main(page: str = "welcome") -> int:
    if page not in {"welcome", "system", "optimizer"}:
        page = "welcome"
    return ReadyOSApp(page).run([])


if __name__ == "__main__":
    import sys
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "welcome"))
