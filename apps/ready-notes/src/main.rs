use gtk::prelude::*;
use gtk::{
    Application, ApplicationWindow, Box as GtkBox, Button, CssProvider, FileChooserAction,
    FileChooserNative, Label, Orientation, ScrolledWindow, TextBuffer, TextView,
    STYLE_PROVIDER_PRIORITY_APPLICATION,
};
use gtk::gdk;
use std::{fs, path::PathBuf};

const APP_ID: &str = "org.readyos.notes";
const MAX_NOTE_BYTES: u64 = 5 * 1024 * 1024;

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

    let title = Label::new(Some("READY OS  /  NOTES"));
    title.add_css_class("ready-eyebrow");
    title.set_halign(gtk::Align::Start);
    root.append(&title);

    let toolbar = GtkBox::new(Orientation::Horizontal, 8);
    let new_button = Button::with_label("New");
    let open_button = Button::with_label("Open…");
    let save_button = Button::with_label("Save as…");
    for button in [&new_button, &open_button, &save_button] {
        button.add_css_class("ready-action");
        toolbar.append(button);
    }
    root.append(&toolbar);

    let buffer = TextBuffer::new(None);
    let editor = TextView::with_buffer(&buffer);
    editor.set_wrap_mode(gtk::WrapMode::WordChar);
    editor.set_monospace(false);
    editor.set_left_margin(18);
    editor.set_right_margin(18);
    editor.set_top_margin(18);
    editor.set_bottom_margin(18);
    editor.add_css_class("ready-editor");

    let scroll = ScrolledWindow::new();
    scroll.set_hexpand(true);
    scroll.set_vexpand(true);
    scroll.set_child(Some(&editor));
    scroll.add_css_class("ready-editor-frame");
    root.append(&scroll);

    let status = Label::new(Some("Unsaved note"));
    status.add_css_class("ready-muted");
    status.set_halign(gtk::Align::Start);
    root.append(&status);

    let window = ApplicationWindow::builder()
        .application(app)
        .title("Ready Notes")
        .default_width(920)
        .default_height(700)
        .child(&root)
        .build();

    new_button.connect_clicked({
        let buffer = buffer.clone();
        let status = status.clone();
        move |_| {
            buffer.set_text("");
            status.set_text("New note — not saved");
        }
    });

    open_button.connect_clicked({
        let window = window.clone();
        let buffer = buffer.clone();
        let status = status.clone();
        move |_| {
            let dialog = FileChooserNative::new(
                Some("Open note"),
                Some(&window),
                FileChooserAction::Open,
                Some("Open"),
                Some("Cancel"),
            );
            let buffer = buffer.clone();
            let status = status.clone();
            dialog.connect_response(move |chooser, response| {
                if response == gtk::ResponseType::Accept {
                    if let Some(file) = chooser.file() {
                        if let Some(path) = file.path() {
                            match read_note(&path) {
                                Ok(text) => {
                                    buffer.set_text(&text);
                                    status.set_text(&format!("Opened {}", path.display()));
                                }
                                Err(error) => status.set_text(&error),
                            }
                        } else {
                            status.set_text("The selected document is not a local file.");
                        }
                    }
                }
                chooser.destroy();
            });
            dialog.show();
        }
    });

    save_button.connect_clicked({
        let window = window.clone();
        let buffer = buffer.clone();
        let status = status.clone();
        move |_| {
            let dialog = FileChooserNative::new(
                Some("Save note"),
                Some(&window),
                FileChooserAction::Save,
                Some("Save"),
                Some("Cancel"),
            );
            dialog.set_current_name(Some("Notes.md"));
            let buffer = buffer.clone();
            let status = status.clone();
            dialog.connect_response(move |chooser, response| {
                if response == gtk::ResponseType::Accept {
                    if let Some(file) = chooser.file() {
                        if let Some(path) = file.path() {
                            let text = buffer.text(
                                &buffer.start_iter(),
                                &buffer.end_iter(),
                                true,
                            );
                            match fs::write(&path, text.as_str()) {
                                Ok(()) => status.set_text(&format!("Saved {}", path.display())),
                                Err(error) => status.set_text(&format!("Save failed: {error}")),
                            }
                        } else {
                            status.set_text("Choose a local destination to save this note.");
                        }
                    }
                }
                chooser.destroy();
            });
            dialog.show();
        }
    });

    window.present();
}

fn read_note(path: &PathBuf) -> Result<String, String> {
    let metadata = fs::metadata(path).map_err(|error| format!("Cannot inspect file: {error}"))?;
    if metadata.len() > MAX_NOTE_BYTES {
        return Err("This note is larger than the 5 MiB safety limit.".to_owned());
    }
    fs::read_to_string(path).map_err(|error| format!("Cannot read this text file: {error}"))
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
    use super::{MAX_NOTE_BYTES, read_note};
    use std::{fs, path::PathBuf};

    #[test]
    fn reads_utf8_markdown() {
        let path = PathBuf::from(std::env::temp_dir()).join("ready-notes-test.md");
        fs::write(&path, "# Ready OS\nHello").unwrap();
        assert_eq!(read_note(&path).unwrap(), "# Ready OS\nHello");
        let _ = fs::remove_file(path);
    }

    #[test]
    fn note_size_limit_is_five_mib() {
        assert_eq!(MAX_NOTE_BYTES, 5 * 1024 * 1024);
    }
}
