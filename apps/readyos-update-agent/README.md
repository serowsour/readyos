# Ready OS Update Agent

A small user-session process that discovers available system package updates and exposes their state as a KDE/freedesktop StatusNotifierItem.

## Behavior

- Waits briefly after the graphical session starts, then checks at a low frequency.
- Uses NetworkManager to proceed automatically only when it can confirm an unmetered connection. If the connection is metered or unknown, the automatic check is skipped; the user can request a manual check from the tray menu.
- Uses pacman-contrib's checkupdates command. It operates against a separate temporary pacman database rather than writing to the live sync database.
- Sends a desktop notification when the pending update count increases.
- Keeps a StatusNotifierItem visible while updates are pending. Dismissing the notification does not clear the tray state.
- Clears the indicator only after a successful check reports no updates.
- Never installs updates automatically and never asks for, stores, or pipes a password.

## Manual update action

Until Ready CLI and the graphical Update Center are implemented, the tray menu offers a user-initiated Konsole action that opens a full sudo pacman -Syu transaction. The user must review the package transaction and complete authentication in the terminal. No partial upgrade command is used.

## Important boundaries

This agent checks Arch package repository updates only. It does not claim that a signed Ready OS repository exists, and it does not yet publish or install Ready OS-specific packages. The future Ready OS update repository must have signed metadata, package signatures, key distribution and a controlled release process before it is added to this agent.
