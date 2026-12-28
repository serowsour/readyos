use gtk::gdk;
use gtk::prelude::*;
use gtk::{
    Application, ApplicationWindow, Box as GtkBox, Button, CssProvider, Entry, Grid, Label,
    Orientation, STYLE_PROVIDER_PRIORITY_APPLICATION,
};
use std::{cell::RefCell, rc::Rc};

const APP_ID: &str = "org.readyos.calc";

fn main() {
    let app = Application::builder().application_id(APP_ID).build();
    app.connect_activate(build_ui);
    app.run();
}

fn build_ui(app: &Application) {
    install_styles();

    let root = GtkBox::new(Orientation::Vertical, 14);
    root.set_margin_top(22);
    root.set_margin_bottom(22);
    root.set_margin_start(22);
    root.set_margin_end(22);
    root.add_css_class("ready-window");

    let brand = Label::new(Some("READY OS  /  CALCULATOR"));
    brand.add_css_class("ready-eyebrow");
    brand.set_halign(gtk::Align::Start);
    root.append(&brand);

    let display = Entry::new();
    display.set_editable(false);
    display.set_focusable(false);
    display.set_alignment(1.0);
    display.set_text("0");
    display.add_css_class("ready-display");
    display.set_height_request(76);
    root.append(&display);

    let status = Label::new(Some("Ready for a calculation"));
    status.add_css_class("ready-status");
    status.set_halign(gtk::Align::Start);
    root.append(&status);

    let grid = Grid::builder()
        .column_spacing(8)
        .row_spacing(8)
        .column_homogeneous(true)
        .row_homogeneous(true)
        .build();
    grid.set_vexpand(true);
    root.append(&grid);

    let expression = Rc::new(RefCell::new(String::new()));
    let keys = [
        ("C", 0, 0),
        ("(", 1, 0),
        (")", 2, 0),
        ("÷", 3, 0),
        ("7", 0, 1),
        ("8", 1, 1),
        ("9", 2, 1),
        ("×", 3, 1),
        ("4", 0, 2),
        ("5", 1, 2),
        ("6", 2, 2),
        ("−", 3, 2),
        ("1", 0, 3),
        ("2", 1, 3),
        ("3", 2, 3),
        ("+", 3, 3),
        ("±", 0, 4),
        ("0", 1, 4),
        (".", 2, 4),
        ("=", 3, 4),
    ];

    for (label, column, row) in keys {
        let button = Button::with_label(label);
        button.add_css_class("ready-key");
        if ["÷", "×", "−", "+"].contains(&label) {
            button.add_css_class("ready-operator");
        }
        if label == "=" {
            button.add_css_class("ready-equals");
        }
        if label == "C" {
            button.add_css_class("ready-clear");
        }
        button.set_hexpand(true);
        button.set_vexpand(true);

        let expression_state = Rc::clone(&expression);
        let display_widget = display.clone();
        let status_widget = status.clone();
        button.connect_clicked(move |_| {
            let key = label;
            if key == "C" {
                expression_state.borrow_mut().clear();
                display_widget.set_text("0");
                status_widget.set_text("Cleared");
                return;
            }

            if key == "=" {
                let current = expression_state.borrow().clone();
                match evaluate_expression(&current) {
                    Ok(value) => {
                        let formatted = format_value(value);
                        *expression_state.borrow_mut() = formatted.clone();
                        display_widget.set_text(&formatted);
                        status_widget.set_text("Calculation complete");
                    }
                    Err(message) => {
                        status_widget.set_text(&message);
                    }
                }
                return;
            }

            let mut next = expression_state.borrow().clone();
            match key {
                "±" => {
                    if next.starts_with('-') {
                        next.remove(0);
                    } else if !next.is_empty() {
                        next.insert(0, '-');
                    }
                }
                "÷" => next.push('/'),
                "×" => next.push('*'),
                "−" => next.push('-'),
                _ => next.push_str(key),
            }

            *expression_state.borrow_mut() = next.clone();
            display_widget.set_text(if next.is_empty() { "0" } else { &next });
            status_widget.set_text(" ");
        });
        grid.attach(&button, column, row, 1, 1);
    }

    let backspace = Button::with_label("⌫");
    backspace.add_css_class("ready-secondary");
    let expression_state = Rc::clone(&expression);
    let display_widget = display.clone();
    backspace.connect_clicked(move |_| {
        expression_state.borrow_mut().pop();
        let text = expression_state.borrow().clone();
        display_widget.set_text(if text.is_empty() { "0" } else { &text });
    });
    root.append(&backspace);

    let window = ApplicationWindow::builder()
        .application(app)
        .title("Ready Calc")
        .default_width(420)
        .default_height(610)
        .resizable(true)
        .child(&root)
        .build();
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

fn format_value(value: f64) -> String {
    if value == 0.0 {
        return "0".to_owned();
    }
    let mut result = format!("{value:.10}");
    if result.contains('.') {
        while result.ends_with('0') {
            result.pop();
        }
        if result.ends_with('.') {
            result.pop();
        }
    }
    result
}

#[derive(Debug)]
struct Parser {
    input: Vec<char>,
    position: usize,
}

impl Parser {
    fn new(input: &str) -> Self {
        Self {
            input: input.chars().collect(),
            position: 0,
        }
    }

    fn skip_whitespace(&mut self) {
        while self
            .input
            .get(self.position)
            .is_some_and(|ch| ch.is_whitespace())
        {
            self.position += 1;
        }
    }

    fn expression(&mut self, min_precedence: u8) -> Result<f64, String> {
        let mut left = self.unary()?;

        loop {
            self.skip_whitespace();
            let Some(operator) = self.input.get(self.position).copied() else {
                break;
            };
            let precedence = match operator {
                '+' | '-' => 1,
                '*' | '/' => 2,
                _ => break,
            };
            if precedence < min_precedence {
                break;
            }

            self.position += 1;
            let right = self.expression(precedence + 1)?;
            left = match operator {
                '+' => left + right,
                '-' => left - right,
                '*' => left * right,
                '/' if right == 0.0 => return Err("Cannot divide by zero".to_owned()),
                '/' => left / right,
                _ => unreachable!(),
            };
            if !left.is_finite() {
                return Err("The result is outside the supported numeric range".to_owned());
            }
        }

        Ok(left)
    }

    fn unary(&mut self) -> Result<f64, String> {
        self.skip_whitespace();
        match self.input.get(self.position) {
            Some('+') => {
                self.position += 1;
                self.unary()
            }
            Some('-') => {
                self.position += 1;
                Ok(-self.unary()?)
            }
            _ => self.primary(),
        }
    }

    fn primary(&mut self) -> Result<f64, String> {
        self.skip_whitespace();
        match self.input.get(self.position) {
            Some('(') => {
                self.position += 1;
                let value = self.expression(0)?;
                self.skip_whitespace();
                if self.input.get(self.position) != Some(&')') {
                    return Err("Missing closing parenthesis".to_owned());
                }
                self.position += 1;
                Ok(value)
            }
            Some(ch) if ch.is_ascii_digit() || *ch == '.' => self.number(),
            _ => Err("Enter a number or a parenthesised expression".to_owned()),
        }
    }

    fn number(&mut self) -> Result<f64, String> {
        let start = self.position;
        let mut decimal_seen = false;
        while let Some(ch) = self.input.get(self.position) {
            if ch.is_ascii_digit() {
                self.position += 1;
            } else if *ch == '.' && !decimal_seen {
                decimal_seen = true;
                self.position += 1;
            } else {
                break;
            }
        }

        let text: String = self.input[start..self.position].iter().collect();
        if text == "." {
            return Err("A decimal point must be part of a number".to_owned());
        }
        text.parse::<f64>().map_err(|_| "Invalid number".to_owned())
    }
}

pub fn evaluate_expression(input: &str) -> Result<f64, String> {
    let mut parser = Parser::new(input);
    let value = parser.expression(0)?;
    parser.skip_whitespace();
    if parser.position != parser.input.len() {
        return Err("Unexpected character in expression".to_owned());
    }
    if !value.is_finite() {
        return Err("The result is outside the supported numeric range".to_owned());
    }
    Ok(value)
}

#[cfg(test)]
mod tests {
    use super::evaluate_expression;

    #[test]
    fn multiplication_has_precedence_over_addition() {
        assert_eq!(evaluate_expression("2 + 3 * 4").unwrap(), 14.0);
    }

    #[test]
    fn parentheses_override_precedence() {
        assert_eq!(evaluate_expression("(2 + 3) * 4").unwrap(), 20.0);
    }

    #[test]
    fn unary_signs_are_supported() {
        assert_eq!(evaluate_expression("-5 + +2").unwrap(), -3.0);
    }

    #[test]
    fn division_by_zero_is_reported() {
        assert!(evaluate_expression("10 / (3 - 3)").is_err());
    }

    #[test]
    fn trailing_input_is_rejected() {
        assert!(evaluate_expression("2 + 2 abc").is_err());
    }
}
