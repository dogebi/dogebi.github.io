---
title: "Keyboard shortcuts · Development · Argus Docs"
description: "This page describes the Keyboard shortcuts section on the Settings page: the global shortcut to show or hide Argus, and the full shortcut reference."
url: "https://argustask.com/en/docs/dev/guide/settings/shortcuts/"
---

/

[Home](https://argustask.com/argus/en/) [Download Argus v0.10.0](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# Keyboard shortcuts

This page describes the **Keyboard shortcuts** section on the Settings page: the global shortcut to show or hide Argus, and the full shortcut reference. For measurements and trade-offs behind global shortcuts, see [Global shortcut](https://argustask.com/argus/en/docs/dev/design/hotkey/).

## [Global shortcut](https://argustask.com/en/docs/dev/guide/settings/shortcuts/#global-shortcut)

The global shortcut to show or hide Argus defaults to Ctrl+Alt+Esc and works in most programs.

- The switch on the right disables the shortcut while keeping the current combination so turning it back on restores it.
- **Restore default** resets the shortcut to Ctrl+Alt+Esc.
- If the combination is already in use by another program, the card shows the reason and a **Retry** button below. Once the conflicting program exits, Argus also retries automatically the next time the window is shown.

Steps to change the combination:

1. Click **Change**. The recording field shows the current combination.
2. Hold the modifier keys, then press and release the main key. The combination is saved and enabled immediately.

While recording, press Esc or click **Cancel** to stop recording, or press Backspace alone to turn off the shortcut. Switching away, hiding the window, or leaving recording idle for 15 seconds ends recording and keeps the previous setting.

## [Key combination rules](https://argustask.com/en/docs/dev/guide/settings/shortcuts/#key-combination-rules)

A combination must include at least one of Ctrl, Alt, or Win together with one ordinary key. F13–F24 can be used alone; Shift+F1–F9 and Shift+F11 require confirmation before saving.

The following Windows global shortcut rules apply:

- Left and right modifier keys are equivalent, such as left Ctrl and right Ctrl.
- Modifier-only combinations cannot be used, such as Left Ctrl+Right Ctrl+Left Alt.
- Only one ordinary key is allowed; two ordinary keys cannot be combined, such as numpad `+` and `-`.
- Hold the modifier keys before pressing the ordinary key.

Caps Lock, Num Lock, and Scroll Lock are lock keys and do not act as modifiers.

## [Conflict warnings and keyboard layouts](https://argustask.com/en/docs/dev/guide/settings/shortcuts/#conflict-warnings-and-keyboard-layouts)

Conflict warnings and key mapping during recording work as follows:

- System-reserved combinations and common editing shortcuts such as Ctrl+C and Ctrl+V are flagged as conflicts while recording, and some common combinations require confirmation before saving.
- Ctrl+Shift+Esc is configured under **Settings → Permissions → Replace Task Manager**.
- Ctrl+Pause is interpreted by Windows as Break; choose another main key instead.
- The main key and printable key names follow the current Windows keyboard layout, including Cyrillic letters and symbol keys on AZERTY, QWERTZ, and Japanese layouts. Switching the interface language keeps the saved combination.
- AltGr character input may share Windows mappings with Ctrl+Alt combinations; choosing a combination such as Ctrl+Shift reduces conflicts.

## [Shortcut reference](https://argustask.com/en/docs/dev/guide/settings/shortcuts/#shortcut-reference)

**View shortcuts** under **Keyboard shortcuts** opens the full key reference, including the configured global shortcut, page switching, temporary pause, process actions, and history chart controls; press Esc to close the dialog.

Last updated December 22, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/guide/settings/shortcuts.md)

### On this page

[Global shortcut](https://argustask.com/en/docs/dev/guide/settings/shortcuts/#global-shortcut) [Key combination rules](https://argustask.com/en/docs/dev/guide/settings/shortcuts/#key-combination-rules) [Conflict warnings and keyboard layouts](https://argustask.com/en/docs/dev/guide/settings/shortcuts/#conflict-warnings-and-keyboard-layouts) [Shortcut reference](https://argustask.com/en/docs/dev/guide/settings/shortcuts/#shortcut-reference)
