#!/usr/bin/env python3
"""Small, read-only GTK 4 system center for Ready OS."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gio


APP_ID = "org.readyos.SystemCenter"
ACCENT = "#55d9c6"


def command_output(argv: list[str], fallback: str = "Not available") -> str:
    """Run a fixed, read-only system query; never invoke a shell."""
    try:
        result = subprocess.run(
            argv, check=False, capture_output=True, text=True, timeout=3
        )
        output = (result.stdout or result.stderr).strip()
        return output if output else fallback
    except (OSError, subprocess.TimeoutExpired):
        return fallback


def memory_summary() -> str:
    values: dict[str, int] = {}
    try:
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            key, _, rest = line.partition(":")
            if key in {"MemTotal", "MemAvailable"}:
                values[key] = int(rest.strip().split()[0]) * 1024
    except (OSError, ValueError, IndexError):
        return "Memory information unavailable"
    if not {"MemTotal", "MemAvailable"} <= values.keys():
        return "Memory information unavailable"
    total = values["MemTotal"] / (1024**3)
    available = values["MemAvailable"] / (1024**3)
    return f"{total:.1f} GiB total · {available:.1f} GiB available"


def storage_summary() -> str:
    try:
        usage = shutil.disk_usage("/")
        return (
            f"{usage.free / (1024**3):.1f} GiB free of "
            f"{usage.total / (1024**3):.1f} GiB on /"
        )
    except OSError:
        return "Storage information unavailable"


def system_report() -> str:
    os_name = "Unknown Linux"
    try:
        for line in Path("/etc/os-release").read_text(encoding="utf-8").splitlines():
            if line.startswith("PRETTY_NAME="):
                os_name = line.partition("=")[2].strip().strip('"')
                break
    except OSError:
        pass
    return "\n".join(
        [
            f"Operating system: {os_name}",
            f"Kernel: {platform.release()}",
            f"Architecture: {platform.machine()}",
            f"Processor: {platform.processor() or 'Not reported'}",
            f"Memory: {memory_summary()}",
            f"Root filesystem: {storage_summary()}",
            "",
            "Failed system units (read-only query):",
            command_output(["systemctl", "--failed", "--no-legend"]),
        ]
    )


def optimizer_report() -> str:
    """Provide safe observations; deliberately does not change the system."""
    try:
        load = os.getloadavg()
        load_text = ", ".join(f"{value:.2f}" for value in load)
    except (AttributeError, OSError):
        load_text = "Not available"
    mem = memory_summary()
    disk = storage_summary()
    failed = command_output(["systemctl", "--failed", "--no-legend"], "No data")
    return "\n".join(
        [
            "READY OS · OPTIMIZER CHECK",
            "",
            f"Load average (1 / 5 / 15 min): {load_text}",
            f"Memory: {mem}",
            f"Storage: {disk}",
            "",
            "Failed units:",
            failed,
            "",
            "Recommendations",
            "• If memory pressure is persistent, close unused applications before changing system services.",
            "• Keep adequate free disk space for package downloads and updates.",
            "• Review failed units individually; do not disable services solely to reduce a process count.",
            "",
            "No settings, services, processes or files were changed.",
        ]
    )


def welcome_report() -> str:
    return "\n".join(
        [
            "Welcome to Ready OS",
            "",
            "An Arch Linux-based desktop project with a focus on choice, clarity and sensible defaults.",
            "",
            "This early system-app preview includes:",
            "• System overview and hardware diagnostics",
            "• Read-only optimization checks",
            "• KDE Plasma as the current default desktop",
            "• XFCE as the Oh My PC desktop option",
            "",
            "Ready OS is experimental. This live preview is not an installer.",
            "Use the System and Optimizer pages to inspect the current session.",
        ]
    )


class ReadyOSWindow(Gtk.ApplicationWindow):
    def __init__(self, app: Gtk.Application, page: str) -> None:
        super().__init__(application=app, title="Ready OS")
        self.set_default_size(760, 560)
        self.set_size_request(520, 360)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        root.add_css_class("ready-window")
        self.set_child(root)

        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        header.set_margin_top(20)
        header.set_margin_bottom(16)
        header.set_margin_start(22)
        header.set_margin_end(22)
        root.append(header)

        mark = Gtk.Label(label="R")
        mark.add_css_class("brand-mark")
        header.append(mark)

        heading_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        header.append(heading_box)
        title = Gtk.Label(label="Ready OS")
        title.add_css_class("title-1")
        title.set_halign(Gtk.Align.START)
        heading_box.append(title)
        subtitle = Gtk.Label(label="SYSTEM TOOLS · EARLY PREVIEW")
        subtitle.add_css_class("dim-label")
        subtitle.set_halign(Gtk.Align.START)
        heading_box.append(subtitle)

        nav = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        nav.set_margin_start(22)
        nav.set_margin_end(22)
        nav.set_margin_bottom(12)
        root.append(nav)

        self.content = Gtk.TextView()
        self.content.set_editable(False)
        self.content.set_cursor_visible(False)
        self.content.set_wrap_mode(Gtk.WrapMode.WORD_CHAR)
        self.content.add_css_class("report-view")
        self.content.get_buffer().set_text(self.report_for(page))

        scroller = Gtk.ScrolledWindow()
        scroller.set_vexpand(True)
        scroller.set_hexpand(True)
        scroller.set_margin_start(22)
        scroller.set_margin_end(22)
        scroller.set_margin_bottom(22)
        scroller.set_child(self.content)
        root.append(scroller)

        for key, label in [
            ("welcome", "Welcome"),
            ("system", "System"),
            ("optimizer", "Optimizer"),
        ]:
            button = Gtk.Button(label=label)
            button.add_css_class("nav-button")
            if key == page:
                button.add_css_class("suggested-action")
            button.connect("clicked", self.on_navigate, key)
            nav.append(button)

        self.apply_style()

    @staticmethod
    def report_for(page: str) -> str:
        if page == "optimizer":
            return optimizer_report()
        if page == "system":
            return system_report()
        return welcome_report()

    def on_navigate(self, _button: Gtk.Button, page: str) -> None:
        self.content.get_buffer().set_text(self.report_for(page))

    @staticmethod
    def apply_style() -> None:
        css = Gtk.CssProvider()
        css.load_from_data(
            b"""
            .ready-window { background: #101820; color: #edf5f5; }
            .brand-mark {
                background: #183c3b; color: #78e2d0; border-radius: 12px;
                padding: 8px 14px; font-size: 22px; font-weight: 800;
            }
            .title-1 { color: #edf5f5; font-size: 23px; font-weight: 700; }
            .report-view {
                background: #17232c; color: #e5eeee; padding: 18px;
                font-size: 14px;
            }
            .nav-button { border-radius: 10px; }
            """
        )
        Gtk.StyleContext.add_provider_for_display(
            Gio.Application.get_default().get_display(),
            css,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )


class ReadyOSApplication(Gtk.Application):
    def __init__(self, page: str) -> None:
        super().__init__(application_id=APP_ID, flags=Gio.ApplicationFlags.DEFAULT_FLAGS)
        self.page = page

    def do_activate(self) -> None:
        window = ReadyOSWindow(self, self.page)
        window.present()


def main() -> int:
    page = sys.argv[1] if len(sys.argv) > 1 else "welcome"
    if page not in {"welcome", "system", "optimizer"}:
        page = "welcome"
    app = ReadyOSApplication(page)
    return app.run([sys.argv[0]])


if __name__ == "__main__":
    raise SystemExit(main())
