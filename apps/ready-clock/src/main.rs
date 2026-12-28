use chrono::Local;
use gtk::gdk;
use gtk::glib;
use gtk::prelude::*;
use gtk::{
    Application, ApplicationWindow, Box as GtkBox, Button, CssProvider, Label, Orientation,
    STYLE_PROVIDER_PRIORITY_APPLICATION,
};
use std::{
    cell::RefCell,
    rc::Rc,
    time::{Duration, Instant},
};

const APP_ID: &str = "org.readyos.clock";

#[derive(Default)]
struct Stopwatch {
    accumulated: Duration,
    started_at: Option<Instant>,
}

impl Stopwatch {
    fn elapsed(&self) -> Duration {
        self.accumulated + self.started_at.map(|value| value.elapsed()).unwrap_or_default()
    }

    fn toggle(&mut self) {
        match self.started_at.take() {
            Some(started) => self.accumulated += started.elapsed(),
            None => self.started_at = Some(Instant::now()),
        }
    }

    fn reset(&mut self) {
        self.accumulated = Duration::ZERO;
        self.started_at = None;
    }

    fn is_running(&self) -> bool {
        self.started_at.is_some()
    }
}

fn main() {
    let app = Application::builder().application_id(APP_ID).build();
    app.connect_activate(build_ui);
    app.run();
}

fn build_ui(app: &Application) {
    install_styles();

    let root = GtkBox::new(Orientation::Vertical, 18);
    root.set_margin_top(26);
    root.set_margin_bottom(26);
    root.set_margin_start(26);
    root.set_margin_end(26);
    root.add_css_class("ready-window");

    let title = Label::new(Some("READY OS  /  CLOCK"));
    title.add_css_class("ready-eyebrow");
    title.set_halign(gtk::Align::Start);
    root.append(&title);

    let time = Label::new(Some("--:--:--"));
    time.add_css_class("ready-time");
    time.set_halign(gtk::Align::Center);
    root.append(&time);

    let date = Label::new(Some("Loading local date…"));
    date.add_css_class("ready-date");
    date.set_halign(gtk::Align::Center);
    root.append(&date);

    let separator = gtk::Separator::new(Orientation::Horizontal);
    root.append(&separator);

    let stopwatch_title = Label::new(Some("Stopwatch"));
    stopwatch_title.add_css_class("ready-section-title");
    stopwatch_title.set_halign(gtk::Align::Start);
    root.append(&stopwatch_title);

    let stopwatch_label = Label::new(Some("00:00.0"));
    stopwatch_label.add_css_class("ready-stopwatch");
    stopwatch_label.set_halign(gtk::Align::Center);
    root.append(&stopwatch_label);

    let actions = GtkBox::new(Orientation::Horizontal, 10);
    actions.set_halign(gtk::Align::Center);
    let start_button = Button::with_label("Start");
    start_button.add_css_class("ready-primary");
    let reset_button = Button::with_label("Reset");
    reset_button.add_css_class("ready-secondary");
    actions.append(&start_button);
    actions.append(&reset_button);
    root.append(&actions);

    let state = Rc::new(RefCell::new(Stopwatch::default()));

    start_button.connect_clicked({
        let state = Rc::clone(&state);
        let button = start_button.clone();
        move |_| {
            let mut stopwatch = state.borrow_mut();
            stopwatch.toggle();
            button.set_label(if stopwatch.is_running() { "Pause" } else { "Resume" });
        }
    });

    reset_button.connect_clicked({
        let state = Rc::clone(&state);
        let label = stopwatch_label.clone();
        let button = start_button.clone();
        move |_| {
            state.borrow_mut().reset();
            label.set_text("00:00.0");
            button.set_label("Start");
        }
    });

    let time_label = time.clone();
    let date_label = date.clone();
    let stopwatch_label_for_timer = stopwatch_label.clone();
    let state_for_timer = Rc::clone(&state);
    glib::timeout_add_local(Duration::from_millis(100), move || {
        let now = Local::now();
        time_label.set_text(&now.format("%H:%M:%S").to_string());
        date_label.set_text(&now.format("%A, %d %B %Y").to_string());

        let elapsed = state_for_timer.borrow().elapsed();
        stopwatch_label_for_timer.set_text(&format_stopwatch(elapsed));
        glib::ControlFlow::Continue
    });

    let window = ApplicationWindow::builder()
        .application(app)
        .title("Ready Clock")
        .default_width(520)
        .default_height(520)
        .child(&root)
        .build();
    window.present();
}

fn format_stopwatch(duration: Duration) -> String {
    let minutes = duration.as_secs() / 60;
    let seconds = duration.as_secs() % 60;
    let tenths = duration.subsec_millis() / 100;
    format!("{minutes:02}:{seconds:02}.{tenths}")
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
    use super::format_stopwatch;
    use std::time::Duration;

    #[test]
    fn stopwatch_formats_minutes_seconds_and_tenths() {
        assert_eq!(
            format_stopwatch(Duration::from_millis(125_500)),
            "02:05.5"
        );
    }

    #[test]
    fn stopwatch_starts_at_zero() {
        assert_eq!(format_stopwatch(Duration::ZERO), "00:00.0");
    }
}
