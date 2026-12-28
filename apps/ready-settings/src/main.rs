//! Ready Settings is the Ready OS settings hub.
//!
//! KDE-owned device settings remain delegated to KDE System Settings. Ready OS
//! does not duplicate NetworkManager, PipeWire, KScreen or polkit control paths.

use gtk::gdk;
use gtk::prelude::*;
use gtk::{
    Application, ApplicationWindow, Box as GtkBox, Button, CssProvider, Image, Label,
    Orientation, STYLE_PROVIDER_PRIORITY_APPLICATION,
};
use std::process::Command;

const APP_ID: &str = "org.readyos.settings";
const BRAND_MARK: &str = "/usr/share/readyos/branding/readyos-mark.svg";

struct Section {
    name: &'static str,
    title: &'static str,
    description: &'static str,
    delegates_to_kde: bool,
}

const SECTIONS: &[Section] = &[
    Section {
        name: "Overview",
        title: "Your system, in one place",
        description: "Ready Settings is the Ready OS home for system preferences. Ready-specific controls will live here; mature KDE controls remain with their native settings modules.",
        delegates_to_kde: true,
    },
    Section {
        name: "Appearance",
        title: "Make the desktop yours",
        description: "Theme, wallpaper, fonts, icons and desktop effects are currently managed by KDE Plasma. Ready OS provides the visual theme and preset, while the detailed controls open in KDE System Settings.",
        delegates_to_kde: true,
    },
    Section {
        name: "Devices",
        title: "Connected devices",
        description: "Keyboard, mouse, touchpad, printers and removable devices are managed by the upstream KDE and system services. Ready OS will add a unified device overview without bypassing those services.",
        delegates_to_kde: true,
    },
    Section {
        name: "Network",
        title: "Network and connections",
        description: "Wi-Fi, wired networks, VPNs and connection policies are controlled through NetworkManager and KDE's native settings module. Ready OS will provide a shared entry point, not a second network manager.",
        delegates_to_kde: true,
    },
    Section {
        name: "Sound",
        title: "Audio devices",
        description: "Input, output, volume and audio routing are handled by PipeWire/WirePlumber and Plasma's audio controls. Open the native settings page to manage the devices currently connected.",
        delegates_to_kde: true,
    },
    Section {
        name: "Displays",
        title: "Screens and layout",
        description: "Resolution, refresh rate, scaling, rotation and monitor arrangement are managed by KScreen. The Ready OS control panel will provide a unified shortcut to these native controls.",
        delegates_to_kde: true,
    },
    Section {
        name: "Privacy",
        title: "Privacy controls",
        description: "Privacy indicators, camera and microphone permissions, firewall status and app access controls are planned. This section is not active yet and does not pretend to change permissions.",
        delegates_to_kde: false,
    },
    Section {
        name: "Touch & Input",
        title: "Touch and input recovery",
        description: "Touch gestures, virtual keyboard options, layout recovery and accessibility input tools are planned. No input settings are modified by this prototype.",
        delegates_to_kde: false,
    },
    Section {
        name: "System",
        title: "System information and maintenance",
        description: "System update status, snapshots, recovery and hardware information will be integrated here as their underlying services become available and tested.",
        delegates_to_kde: true,
    },
];

fn main() {
    let app = Application::builder().application_id(APP_ID).build();
    app.connect_activate(build_ui);
    app.run();
}

fn build_ui(app: &Application) {
    install_styles();

    let root = GtkBox::new(Orientation::Vertical, 0);
    root.add_css_class("ready-window");

    let header = GtkBox::new(Orientation::Horizontal, 14);
    header.add_css_class("ready-header");
    header.set_margin_top(22);
    header.set_margin_bottom(20);
    header.set_margin_start(26);
    header.set_margin_end(26);

    let mark = Image::from_file(BRAND_MARK);
    mark.set_pixel_size(44);
    mark.add_css_class("ready-brand-mark");
    header.append(&mark);

    let brand = GtkBox::new(Orientation::Vertical, 3);
    let eyebrow = Label::new(Some("READY OS"));
    eyebrow.add_css_class("ready-eyebrow");
    eyebrow.set_halign(gtk::Align::Start);

    let title = Label::new(Some("Settings"));
    title.add_css_class("ready-title");
    title.set_halign(gtk::Align::Start);

    let subtitle = Label::new(Some("A clear place for your desktop and system preferences."));
    subtitle.add_css_class("ready-muted");
    subtitle.set_halign(gtk::Align::Start);

    brand.append(&eyebrow);
    brand.append(&title);
    brand.append(&subtitle);
    header.append(&brand);
    root.append(&header);

    let body = GtkBox::new(Orientation::Horizontal, 18);
    body.set_margin_start(26);
    body.set_margin_end(26);
    body.set_margin_bottom(26);
    body.set_vexpand(true);

    let navigation = GtkBox::new(Orientation::Vertical, 8);
    navigation.set_width_request(215);
    navigation.add_css_class("ready-navigation");

    let mut nav_buttons = Vec::with_capacity(SECTIONS.len());
    for (index, section) in SECTIONS.iter().enumerate() {
        let item = Button::with_label(section.name);
        item.add_css_class("ready-nav-item");
        if index == 0 {
            item.add_css_class("selected");
        }
        navigation.append(&item);
        nav_buttons.push(item);
    }

    let content = GtkBox::new(Orientation::Vertical, 16);
    content.set_hexpand(true);
    content.add_css_class("ready-content");

    let card = GtkBox::new(Orientation::Vertical, 14);
    card.add_css_class("ready-card");

    let card_title = Label::new(Some(SECTIONS[0].title));
    card_title.add_css_class("ready-card-title");
    card_title.set_halign(gtk::Align::Start);

    let card_copy = Label::new(Some(SECTIONS[0].description));
    card_copy.add_css_class("ready-body");
    card_copy.set_halign(gtk::Align::Start);
    card_copy.set_xalign(0.0);
    card_copy.set_wrap(true);

    let open_kde = Button::with_label("Open KDE System Settings");
    open_kde.add_css_class("ready-primary");

    let status = Label::new(Some(
        "KDE System Settings owns the detailed controls for the selected section.",
    ));
    status.add_css_class("ready-muted");
    status.set_halign(gtk::Align::Start);
    status.set_wrap(true);

    let status_for_button = status.clone();
    open_kde.connect_clicked(move |_| {
        match Command::new("systemsettings").spawn() {
            Ok(_) => status_for_button.set_text(
                "KDE System Settings was launched in the current user session.",
            ),
            Err(error) => status_for_button.set_text(&format!(
                "Could not launch KDE System Settings: {error}"
            )),
        }
    });

    card.append(&card_title);
    card.append(&card_copy);
    card.append(&open_kde);
    card.append(&status);

    let note = Label::new(Some(
        "Privacy and Touch & Input are clearly marked as planned until their controls are implemented and tested. This prototype does not apply system changes on its own.",
    ));
    note.add_css_class("ready-note");
    note.set_halign(gtk::Align::Start);
    note.set_wrap(true);

    content.append(&card);
    content.append(&note);
    body.append(&navigation);
    body.append(&content);
    root.append(&body);

    let card_title_for_nav = card_title.clone();
    let card_copy_for_nav = card_copy.clone();
    let open_kde_for_nav = open_kde.clone();
    let status_for_nav = status.clone();
    for (index, button) in nav_buttons.iter().enumerate() {
        let all_buttons = nav_buttons.clone();
        let card_title = card_title_for_nav.clone();
        let card_copy = card_copy_for_nav.clone();
        let open_kde = open_kde_for_nav.clone();
        let status = status_for_nav.clone();
        button.connect_clicked(move |_| {
            let section = &SECTIONS[index];
            for (button_index, candidate) in all_buttons.iter().enumerate() {
                if button_index == index {
                    candidate.add_css_class("selected");
                } else {
                    candidate.remove_css_class("selected");
                }
            }

            card_title.set_text(section.title);
            card_copy.set_text(section.description);
            open_kde.set_sensitive(section.delegates_to_kde);
            open_kde.set_label(if section.delegates_to_kde {
                "Open KDE System Settings"
            } else {
                "Coming soon"
            });
            status.set_text(if section.delegates_to_kde {
                "This section delegates detailed device/system controls to KDE and the native Linux services."
            } else {
                "This Ready OS section is not implemented yet. No controls are simulated."
            });
        });
    }

    let window = ApplicationWindow::builder()
        .application(app)
        .title("Ready Settings")
        .default_width(1040)
        .default_height(720)
        .child(&root)
        .build();

    window.present();
}

fn install_styles() {
    let provider = CssProvider::new();
    #[allow(deprecated)]
    provider.load_from_data(include_str!("style.css"));

    if let Some(display) = gdk::Display::default() {
        gtk::style_context_add_provider_for_display(
            &display,
            &provider,
            STYLE_PROVIDER_PRIORITY_APPLICATION,
        );
    }
}
