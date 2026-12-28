//! Ready Settings is the first Rust/GTK4 UI prototype for Ready OS.
//!
//! It deliberately delegates KDE-owned settings to System Settings instead
//! of trying to replace Plasma's configuration modules.

use gtk::gdk;
use gtk::prelude::*;
use gtk::{
    Application, ApplicationWindow, Box as GtkBox, Button, CssProvider, Label, Orientation,
    STYLE_PROVIDER_PRIORITY_APPLICATION,
};
use std::process::Command;

const APP_ID: &str = "org.readyos.settings";

fn main() {
    let app = Application::builder().application_id(APP_ID).build();
    app.connect_activate(build_ui);
    app.run();
}

fn build_ui(app: &Application) {
    install_styles();

    let root = GtkBox::new(Orientation::Vertical, 0);
    root.add_css_class("ready-window");

    let header = GtkBox::new(Orientation::Horizontal, 12);
    header.add_css_class("ready-header");
    header.set_margin_top(22);
    header.set_margin_bottom(20);
    header.set_margin_start(26);
    header.set_margin_end(26);

    let brand = GtkBox::new(Orientation::Vertical, 3);
    let eyebrow = Label::new(Some("READY OS"));
    eyebrow.add_css_class("ready-eyebrow");
    eyebrow.set_halign(gtk::Align::Start);

    let title = Label::new(Some("Impostazioni"));
    title.add_css_class("ready-title");
    title.set_halign(gtk::Align::Start);

    let subtitle = Label::new(Some("Il tuo sistema, organizzato con chiarezza."));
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
    navigation.set_width_request(205);
    navigation.add_css_class("ready-navigation");

    for name in ["Panoramica", "Aspetto", "Dispositivi", "Privacy", "Sistema"] {
        let item = Button::with_label(name);
        item.add_css_class("ready-nav-item");
        if name == "Panoramica" {
            item.add_css_class("selected");
        }
        navigation.append(&item);
    }

    let content = GtkBox::new(Orientation::Vertical, 16);
    content.set_hexpand(true);
    content.add_css_class("ready-content");

    let card = GtkBox::new(Orientation::Vertical, 10);
    card.add_css_class("ready-card");

    let card_title = Label::new(Some("Un unico punto di partenza"));
    card_title.add_css_class("ready-card-title");
    card_title.set_halign(gtk::Align::Start);

    let card_copy = Label::new(Some(
        "Ready Settings raccoglierà le preferenze specifiche di Ready OS.          Le impostazioni profonde di KDE continueranno ad aprirsi nel pannello          nativo KDE System Settings.",
    ));
    card_copy.add_css_class("ready-body");
    card_copy.set_halign(gtk::Align::Start);
    card_copy.set_xalign(0.0);
    card_copy.set_wrap(true);

    let open_kde = Button::with_label("Apri KDE System Settings");
    open_kde.add_css_class("ready-primary");

    let status = Label::new(Some(
        "Prototipo iniziale: le sezioni Ready OS verranno aggiunte e verificate una alla volta.",
    ));
    status.add_css_class("ready-muted");
    status.set_halign(gtk::Align::Start);
    status.set_wrap(true);

    let status_for_button = status.clone();
    open_kde.connect_clicked(move |_| {
        // No shell and no privilege escalation: this only launches KDE's own
        // settings application in the current user's session.
        match Command::new("systemsettings").spawn() {
            Ok(_) => status_for_button.set_text("KDE System Settings avviato."),
            Err(error) => status_for_button.set_text(&format!(
                "Non riesco ad avviare KDE System Settings: {error}"
            )),
        }
    });

    card.append(&card_title);
    card.append(&card_copy);
    card.append(&open_kde);
    card.append(&status);

    let note = Label::new(Some(
        "Le sezioni Privacy, Touch e Recupero input sono in progettazione.          Nessuna modifica di sistema viene applicata da questo prototipo.",
    ));
    note.add_css_class("ready-note");
    note.set_halign(gtk::Align::Start);
    note.set_wrap(true);

    content.append(&card);
    content.append(&note);
    body.append(&navigation);
    body.append(&content);
    root.append(&body);

    let window = ApplicationWindow::builder()
        .application(app)
        .title("Ready Settings")
        .default_width(980)
        .default_height(680)
        .child(&root)
        .build();

    window.present();
}

fn install_styles() {
    let provider = CssProvider::new();
    // gtk4-rs 0.11.5 exposes load_from_data in the default GTK 4.0 API
    // set. Keep this compatibility call local instead of requiring a newer
    // system GTK solely for CSS loading.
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
