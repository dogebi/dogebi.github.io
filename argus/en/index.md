---
title: "Argus · A fast, modern, information-rich Windows task manager"
description: "Argus is an open-source task manager for Windows: a native GPU-drawn interface, curves at the display's refresh rate, ports, file locks, per-process disk I/O, disk health and 30 days of history."
url: "https://argustask.com/en/"
---

# A fast, modern, information-rich Windows task manager

Replaces Task Manager `Ctrl` `Shift` `Esc` opens Argus

Argus reads Windows directly in Rust and draws its window on the GPU. Processes, performance, services, startup apps, network connections and file locks share one fluid window.

[Download for Windows](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Portable and checksums](https://argustask.com/argus/en/download/)

[**v0.9.2** Released Dec 21, 2026 · What's new](https://argustask.com/en/changelog/#v0.9.2)

Windows 10 / 11 · x64 · ARM64 · installer 15.3 MiB · Open source · AGPL-3.0

Sponsors [Become a sponsor →](mailto:contact@argustask.com)

[Real official LLM APIs, clear pricing.](https://zhenapi.ai/p/argus)

## Interface demo

- ![The Processes page switches from the apps view to the process tree; a search for code then leaves Visual Studio Code and its child processes](https://argustask.com/assets/feature-stills/processes-en-light.svg)![The Processes page switches from the apps view to the process tree; a search for code then leaves Visual Studio Code and its child processes](https://argustask.com/assets/feature-stills/processes-en-dark.svg)
  **Processes**: browse by app, process tree, list, or distribution; search, sort, and end a whole tree. Select multiple processes to end them or change priority together, choose CPU cores, and inspect handles, modules, and threads. Badges next to names mark 32-bit, unsigned, and unresponsive programs and suspected resource leaks.
- ![The Performance page shows CPU utilization, speed, temperature, and power, with a chart for each P-core and E-core](https://argustask.com/assets/feature-stills/performance-en-light.svg)![The Performance page shows CPU utilization, speed, temperature, and power, with a chart for each P-core and E-core](https://argustask.com/assets/feature-stills/performance-en-dark.svg)
  **Performance**: per-core CPU load, speed, temperature, and power, network throughput, plus memory, disk (SMART), and GPU details
- ![On the History page, 3 days is chosen from the time range list, then two periods on the chart are clicked in turn, and the busiest processes in each are listed below](https://argustask.com/assets/feature-stills/history-en-light.svg)![On the History page, 3 days is chosen from the time range list, then two periods on the chart are clicked in turn, and the busiest processes in each are listed below](https://argustask.com/assets/feature-stills/history-en-dark.svg)
  **History**: choose a time range and click any moment on the chart to see the busiest processes at that time
- ![A spreadsheet is dropped onto the window; a dialog lists Excel and Windows Explorer as using it, and one of them is ended](https://argustask.com/assets/feature-stills/files-en-light.svg)![A spreadsheet is dropped onto the window; a dialog lists Excel and Windows Explorer as using it, and one of them is ended](https://argustask.com/assets/feature-stills/files-en-dark.svg)
  **File locks**: drop a file or folder onto the window to list the processes using it
- ![HandBrake is right-clicked, its priority is set to Low, and then Efficiency mode is turned on](https://argustask.com/assets/feature-stills/rules-en-light.svg)![HandBrake is right-clicked, its priority is set to Low, and then Efficiency mode is turned on](https://argustask.com/assets/feature-stills/rules-en-dark.svg)
  **Context menu**: set priority, turn on Efficiency mode, or add a rule that applies at every start
- ![A search for 8080 on the Connections page finds the process listening on the port and the one connected to it, and the connection is closed](https://argustask.com/assets/feature-stills/ports-en-light.svg)![A search for 8080 on the Connections page finds the process listening on the port and the one connected to it, and the connection is closed](https://argustask.com/assets/feature-stills/ports-en-dark.svg)
  **Connections and ports**: find connections and their processes by port, and close them

Turn your phone sideways to see the full desktop

- GitHub stars **35k** As of Dec 24
- Downloads **445,247** From GitHub Releases
- Releases **14** Since Oct 16
- Commits **20** Since Dec 22

Made for finding what is wrong. Pages appear within tens of milliseconds and curves move with the display; ports, file locks, per-process disk I/O, disk health and 30 days of history are available in one place.

## Fast

From a click to the page on screen, Argus needs a fraction of Task Manager's time. Sort by PID: 52 ms against 871 ms.

AMD Ryzen 9 9950X, about 12% CPU in use during the runs

Median time from the mouse click (for a cold start, from launching the program) until the window shows the complete target content. [Raw data](https://argustask.com/benchmarks/windows-interaction.json)

## Modern

A native window drawn by the GPU, in step with every frame of the display. Look, accent and theme follow Windows.

### Curves that flow

The same recorded load drawn two ways: Argus moves the curve at the display's refresh rate, Task Manager jumps once per update.

### Follow the system accent

Mica on Windows 11. Choose an accent to change the window above.

### Show or hide it any time

The global shortcut can be changed or turned off. Hidden in the tray, the window stops drawing while sampling, history and rules continue.

### Native from end to end

Rust and GPUI Kit power the interface. Process and hardware data come from NT and Win32 interfaces; Direct3D 11 draws the window and DirectComposition composes it.

## Information-rich

What Task Manager leaves to other tools, or does not show. Only the rows where the two differ.

| When you need | Argus | Task Manager |
| --- | --- | --- |
| Which process holds a port | The Connections page lists TCP and UDP endpoints; search for an exact port and close a connection | Not available; use Resource Monitor or the command line |
| Which process locks a file | Drop the file or folder on the window, then end the holder | Not available; use Resource Monitor |
| Parent and child processes | A process tree view | Grouped by app only |
| Disk reads and writes | Separate read, write and I/O rates per process | One combined Disk column |
| Disk health and wear | The disk's details page shows health, remaining life, temperature and SMART attributes | Model, capacity and transfer rates only |
| A busy moment yesterday | Curves kept for 30 days by default, with the busiest processes at any moment or period | App history shows cumulative totals |
| Priority and efficiency mode | Save as a rule that applies whenever the program starts | Applies to the running process only |
| Change a service's startup type | Set it to automatic, manual or disabled on the Services page | Not available; use the Services console |
| CPU temperature and power | Package temperature, power and per-core readings with optional kernel sensors | Not shown |
| Performance and efficiency cores | Filter the per-core view by P and E cores with separate clocks | Logical processors without core types |
| GPU power and clocks | The Performance page shows GPU power draw, core and memory clocks and each engine's load | Utilization, memory and temperature only |
| Battery health | The Performance page shows health, cycle count, design capacity and charge or discharge power | Not shown |

## AI access

AI clients on this computer can read processes, performance, history, services and startup items through MCP. Off by default and without a network port; clients cannot end processes or change settings.

### Read-only, on this computer only

- **Read-only**
  Processes, performance, history, services and startup items can be read; clients cannot end processes or change services, startup items or settings.
- **This computer only**
  Clients reach Argus through a named pipe that answers only unsandboxed programs of the same Windows user; no network port is opened.
- **Off by default**
  Turn it on in Settings → AI access; the status card shows the client and time of the latest query.
- **Left out**
  Command lines, account names, network connections and addresses, serial numbers, disk details and SMART data. User folders in paths appear as environment variables.

An AI client may send query results to the model service it uses; check its privacy terms before turning this on. [Guide](https://argustask.com/argus/en/docs/guide/settings/ai-access/)

### Add Argus to an AI client

Turn on AI access in Settings, then send the instruction to an AI client that can run commands or edit files, or add the configuration by hand.

Add Argus as a local MCP server (name argus, transport stdio, command \`C:\\Program Files\\Argus\\argus.exe\`, arguments \`--mcp\`) to this AI client's MCP configuration, and explain how to reload it so the change takes effect.

The program path is the one shown on the settings card; for the portable version it is where the program is.

## Always improving

14 releases since the first on Oct 16, 2026. Every change is recorded in the changelog.

1. [v0.9.2](https://argustask.com/argus/en/changelog/#v0.9.2) Dec 21, 2026
   Latest
   v0.9.2 adds marks beside process names, digital signature verification, the “Distribution” view on Processes and the “Two-row curves” style for the taskbar monitor, and makes mouse wheel and touchpad scrolling feel better. This release also lowers the risk of a full system freeze after turning on kernel sensors on some motherboards, and fixes the taskbar monitor's position on several taskbar layouts. If you use the privileged service or AI access, read “Upgrading” first.
   - Marks beside process names
   - Marks in History and process observation
   - Digital signature verification
   - Distribution view
   - Scrolling and touchpad gestures
   - Keyboard use on History
   Features 16 · Fixes 19
2. [v0.9.1](https://argustask.com/argus/en/changelog/#v0.9.1) Dec 17, 2026
   Taskbar monitor on the newer taskbar: Newer Windows 11 builds place the notification icons and the clock in the same area as the taskbar buttons.
   - Taskbar monitor on the newer taskbar
   - Taskbar monitor appearing and disappearing
   - Run as administrator and the portable version
   - Saving interface preferences
   Fixes 4
3. [v0.9.0](https://argustask.com/argus/en/changelog/#v0.9.0) Dec 17, 2026
   v0.9.0 adds memory and GPU details on Performance to compare memory specifications by slot and view live memory timings and temperatures, alongside GPU sensors, power curves, clock slowdown time and PCIe link status. Disk details now report USB connection modes and NVMe drive health inside supported USB enclosures. Processes adds a process inspector window, CPU core (CPU Set) assignment on hybrid processors, featured processes and task descriptions for browser subprocesses, and lists taskbar windows in the Apps view. This release also adds search on Settings and Components, settings import and export, an option to hide the tray icon, taskbar monitor offsets with drag positioning, font weight and custom colors for monitors, additional monitor readings and thresholds, and Turkish, Brazilian Portuguese, Hebrew, Ukrainian and Arabic interfaces (with right-to-left mirrored layouts for Hebrew and Arabic). History and process observation now use a columnar compressed format that greatly reduces disk and memory usage and speeds up queries. Read “Upgrading” first if using the privileged service or sharing a history folder with an older version. Visit the documentation site for detailed usage of each feature.
   - Memory details
   - GPU details
   - USB and external disk details
   - Intel and motherboard sensors
   - Device names on Performance
   - Process inspector
   Features 23 · Performance 6 · Fixes 22

[Full changelog](https://argustask.com/argus/en/changelog/) [GitHub Releases](https://github.com/Ray-lea/Argus/releases)

## Open source

Argus is developed in the open on GitHub under AGPL-3.0. Code, issues and releases are public; feedback and contributions are welcome.

[Ray-lea / Argus](https://github.com/Ray-lea/Argus) A fast, modern, information-rich Windows task manager

- 34,831 stars
- 1,136 forks
- AGPL-3.0

- Rust
- GPUI
- Direct3D 11
- NT API
- Windows 11

[Star on GitHub](https://github.com/Ray-lea/Argus) [Fork](https://github.com/Ray-lea/Argus/fork)

### Built in the open

20 commits since development began on Dec 22.

Dec 22 Dec 23

### Build from source

Needs the Visual Studio C++ Build Tools, stable MSVC Rust, Node.js and pnpm.

```
git clone https://github.com/Ray-lea/Argus.git
cd Argus
rustup override set stable-x86_64-pc-windows-msvc
pnpm install
start.bat build
# Writes target\release\argus.exe
```

[Development guide](https://argustask.com/argus/en/docs/development/)

### Feedback and support

- [**Official Discord server** Ask questions, share feedback and chat with users](https://discord.gg/DUJzvrTNDq)
- [**Telegram channel** Get release updates and project news](https://t.me/argustask)
- [**GitHub Issues** Report a bug or suggest a feature](https://github.com/Ray-lea/Argus/issues/new/choose)
- [**Security reports** Report a vulnerability privately](https://argustask.com/argus/en/security/)

**Argus** Project support & special thanks [bronyaicu](https://github.com/bronyaicu)

Argus keeps moving forward thanks to this support.

## Questions

**Can Argus replace the Windows Task Manager?**

Yes. Turn on the replacement in Settings → Permissions and Ctrl+Shift+Esc, the taskbar menu and taskmgr open Argus. It needs the optional privileged service and one administrator approval; turning it off restores Task Manager.

[Read more](https://argustask.com/argus/en/docs/architecture/task-manager/)

**Why does security software flag the Task Manager replacement?**

The replacement hands taskmgr.exe launches to Argus through the IFEO Debugger value, a mechanism some malware also uses, so Kaspersky, Malwarebytes and others may report that registry value. Exclusions for files or folders do not cover this detection. Report a false positive to the vendor, or restore Task Manager in Settings → Permissions and open Argus with its global shortcut, Ctrl+Alt+Esc by default.

[Read more](https://argustask.com/argus/en/docs/guide/settings/task-manager/#antivirus-interference)

**Does it need to run as administrator?**

Standard rights are enough to view processes and resource use. The optional privileged service handles operations and collection that require additional permissions, including controlling services and collecting per-process network traffic. Installing it requires administrator approval; the interface can keep standard rights.

[Read more](https://argustask.com/argus/en/docs/guide/settings/permissions/)

**Which versions of Windows are supported?**

Windows 10 22H2 (build 19045) and later, including Windows 11, on x64 and ARM64, with a DirectX 11 capable graphics device and driver.

[Read more](https://argustask.com/argus/en/docs/guide/hardware-data/#system-compatibility)

**How much does it cost to keep running?**

The tray and minimized states default to a 5-second sampling interval and free UI caches automatically while hidden, keeping idle resource usage minimal. When the desktop or taskbar monitor is active, sampling follows the foreground refresh rate.

[Read more](https://argustask.com/argus/en/docs/guide/resident-mode/)

**Why is the CPU temperature missing?**

Windows does not report processor temperature directly. With kernel sensors turned on in Settings → Permissions, Argus reads temperatures, power and per-core values through the privileged service and the signed PawnIO driver.

[Read more](https://argustask.com/argus/en/docs/guide/hardware-data/)

**What can AI clients read?**

Only read-only data for processes, performance, history, services and startup items when Settings → AI access is turned on. Sensitive fields such as command lines, account names, network connections and SMART data are omitted; see the guide for the full list.

[Read more](https://argustask.com/argus/en/docs/guide/settings/ai-access/)

**Does Argus upload anything?**

Process lists, history and settings stay on the computer. Argus has no usage telemetry, ad tracking or automatic crash reporting. Network access covers update checks and downloads, optional PawnIO downloads, and external links opened on request. Update checks can be switched to manual in Settings. With AI access turned on, whether the data an AI client reads is uploaded depends on that client.

[Read more](https://argustask.com/argus/en/privacy/)

**Installer or portable?**

Choose the installer for in-app updates, Start menu shortcuts and system-wide installation; choose the portable edition for a single executable that updates manually. Both share settings and history.

[Read more](https://argustask.com/argus/en/download/)

**Why are there Argus folders in Program Files when it is installed elsewhere?**

The privileged service, “Run as administrator” and kernel sensors run as SYSTEM or administrator without asking each time, so wherever Argus is installed, their files are kept in Program Files, which only administrators can change. They are created only when these features are turned on.

[Read more](https://argustask.com/argus/en/docs/guide/settings/permissions/)

## Get Argus

Free and open source. The installer downloads updates in the background and verifies each signature before installing.

[Download installer](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Portable and checksums](https://argustask.com/argus/en/download/)

v0.9.2 · Windows 10 version 22H2 (build 19045) or later, including Windows 11 (x64 and ARM64) · [Documentation](https://argustask.com/argus/en/docs/)
