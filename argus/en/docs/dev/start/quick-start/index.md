---
title: "Quick start · Development · Argus Docs"
description: "This guide walks through downloading, installing, and launching Argus for the first time, followed by basic tasks on the Processes, Performance, and …"
url: "https://argustask.com/en/docs/dev/start/quick-start/"
---

[Home](https://argustask.com/argus/en/) [Download Argus v0.10.0](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# Quick start

This guide walks through downloading, installing, and launching Argus for the first time, followed by basic tasks on the Processes, Performance, and History pages and keeping Argus running in the background.

## [Download and install](https://argustask.com/en/docs/dev/start/quick-start/#download-and-install)

The installed version supports in-app updates and is recommended for most users. Follow these steps to install:

1. Open the [official download page](https://argustask.com/download/) and download the installer matching your PC's architecture: `Argus_<version>_x64-setup.exe` for x64 PCs or `Argus_<version>_arm64-setup.exe` for ARM64 PCs.
2. Run the installer and approve the Windows administrator prompt.
3. Click **Install** on the setup page.
4. Once installation completes, click **Launch Argus**.

Argus can also be used without installing: the portable version is a single executable. See [Choosing a version](https://argustask.com/argus/en/docs/dev/start/install/#choosing-a-version) for differences between the two editions.

## [Complete the welcome guide](https://argustask.com/en/docs/dev/start/quick-start/#complete-the-welcome-guide)

On first launch, the welcome guide lists the official website and GitHub repository as download sources, then walks through these settings.

1. Display language and theme. Click **Browse community plugins** to find more languages on GitHub. See [Community language plugins](https://argustask.com/argus/en/docs/dev/guide/community-language-plugins/) for installation steps.
2. Navigation position, interface animations, chart animations, and refresh rate.
3. Starting when signing in to Windows, keeping Argus running in the background when closed, and the shortcut to show or hide the window.
4. Tray icon style and metric, and whether to turn on the taskbar and desktop monitors.
5. Automatic update checks, release notifications, update channel, and download source.
6. Optional running as administrator, privileged service, and kernel sensors.
7. Whether to replace Windows Task Manager with Argus.
8. Tips for common actions.

Changes on each step are saved immediately. Click **Skip** or press Esc on any step to finish the guide; it can be reopened anytime from the **About** page.

Tip

If you are not sure whether you need the privileged service, kernel sensors, or Task Manager replacement, skip those steps for now and turn them on later in **Settings**.

## [Get to know the window](https://argustask.com/en/docs/dev/start/quick-start/#get-to-know-the-window)

The window is divided into four areas from top to bottom:

| Area | Contents |
| --- | --- |
| Title bar | Search box for the current page, plus always-on-top, minimize, maximize, and close buttons |
| Navigation bar | Tabs for each page; can also be moved to the left side of the window in Settings |
| Page area | Content of the active page; the page bar holds page-specific controls and the **More actions** menu |
| Status bar | Version number, system counters, refresh controls, and permission indicator |

Press Ctrl+1 through Ctrl+9 to jump directly to a page, or press Ctrl+Tab and Ctrl+Shift+Tab to cycle forward and backward. See [Window layout](https://argustask.com/argus/en/docs/dev/guide/#window-layout) for details on each area.

## [Inspect and end processes](https://argustask.com/en/docs/dev/start/quick-start/#inspect-and-end-processes)

The Processes page lists running programs and their resource usage.

Caution

Ending a process causes any unsaved data in that program to be lost. Pressing Shift+Delete ends the process without asking for confirmation.

Follow these steps to find and end a process:

1. Press Ctrl+1 to open the **Processes** page.
2. Press Ctrl+F and type the program's name to search.
3. Select the target process and press Enter to view its details.
4. Press Delete or Alt+E to end the process, then confirm in the dialog.

Right-clicking a process also lets you change its priority, enable efficiency mode, or add a rule that applies automatically every time the program starts.

## [Check performance](https://argustask.com/en/docs/dev/start/quick-start/#check-performance)

Press Ctrl+2 to open the **Performance** page, then select CPU, Memory, Disk, Network, or GPU from the device list on the left. Right-click the CPU chart to switch between **Overall utilization** and **Logical processors**.

Holding Ctrl pauses updates on the Processes and Performance pages, freezing the charts at that moment until you release the key.

## [Review history](https://argustask.com/en/docs/dev/start/quick-start/#review-history)

While running, Argus records a frame of readings every 5 seconds and keeps 30 days by default. Follow these steps to inspect a past moment:

1. Press Ctrl+6 to open the **History** page.
2. Click the time range button on the left side of the navigation bar to choose 5 minutes, 3 hours, 1 day, 3 days, or a custom range.
3. Click any point on a chart to view the busiest processes at that moment.

## [Keep running in the background](https://argustask.com/en/docs/dev/start/quick-start/#keep-running-in-the-background)

By default, closing the window keeps Argus in the system tray. Sampling, history, and rules continue to run. The tray uses the app icon by default. In the welcome guide or on the **Components** page, select **Trend**, **Share**, **Number**, or **Runner**. Under **Metric to show**, choose CPU, memory, GPU, GPU memory, or disk active time. NPU is also available when detected. Press Ctrl+Alt+Esc to show or hide the window.

## [Frequently asked questions](https://argustask.com/en/docs/dev/start/quick-start/#frequently-asked-questions)

Here are common questions when getting started with Argus.

For other questions, ask in [GitHub Discussions](https://github.com/Ray-lea/Argus/discussions/categories/q-a) or follow the [Contributing guide](https://github.com/Ray-lea/Argus/blob/8b25d72cd360efe37383d2962844a4bc42a4bc18/.github/CONTRIBUTING.md) to report a bug.

Last updated December 27, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/start/quick-start.md)

### On this page

[1 Download and install](https://argustask.com/en/docs/dev/start/quick-start/#download-and-install) [2 Complete the welcome guide](https://argustask.com/en/docs/dev/start/quick-start/#complete-the-welcome-guide) [3 Get to know the window](https://argustask.com/en/docs/dev/start/quick-start/#get-to-know-the-window) [4 Inspect and end processes](https://argustask.com/en/docs/dev/start/quick-start/#inspect-and-end-processes) [5 Check performance](https://argustask.com/en/docs/dev/start/quick-start/#check-performance) [6 Review history](https://argustask.com/en/docs/dev/start/quick-start/#review-history) [7 Keep running in the background](https://argustask.com/en/docs/dev/start/quick-start/#keep-running-in-the-background) [Frequently asked questions](https://argustask.com/en/docs/dev/start/quick-start/#frequently-asked-questions)
