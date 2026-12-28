#!/usr/bin/env python3
"""Native GTK 4 Live Preview and read-only system tools for Ready OS."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gdk, Gio, Gtk


APP_ID = "org.readyos.LivePreview"


def query(argv: list[str]) -> str:
    """Run a fixed read-only command without a shell or elevated privileges."""
    try:
        result = subprocess.run(
            argv, capture_output=True, text=True, timeout=3, check=False
        )
        return (result.stdout or result.stderr).strip() or "Nessun dato disponibile"
    except (OSError, subprocess.TimeoutExpired):
        return "Informazione non disponibile"


def memory_info() -> str:
    try:
        values: dict[str, int] = {}
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition(":")
            if key in {"MemTotal", "MemAvailable"}:
                values[key] = int(value.split()[0]) * 1024
        total, available = values["MemTotal"], values["MemAvailable"]
        return f"{total / 1024**3:.1f} GiB totali · {available / 1024**3:.1f} GiB disponibili"
    except (OSError, KeyError, ValueError, IndexError):
        return "Informazioni sulla memoria non disponibili"


def storage_info() -> str:
    try:
        usage = shutil.disk_usage("/")
        return f"{usage.free / 1024**3:.1f} GiB liberi su {usage.total / 1024**3:.1f} GiB"
    except OSError:
        return "Informazioni sul disco non disponibili"


def os_name() -> str:
    try:
        for line in Path("/etc/os-release").read_text(encoding="utf-8").splitlines():
            if line.startswith("PRETTY_NAME="):
                return line.partition("=")[2].strip().strip('"')
    except OSError:
        pass
    return "Linux"


def system_report() -> str:
    return "\n".join(
        [
            f"Sistema operativo: {os_name()}",
            f"Kernel: {platform.release()}",
            f"Architettura: {platform.machine()}",
            f"Processore: {platform.processor() or 'Non rilevato'}",
            f"Memoria: {memory_info()}",
            f"Spazio su /: {storage_info()}",
            "",
            "UNITÀ SYSTEMD IN ERRORE",
            query(["systemctl", "--failed", "--no-legend"]),
        ]
    )


def optimizer_report() -> str:
    try:
        load = ", ".join(f"{value:.2f}" for value in os.getloadavg())
    except (AttributeError, OSError):
        load = "Non disponibile"
    return "\n".join(
        [
            "CONTROLLO DEL SISTEMA",
            "",
            f"Carico medio (1 / 5 / 15 min): {load}",
            f"Memoria: {memory_info()}",
            f"Archiviazione: {storage_info()}",
            "",
            "SUGGERIMENTI",
            "• Se la memoria è sotto pressione, chiudi prima le applicazioni che non stai usando.",
            "• Mantieni spazio libero per scaricare e installare gli aggiornamenti.",
            "• Analizza le unità in errore una per volta: non disabilitare servizi essenziali.",
            "",
            "Questa versione è in sola lettura: non modifica servizi, processi o file.",
        ]
    )


class ReadyOSWindow(Gtk.ApplicationWindow):
    def __init__(self, app: Gtk.Application, page: str = "welcome") -> None:
        super().__init__(application=app, title="Ready OS — Live Preview")
        self.set_default_size(900, 680)
        self.set_size_request(620, 480)

        header = Gtk.HeaderBar()
        header.set_show_title_buttons(True)
        self.set_titlebar(header)

        brand = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        mark = Gtk.Label(label="R")
        mark.add_css_class("brand-mark")
        brand.append(mark)
        brand_name = Gtk.Label(label="Ready OS")
        brand_name.add_css_class("brand-name")
        brand.append(brand_name)
        header.set_title_widget(brand)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        root.add_css_class("ready-window")
        self.set_child(root)

        nav_shell = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        nav_shell.set_margin_start(22)
        nav_shell.set_margin_end(22)
        nav_shell.set_margin_top(14)
        nav_shell.set_margin_bottom(10)
        root.append(nav_shell)

        self.stack = Gtk.Stack()
        self.stack.set_transition_type(Gtk.StackTransitionType.CROSSFADE)
        self.stack.set_transition_duration(180)
        self.stack.set_vexpand(True)
        root.append(self.stack)

        switcher = Gtk.StackSwitcher()
        switcher.set_stack(self.stack)
        switcher.add_css_class("ready-switcher")
        nav_shell.append(switcher)

        self.status = Gtk.Label(label="Preview sperimentale · nessuna installazione")
        self.status.add_css_class("status-line")
        self.status.set_margin_start(22)
        self.status.set_margin_end(22)
        self.status.set_margin_top(8)
        self.status.set_margin_bottom(12)
        self.status.set_halign(Gtk.Align.START)
        root.append(self.status)

        self.stack.add_titled(self._welcome_page(), "welcome", "Panoramica")
        self.stack.add_titled(self._report_page("Sistema e hardware", system_report()), "system", "Hardware")
        self.stack.add_titled(self._report_page("Ready OS Optimizer", optimizer_report()), "optimizer", "Ottimizzazione")
        self.stack.set_visible_child_name(page if page in {"welcome", "system", "optimizer"} else "welcome")

        self._apply_css()

    def _welcome_page(self) -> Gtk.Widget:
        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
        page.set_margin_start(22)
        page.set_margin_end(22)
        page.set_margin_top(18)
        page.set_margin_bottom(22)
        scroll.set_child(page)

        hero = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        hero.add_css_class("hero-card")
        hero.set_margin_bottom(2)
        page.append(hero)

        eyebrow = Gtk.Label(label="READY OS · LIVE PREVIEW")
        eyebrow.add_css_class("eyebrow")
        eyebrow.set_halign(Gtk.Align.START)
        hero.append(eyebrow)

        title = Gtk.Label(label="Benvenuto in Ready OS.")
        title.add_css_class("hero-title")
        title.set_halign(Gtk.Align.START)
        title.set_wrap(True)
        hero.append(title)

        lead = Gtk.Label(
            label="Una prima anteprima del nostro desktop: pulito, personalizzabile e costruito con componenti Linux affidabili."
        )
        lead.add_css_class("hero-copy")
        lead.set_halign(Gtk.Align.START)
        lead.set_wrap(True)
        lead.set_xalign(0)
        hero.append(lead)

        badge = Gtk.Label(label="●  SESSIONE LIVE · KDE PLASMA")
        badge.add_css_class("live-pill")
        badge.set_halign(Gtk.Align.START)
        hero.append(badge)

        section_title = Gtk.Label(label="Comincia da qui")
        section_title.add_css_class("section-title")
        section_title.set_halign(Gtk.Align.START)
        page.append(section_title)

        actions = Gtk.Grid()
        actions.set_column_spacing(10)
        actions.set_row_spacing(10)
        page.append(actions)
        self._add_action(actions, "folder", "Dolphin", "File e cartelle", "dolphin", 0, 0)
        self._add_action(actions, "utilities-terminal", "Konsole", "Terminale", "konsole", 1, 0)
        self._add_action(actions, "preferences-system", "Impostazioni", "Configura il desktop", "systemsettings", 2, 0)
        self._add_action(actions, "spectacle", "Screenshot", "Cattura lo schermo", "spectacle", 0, 1)
        self._add_action(actions, "image-x-generic", "Immagini", "Visualizzatore Gwenview", "gwenview", 1, 1)
        self._add_action(actions, "vlc", "Video e musica", "Lettore multimediale VLC", "vlc", 2, 1)
        self._add_action(actions, "accessories-calculator", "Calcolatrice", "Calcolo leggero", "kcalc", 0, 2)

        section_title2 = Gtk.Label(label="Dentro questa preview")
        section_title2.add_css_class("section-title")
        section_title2.set_halign(Gtk.Align.START)
        page.append(section_title2)

        cards = Gtk.Grid()
        cards.set_column_spacing(10)
        cards.set_row_spacing(10)
        page.append(cards)
        self._info_card(cards, "Basato su Arch Linux", "La base del sistema", "Ready OS usa Arch Linux come fondazione e mantiene pacman e i pacchetti ufficiali come base tecnica.", 0, 0)
        self._info_card(cards, "KDE Plasma", "Desktop attuale", "La preview attuale usa KDE Plasma. XFCE e Openbox restano fuori da questa versione.", 1, 0)
        self._info_card(cards, "Strumenti Ready OS", "Il nostro livello in più", "Benvenuto, diagnostica e controlli iniziali sviluppati per il progetto.", 2, 0)

        note = Gtk.Label(
            label="Questa è una live preview sperimentale, non un programma di installazione. Le funzioni e i profili sono ancora in fase di verifica."
        )
        note.add_css_class("notice-copy")
        note.set_wrap(True)
        note.set_xalign(0)
        page.append(note)
        return scroll

    def _add_action(
        self,
        grid: Gtk.Grid,
        icon: str,
        title: str,
        detail: str,
        command: str,
        column: int,
        row: int,
    ) -> None:
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        card.add_css_class("action-card")
        image = Gtk.Image.new_from_icon_name(icon)
        image.set_pixel_size(26)
        image.set_halign(Gtk.Align.START)
        card.append(image)

        button = Gtk.Button(label=title)
        button.add_css_class("action-button")
        button.set_halign(Gtk.Align.FILL)
        button.connect("clicked", self._launch_app, command)
        card.append(button)

        description = Gtk.Label(label=detail)
        description.add_css_class("card-copy")
        description.set_halign(Gtk.Align.START)
        card.append(description)

        grid.attach(card, column, row, 1, 1)

    def _info_card(
        self,
        grid: Gtk.Grid,
        eyebrow: str,
        title: str,
        copy: str,
        column: int,
        row: int,
    ) -> None:
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=7)
        card.add_css_class("info-card")
        top = Gtk.Label(label=eyebrow.upper())
        top.add_css_class("eyebrow-small")
        top.set_halign(Gtk.Align.START)
        card.append(top)
        heading = Gtk.Label(label=title)
        heading.add_css_class("card-title")
        heading.set_halign(Gtk.Align.START)
        heading.set_wrap(True)
        card.append(heading)
        body = Gtk.Label(label=copy)
        body.add_css_class("card-copy")
        body.set_halign(Gtk.Align.START)
        body.set_xalign(0)
        body.set_wrap(True)
        card.append(body)
        grid.attach(card, column, row, 1, 1)

    def _report_page(self, heading: str, report: str) -> Gtk.Widget:
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14)
        page.set_margin_start(22)
        page.set_margin_end(22)
        page.set_margin_top(18)
        page.set_margin_bottom(18)

        title = Gtk.Label(label=heading)
        title.add_css_class("section-title")
        title.set_halign(Gtk.Align.START)
        page.append(title)

        frame = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        frame.add_css_class("report-card")
        frame.set_vexpand(True)
        page.append(frame)

        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.set_vexpand(True)

        text = Gtk.TextView()
        text.set_editable(False)
        text.set_cursor_visible(False)
        text.set_wrap_mode(Gtk.WrapMode.WORD_CHAR)
        text.set_monospace(True)
        text.add_css_class("report-view")
        text.get_buffer().set_text(report)
        scroll.set_child(text)
        frame.append(scroll)
        return page

    def _launch_app(self, _button: Gtk.Button, command: str) -> None:
        executable = shutil.which(command)
        if executable is None:
            self.status.set_text(f"{command}: applicazione non disponibile in questa sessione.")
            return
        try:
            subprocess.Popen(
                [executable],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                close_fds=True,
                start_new_session=True,
            )
            self.status.set_text(f"{command}: avvio richiesto.")
        except OSError as error:
            self.status.set_text(f"Avvio non riuscito: {error.strerror or 'errore sconosciuto'}.")

    @staticmethod
    def _apply_css() -> None:
        css = Gtk.CssProvider()
        css.load_from_data(
            b"""
            window, .ready-window { background: #0d191f; color: #e8f4f0; }
            headerbar { background: #102129; border: 0; box-shadow: none; }
            .brand-mark {
                background: #1b3d3b; color: #8be0cf;
                border-radius: 15px; padding: 6px 12px;
                font-size: 18px; font-weight: 800;
            }
            .brand-name { color: #edf7f3; font-size: 16px; font-weight: 700; }
            .ready-switcher button {
                border-radius: 13px; padding: 8px 14px;
                background: #14262d; color: #bfd2cc;
            }
            .ready-switcher button:checked {
                background: #214f49; color: #effbf6;
            }
            .hero-card {
                background: #162a30;
                border: 1px solid #335057; border-radius: 20px; padding: 22px;
            }
            .hero-title { color: #f0f7f3; font-size: 28px; font-weight: 700; }
            .hero-copy { color: #c3d9d0; font-size: 15px; }
            .eyebrow, .eyebrow-small {
                color: #7ed7c5; font-size: 11px; font-weight: 800;
                letter-spacing: 1.3px;
            }
            .eyebrow-small { color: #8ab9ac; font-size: 10px; }
            .live-pill {
                background: #1b4a43; color: #cbf4e8;
                border-radius: 999px; padding: 8px 13px;
                font-size: 11px; font-weight: 800;
            }
            .section-title { color: #edf6f1; font-size: 18px; font-weight: 700; }
            .action-card, .info-card, .report-card {
                background: #14252c; border: 1px solid #29444a;
                border-radius: 16px; padding: 15px;
            }
            .action-card { min-width: 140px; }
            .action-button {
                background: #1d4943; color: #e9f8f2;
                border-radius: 13px; padding: 9px 12px; font-weight: 700;
            }
            .action-button:hover { background: #286258; }
            .card-title { color: #eff6f2; font-size: 15px; font-weight: 700; }
            .card-copy, .notice-copy, .status-line {
                color: #a9c1b9; font-size: 12px;
            }
            .status-line { color: #84beaf; }
            .report-view {
                background: transparent; color: #d9e8e2;
                padding: 16px; font-family: monospace; font-size: 12px;
            }
            """
        )
        display = Gdk.Display.get_default()
        if display is not None:
            Gtk.StyleContext.add_provider_for_display(
                display, css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
            )


class ReadyOSApplication(Gtk.Application):
    def __init__(self, page: str) -> None:
        super().__init__(application_id=APP_ID, flags=Gio.ApplicationFlags.DEFAULT_FLAGS)
        self.page = page

    def do_activate(self) -> None:
        window = ReadyOSWindow(self, self.page)
        window.present()


def main(page: str = "welcome") -> int:
    if page not in {"welcome", "system", "optimizer"}:
        page = "welcome"
    return ReadyOSApplication(page).run([])


if __name__ == "__main__":
    import sys
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "welcome"))
