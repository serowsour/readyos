use ksni::{Status, Tray, TrayMethods, menu::StandardItem};
use serde::{Deserialize, Serialize};
use std::{env, fs, path::PathBuf, time::Duration};
use tokio::{
    process::Command,
    sync::mpsc,
    time::{Instant, sleep_until},
};

const AUTOMATIC_CHECK_INTERVAL: Duration = Duration::from_secs(12 * 60 * 60);
const INITIAL_CHECK_DELAY: Duration = Duration::from_secs(75);
const FOLLOW_UP_CHECK_DELAY: Duration = Duration::from_secs(75);

#[derive(Clone, Debug)]
enum TrayAction {
    CheckNow,
    ReviewAndInstall,
}

#[derive(Clone)]
struct UpdateTray {
    pending_count: usize,
    checked: bool,
    action_tx: mpsc::UnboundedSender<TrayAction>,
}

impl UpdateTray {
    fn set_result(&mut self, count: usize) {
        self.pending_count = count;
        self.checked = true;
    }
}

impl Tray for UpdateTray {
    const MENU_ON_ACTIVATE: bool = true;

    fn id(&self) -> String {
        "readyos-update-agent".to_owned()
    }

    fn title(&self) -> String {
        if self.pending_count > 0 {
            format!("Ready OS — {} updates available", self.pending_count)
        } else if self.checked {
            "Ready OS — system is up to date".to_owned()
        } else {
            "Ready OS — checking updates".to_owned()
        }
    }

    fn icon_name(&self) -> String {
        "readyos-update-center".to_owned()
    }

    fn status(&self) -> Status {
        if self.pending_count > 0 {
            Status::NeedsAttention
        } else if self.checked {
            Status::Passive
        } else {
            Status::Active
        }
    }

    fn menu(&self) -> Vec<ksni::MenuItem<Self>> {
        let check = StandardItem {
            label: "Check for updates now".into(),
            icon_name: "view-refresh".into(),
            activate: Box::new(|this: &mut Self, _| {
                let _ = this.action_tx.send(TrayAction::CheckNow);
            }),
            ..Default::default()
        };

        let mut items: Vec<ksni::MenuItem<Self>> = vec![check.into()];

        if self.pending_count > 0 {
            let review = StandardItem {
                label: format!("Review and install {} updates…", self.pending_count).into(),
                icon_name: "system-software-update".into(),
                activate: Box::new(|this: &mut Self, _| {
                    let _ = this.action_tx.send(TrayAction::ReviewAndInstall);
                }),
                ..Default::default()
            };
            items.push(review.into());
        }

        items
    }
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
struct StoredState {
    last_pending_count: usize,
}

#[derive(Clone, Debug, PartialEq, Eq)]
enum CheckOutcome {
    Available(Vec<String>),
    NoUpdates,
    SkippedMetered,
    Failed(String),
}

fn parse_checkupdates(exit_code: Option<i32>, stdout: &str) -> CheckOutcome {
    let packages: Vec<String> = stdout
        .lines()
        .map(str::trim)
        .filter(|line| !line.is_empty())
        .map(ToOwned::to_owned)
        .collect();

    match exit_code {
        Some(0) if !packages.is_empty() => CheckOutcome::Available(packages),
        Some(0) | Some(2) => CheckOutcome::NoUpdates,
        Some(code) => CheckOutcome::Failed(format!("checkupdates exited with status {code}")),
        None => CheckOutcome::Failed("checkupdates did not return an exit status".to_owned()),
    }
}

fn state_path() -> PathBuf {
    let base = env::var_os("XDG_STATE_HOME")
        .map(PathBuf::from)
        .or_else(|| env::var_os("HOME").map(|home| PathBuf::from(home).join(".local/state")))
        .unwrap_or_else(|| PathBuf::from("/tmp"));

    base.join("readyos").join("update-agent.json")
}

fn load_state() -> StoredState {
    fs::read(state_path())
        .ok()
        .and_then(|bytes| serde_json::from_slice(&bytes).ok())
        .unwrap_or_default()
}

fn save_state(state: &StoredState) {
    let path = state_path();
    let Some(parent) = path.parent() else {
        return;
    };

    if let Err(error) = fs::create_dir_all(parent) {
        eprintln!("Ready OS Update Agent: cannot create state directory: {error}");
        return;
    }

    match serde_json::to_vec_pretty(state) {
        Ok(bytes) => {
            if let Err(error) = fs::write(&path, bytes) {
                eprintln!("Ready OS Update Agent: cannot save state: {error}");
            }
        }
        Err(error) => eprintln!("Ready OS Update Agent: cannot serialise state: {error}"),
    }
}

async fn known_unmetered_connection() -> bool {
    let output = Command::new("nmcli")
        .args(["-g", "GENERAL.METERED", "device", "show"])
        .output()
        .await;

    let Ok(output) = output else {
        return false;
    };
    if !output.status.success() {
        return false;
    }

    let metered_output = String::from_utf8_lossy(&output.stdout);
    let values: Vec<&str> = metered_output
        .lines()
        .map(str::trim)
        .filter(|value| !value.is_empty())
        .collect();

    !values.is_empty() && values.iter().all(|value| *value == "no")
}

async fn run_check(manual: bool) -> CheckOutcome {
    if !manual && !known_unmetered_connection().await {
        return CheckOutcome::SkippedMetered;
    }

    match Command::new("checkupdates").arg("--nocolor").output().await {
        Ok(output) => parse_checkupdates(
            output.status.code(),
            &String::from_utf8_lossy(&output.stdout),
        ),
        Err(error) => CheckOutcome::Failed(format!(
            "Could not run checkupdates. Install pacman-contrib: {error}"
        )),
    }
}

async fn show_notification(count: usize) {
    let message = format!(
        "{count} package update(s) are available. Dismissing this notification will not clear the Ready OS tray indicator."
    );

    match Command::new("notify-send")
        .arg("--app-name=Ready OS")
        .arg("--icon=readyos-update-center")
        .arg("--expire-time=12000")
        .arg("Ready OS updates available")
        .arg(message)
        .status()
        .await
    {
        Ok(status) if status.success() => {}
        Ok(status) => eprintln!("Ready OS Update Agent: notify-send returned {status}"),
        Err(error) => eprintln!("Ready OS Update Agent: could not send notification: {error}"),
    }
}

async fn open_full_upgrade_terminal() {
    // User-initiated fallback until Ready CLI and the graphical Update Center
    // are implemented. sudo prompts in the terminal; this process never
    // collects, stores or pipes a password.
    match Command::new("konsole")
        .args(["-e", "sudo", "pacman", "-Syu"])
        .spawn()
    {
        Ok(_) => {}
        Err(error) => eprintln!("Ready OS Update Agent: could not open Konsole: {error}"),
    }
}

async fn apply_outcome(
    handle: &ksni::Handle<UpdateTray>,
    stored: &mut StoredState,
    outcome: CheckOutcome,
) {
    match outcome {
        CheckOutcome::Available(packages) => {
            let count = packages.len();
            if count > stored.last_pending_count {
                show_notification(count).await;
            }
            stored.last_pending_count = count;
            save_state(stored);
            let _ = handle.update(|tray| tray.set_result(count)).await;
        }
        CheckOutcome::NoUpdates => {
            stored.last_pending_count = 0;
            save_state(stored);
            let _ = handle.update(|tray| tray.set_result(0)).await;
        }
        CheckOutcome::SkippedMetered => {
            eprintln!(
                "Ready OS Update Agent: automatic check skipped because the connection is metered or NetworkManager could not confirm an unmetered connection."
            );
        }
        CheckOutcome::Failed(message) => {
            eprintln!("Ready OS Update Agent: {message}");
        }
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let (action_tx, mut action_rx) = mpsc::unbounded_channel();
    let stored = load_state();
    let tray = UpdateTray {
        pending_count: stored.last_pending_count,
        checked: stored.last_pending_count > 0,
        action_tx,
    };

    let handle = tray.spawn().await?;
    let mut stored = stored;
    let mut next_automatic_check = Instant::now() + INITIAL_CHECK_DELAY;

    loop {
        tokio::select! {
            _ = sleep_until(next_automatic_check) => {
                apply_outcome(&handle, &mut stored, run_check(false).await).await;
                next_automatic_check = Instant::now() + AUTOMATIC_CHECK_INTERVAL;
            }
            action = action_rx.recv() => {
                match action {
                    Some(TrayAction::CheckNow) => {
                        apply_outcome(&handle, &mut stored, run_check(true).await).await;
                        next_automatic_check = Instant::now() + AUTOMATIC_CHECK_INTERVAL;
                    }
                    Some(TrayAction::ReviewAndInstall) => {
                        open_full_upgrade_terminal().await;
                        next_automatic_check = Instant::now() + FOLLOW_UP_CHECK_DELAY;
                    }
                    None => break,
                }
            }
        }
    }

    Ok(())
}

#[cfg(test)]
mod tests {
    use super::{CheckOutcome, parse_checkupdates};

    #[test]
    fn parses_available_updates() {
        let result = parse_checkupdates(
            Some(0),
            "linux 6.12.1-1 -> 6.12.2-1\nplasma-desktop 6.6.1-1 -> 6.6.2-1\n",
        );
        assert_eq!(
            result,
            CheckOutcome::Available(vec![
                "linux 6.12.1-1 -> 6.12.2-1".to_owned(),
                "plasma-desktop 6.6.1-1 -> 6.6.2-1".to_owned(),
            ])
        );
    }

    #[test]
    fn exit_code_two_means_no_updates() {
        assert_eq!(parse_checkupdates(Some(2), ""), CheckOutcome::NoUpdates);
    }

    #[test]
    fn empty_success_means_no_updates() {
        assert_eq!(parse_checkupdates(Some(0), ""), CheckOutcome::NoUpdates);
    }

    #[test]
    fn failure_does_not_claim_system_is_current() {
        assert!(matches!(
            parse_checkupdates(Some(1), "network error"),
            CheckOutcome::Failed(_)
        ));
    }
}
