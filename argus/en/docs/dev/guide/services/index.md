---
title: "Services and Startup · Development · Argus Docs"
description: "The Services page lists Windows services so you can start or stop them and change their startup types."
url: "https://argustask.com/en/docs/dev/guide/services/"
---

[Home](https://argustask.com/argus/en/) [Download Argus v0.10.0](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# Services and Startup

The Services page lists Windows services so you can start or stop them and change their startup types. The Startup page lists programs that run at sign-in so you can enable or disable them. This page also covers column widths and deleting items on both pages.

On Services and Startup, click a row to select it and click again to deselect.

Items on both pages support notes and pinning; see [Notes and pinning](https://argustask.com/argus/en/docs/dev/guide/#notes-and-pinning). For copying list rows, see [Copying](https://argustask.com/argus/en/docs/dev/guide/processes/#copying); for text-column sorting rules, see [Sorting rules](https://argustask.com/argus/en/docs/dev/guide/processes/#sorting-rules).

## [Services Page](https://argustask.com/en/docs/dev/guide/services/#services-page)

The **Start**, **Stop**, and **Restart** buttons for the selected service are located in the [Page bar](https://argustask.com/argus/en/docs/dev/guide/#page-bar). To see which services are hosted by a `svchost.exe` process, check the Processes page; see [Apps](https://argustask.com/argus/en/docs/dev/guide/processes/#apps).

![Services page: lists each service's display name, service name, PID, status, startup type, and description, with Start, Stop, and Restart buttons on the right of the page bar and a footer showing 12 running out of 15 services](https://argustask.com/argus/_next/static/media/services-en-light.0uskn3rw8eb38.png)

![Services page: lists each service's display name, service name, PID, status, startup type, and description, with Start, Stop, and Restart buttons on the right of the page bar and a footer showing 12 running out of 15 services](https://argustask.com/argus/_next/static/media/services-en-dark.1o6tr8mv6aydt.png)

### [Jumping by First Character](https://argustask.com/en/docs/dev/guide/services/#jumping-by-first-character)

While the list has focus, press a letter or digit key to select the next service whose display name starts with that character. Press it again to advance to the next match, wrapping around to the top at the end of the list, just like Windows Services. Chinese display names match by pinyin initials.

### [Changing Startup Type](https://argustask.com/en/docs/dev/guide/services/#changing-startup-type)

The Services page lets you change a service's **Startup type** (**Automatic**, **Automatic (Delayed Start)**, **Manual**, or **Disabled**). When Windows denies changing the startup type of a packaged app service, you can confirm writing the change directly to the registry, except for services protected by Windows launch protection. Services requiring a reboot are labeled in the list.

### [Filtering Services](https://argustask.com/en/docs/dev/guide/services/#filtering-services)

The filter for the Services page sits in the **Status** column header: click ⌄ at the right edge of the header to select **All**, **Running**, or **Stopped**. When a filter is active, the button turns into an accent-colored funnel icon; clicking the rest of the header still sorts by that column.

Search by service or display name (`name:`), description (`desc:`), `pid:`, status (`state:`), startup type (`start:`), `path:`, logon `account:`, or `note:`. For example, `state:stopped start:manual` lists stopped services with manual startup. Pending changes to startup type match the new value.

If the selected service is hidden by a filter or search, the Start, Stop, and Restart buttons in the page bar become disabled. When the service becomes visible again, it remains selected.

## [Startup Page](https://argustask.com/en/docs/dev/guide/services/#startup-page)

The Startup page lists registry Run entries, items in the Startup folder, packaged app startup tasks installed for the current account, and non-system scheduled tasks with logon, boot, or time triggers. While visible, the page refreshes every 10 seconds and reloads when you switch back to it.

![Startup page: lists startup items such as OneDrive, Snipaste, and Steam with publisher, enabled switch, location, and command; an item whose file no longer exists is flagged, and the footer shows 5 enabled out of 7 items](https://argustask.com/argus/_next/static/media/startup-en-light.06fqyl5n-x7a6.png)

![Startup page: lists startup items such as OneDrive, Snipaste, and Steam with publisher, enabled switch, location, and command; an item whose file no longer exists is flagged, and the footer shows 5 enabled out of 7 items](https://argustask.com/argus/_next/static/media/startup-en-dark.1q-m9uju0tiij.png)

Multiple startup tasks from the same app are listed separately. Names prefer the program description or the packaged app's localized name, while script-host tasks keep their task name; the raw entry name or task path remains searchable and appears in the name tooltip. Missing or broken items are flagged. When checking a scheduled task's executable file, Argus strips outer matching quotes from the path; if only a filename is given, Argus looks in the task's **Start in** directory first. Scheduled tasks show their trigger types in the **Trigger** column (Logon, Boot, Timed, Daily, Weekly, or Monthly, separated by middle dots when there are several); the column is empty for registry, Startup folder, and app package items.

### [Find startup items](https://argustask.com/en/docs/dev/guide/services/#find-startup-items)

Search by name, original entry name, publisher, command, path, location, enabled state, trigger, and note. For example, `location:task trigger:logon enabled:false` finds disabled scheduled tasks triggered at logon. Items with an unknown state match neither `enabled:true` nor `enabled:false`.

Use the arrow on the right of **Location** to select **All**, **Registry**, **Startup folder**, **App package**, or **Scheduled task** across all user scopes. An active filter appears as an accent-colored funnel. Click elsewhere in the header to sort.

### [Enable or disable startup items](https://argustask.com/en/docs/dev/guide/services/#enable-or-disable-startup-items)

Click the switch, double-click the row, or use the context menu for a startup item or scheduled task. With a row selected, press Space or Enter to toggle it. Classic startup items and packaged app startup tasks share their state with Windows Task Manager. Scheduled tasks share theirs with Task Scheduler.

When sorted by **Status**, the switch and enabled count update in place after confirmation. If rows need reordering, a pause icon replaces the sort arrow and the status bar displays “Sorting paused”. Toggle multiple items in place. Moving the pointer away sorts the list and keeps the selected item selected. With a keyboard, press Esc or move focus away. With touch, sorting resumes after a brief pause in tapping.

Turn off **Pause sorting while hovering** in [Language and appearance](https://argustask.com/argus/en/docs/dev/guide/settings/appearance/) to sort after the toggle animation. Clicking a header or changing the search or filter immediately applies the new order.

All items can be enumerated with standard permissions. Current-user startup items and standard scheduled tasks can be toggled with standard permissions; "All users" startup items and elevated, other-account, or SYSTEM scheduled tasks require administrator permissions. Whether a scheduled task can be modified depends on its own security permissions, so some tasks remain denied even when running as administrator. When an app forbids manual changes or its state cannot be read temporarily, the switch is disabled with an explanation.

After enabling a packaged app startup task, it will run on the next sign-in. If Windows Task Manager still shows the old state, reopen Task Manager to verify.

## [Column Widths](https://argustask.com/en/docs/dev/guide/services/#column-widths)

Columns on the Services and Startup pages size to their content, while the last column stretches to fill the right edge of the table with no empty gap: **Description** on Services and **Command** on Startup.

Columns such as **PID**, **Status**, **Startup type**, and **Location** stay compact to fit their content. **Name**, **Service name**, and **Publisher** size to fit most items in the full list, truncating unusually long outliers with an ellipsis (hover to view the full text). Widths are calculated from the full loaded list, so searching and filtering do not shift column widths.

As the window narrows, text columns such as Name shrink first so the last column keeps roughly one-third of the table width. When the window is wide enough that the last column fits completely, text columns expand to show their full content. When every column reaches its minimum width and still cannot fit, a horizontal scrollbar appears at the bottom of the table, just like on the Processes and Connections pages.

Drag a column divider to resize that column; the last column adjusts in tandem. Narrowing a column gives space to the last column; widening a column takes space from the last column and other text columns down to their minimum widths, so the table never scrolls horizontally.

Manual column widths are saved across restarts. If the window narrows too far to fit, manually resized columns also shrink proportionally. Double-click a column divider to restore content-based sizing for that column.

## [Deleting Services and Startup Items](https://argustask.com/en/docs/dev/guide/services/#deleting-services-and-startup-items)

The context menu on both the Services and Startup pages includes **Delete**, which runs after confirmation in a dialog.

Caution

Verify a service's purpose before deleting it: deleting a service removes the service and its configuration from Windows, while leaving its executable file on disk.

Deletion behavior and requirements are as follows:

- **Services**: If the service is still running, or if its executable lives in the Windows directory and may belong to Windows, the confirmation dialog shows an extra warning. Services that are still running or open in another program are marked for deletion and removed by Windows once stopped and released. Argus's own privileged service can only be uninstalled from Settings.
- **Startup items**: Registry items delete the corresponding value, Startup folder files are moved to the Recycle Bin along with their enabled-state record, and scheduled tasks are removed from Task Scheduler; the target executables are left untouched. Packaged app startup tasks belong to their app and can only be disabled.

Deleting a service requires the privileged service or running Argus as administrator. Deleting "All users" startup items or elevated, other-account, or SYSTEM scheduled tasks requires running Argus as administrator; some scheduled tasks restrict deletion even for administrators.

If deletion fails, a notification explains why (such as insufficient permissions, item no longer exists, or incompatible privileged service version), and `argus.log` records the failing step and error code.

Last updated December 27, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/guide/services.md)

### On this page

[Services Page](https://argustask.com/en/docs/dev/guide/services/#services-page) [Jumping by First Character](https://argustask.com/en/docs/dev/guide/services/#jumping-by-first-character) [Changing Startup Type](https://argustask.com/en/docs/dev/guide/services/#changing-startup-type) [Filtering Services](https://argustask.com/en/docs/dev/guide/services/#filtering-services) [Startup Page](https://argustask.com/en/docs/dev/guide/services/#startup-page) [Find startup items](https://argustask.com/en/docs/dev/guide/services/#find-startup-items) [Enable or disable startup items](https://argustask.com/en/docs/dev/guide/services/#enable-or-disable-startup-items) [Column Widths](https://argustask.com/en/docs/dev/guide/services/#column-widths) [Deleting Services and Startup Items](https://argustask.com/en/docs/dev/guide/services/#deleting-services-and-startup-items)
