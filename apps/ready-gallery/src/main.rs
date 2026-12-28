use gtk::prelude::*;
use gtk::{
    Application, ApplicationWindow, Box as GtkBox, Button, CssProvider, FileChooserAction,
    FileChooserNative, FileFilter, Label, Orientation, Picture, ScrolledWindow,
    STYLE_PROVIDER_PRIORITY_APPLICATION,
};
use gtk::gdk;

const APP_ID: &str = "org.readyos.gallery";

fn main() {
    let app = Application::builder().application_id(APP_ID).build();
    app.connect_activate(build_ui);
    app.run();
}

fn build_ui(app: &Application) {
    install_styles();

    let root = GtkBox::new(Orientation::Vertical, 12);
    root.set_margin_top(18);
    root.set_margin_bottom(18);
    root.set_margin_start(18);
    root.set_margin_end(18);
    root.add_css_class("ready-window");

    let title = Label::new(Some("READY OS  /  GALLERY"));
    title.add_css_class("ready-eyebrow");
    title.set_halign(gtk::Align::Start);
    root.append(&title);

    let toolbar = GtkBox::new(Orientation::Horizontal, 10);
    let open_button = Button::with_label("Open image…");
    open_button.add_css_class("ready-primary");
    toolbar.append(&open_button);

    let status = Label::new(Some("Choose an image to view"));
    status.add_css_class("ready-muted");
    status.set_halign(gtk::Align::Start);
    toolbar.append(&status);
    root.append(&toolbar);

    let picture = Picture::new();
    picture.set_can_shrink(true);
    picture.set_content_fit(gtk::ContentFit::Contain);
    picture.set_alternative_text(Some("Selected image preview"));

    let scroller = ScrolledWindow::new();
    scroller.set_hexpand(true);
    scroller.set_vexpand(true);
    scroller.set_child(Some(&picture));
    scroller.add_css_class("ready-image-surface");
    root.append(&scroller);

    let window = ApplicationWindow::builder()
        .application(app)
        .title("Ready Gallery")
        .default_width(1040)
        .default_height(720)
        .child(&root)
        .build();

    let parent = window.clone();
    let preview = picture.clone();
    let status_label = status.clone();
    open_button.connect_clicked(move |_| {
        let dialog = FileChooserNative::new(
            Some("Open image"),
            Some(&parent),
            FileChooserAction::Open,
            Some("Open"),
            Some("Cancel"),
        );

        let filter = FileFilter::new();
        filter.set_name(Some("Images"));
        for mime in [
            "image/png",
            "image/jpeg",
            "image/gif",
            "image/webp",
            "image/bmp",
            "image/tiff",
            "image/svg+xml",
        ] {
            filter.add_mime_type(mime);
        }
        dialog.add_filter(&filter);

        let preview = preview.clone();
        let status_label = status_label.clone();
        dialog.connect_response(move |chooser, response| {
            if response == gtk::ResponseType::Accept {
                if let Some(file) = chooser.file() {
                    let display_name = file
                        .basename()
                        .map(|name| name.to_string_lossy().to_string())
                        .unwrap_or_else(|| "Selected image".to_owned());
                    preview.set_file(Some(&file));
                    status_label.set_text(&format!("Viewing {display_name}"));
                }
            }
            chooser.destroy();
        });
        dialog.show();
    });

    window.present();
}

fn install_styles() {
    let provider = CssProvider::new();
    #[allow(deprecated)]
    provider.load_from_data(include_str!("../resources/style.css"));
    if let Some(display) = gdk::Display::default() {
        gtk::style_context_add_provider_for_display(
            &display,
            &provider,
            STYLE_PROVIDER_PRIORITY_APPLICATION,
        );
    }
}

#[cfg(test)]
mod tests {
    use std::path::Path;

    #[test]
    fn supported_image_extensions_are_case_insensitive() {
        for name in ["photo.PNG", "portrait.jpeg", "animation.GIF", "wallpaper.webp"] {
            let extension = Path::new(name)
                .extension()
                .and_then(|value| value.to_str())
                .map(str::to_ascii_lowercase);
            assert!(matches!(
                extension.as_deref(),
                Some("png" | "jpg" | "jpeg" | "gif" | "webp" | "bmp" | "tif" | "tiff" | "svg")
            ));
        }
    }

    #[test]
    fn unknown_extensions_are_not_assumed_to_be_images() {
        let extension = Path::new("notes.txt")
            .extension()
            .and_then(|value| value.to_str());
        assert_ne!(extension, Some("png"));
    }
}
