---
title: "GPUI Development · Development · Argus Docs"
description: "This page describes the code structure and platform boundaries of the native GPUI interface, and summarizes UI verification tools and vendored GPUI p…"
url: "https://argustask.com/en/docs/dev/development/gpui/"
---

[Home](https://argustask.com/argus/en/) [Download Argus v0.10.0](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# GPUI Development

This page describes the code structure and platform boundaries of the native GPUI interface, and summarizes UI verification tools and vendored GPUI patches; verification scripts, test controls, probe commands, and upgrade steps are documented in the subpages.

## [Code Structure](https://argustask.com/en/docs/dev/development/gpui/#code-structure)

`start.bat` launches the GPUI development instance via `scripts/desktop.mjs`, and `start.bat build` builds the release binary via `scripts/build.mjs`.

UI code lives in [`src-gpui/src/frontend`](https://github.com/Ray-lea/Argus/blob/8b25d72cd360efe37383d2962844a4bc42a4bc18/src-gpui/src/frontend). Application metadata, palettes, fonts, animation parameters, and shortcut tables live in [`resources`](https://github.com/Ray-lea/Argus/blob/8b25d72cd360efe37383d2962844a4bc42a4bc18/resources).

Sampling, storage, and system operations run in background Rust modules. The UI updates readings on snapshot timestamps while animation frames translate existing chart textures.

When adding a new chart, preserve sampling timestamps, missing-data breaks, and window visibility checks; see [Charts and Timelines](https://argustask.com/argus/en/docs/dev/design/charts/).

### [Icons](https://argustask.com/en/docs/dev/development/gpui/#icons)

UI icons come from the [Lucide](https://lucide.dev/) catalog bundled with the component library. The `product_icons!` table in `frontend/assets.rs` lists each UI icon name and its corresponding Lucide icon; only icons in this table are embedded in the binary.

On load, icon stroke width is adjusted to 1.25 px at 16 px; icons whose names end with `FilledIcon` also fill their outlines.

To add an icon, add an entry to the table and draw it by name with `theme::icon` or `theme::glyph`.

### [Icon Motion](https://argustask.com/en/docs/dev/development/gpui/#icon-motion)

Icons on controls are drawn with `moving_icon` alongside an `icon_probe` inside the control, which must be `relative`. On pointer hover, the icon plays a one-shot motion defined by `Motion::of` in `frontend/icon_motion.rs`; when a control switches to another icon, the new icon pops in.

Icons are single rasters, so motions apply only whole-icon rotation, translation, and scaling, returning to the untransformed rest state without looping. Disabling **Interface animations** turns off icon motion.

`btn`, `tool_button`, segmented controls, page navigation, and settings groups already use icon motion. In test instances, `icon_probe` registers an anchor by control name that can be triggered with `hoverAnchor`.

### [Process Columns](https://argustask.com/en/docs/dev/development/gpui/#process-columns)

Process columns are defined in `columns.rs` in `argus-view-logic` and referenced by the UI through `frontend/columns.rs`. The header column menu and the **Choose columns** dialog live in `frontend/columns/dialog.rs`.

`processColumns` persists column selection, order, and widths; the Name column is fixed. For table rendering, scrolling, and text layout, see [Native UI](https://argustask.com/argus/en/docs/dev/architecture/frontend/).

## [Platform Boundaries](https://argustask.com/en/docs/dev/development/gpui/#platform-boundaries)

The Windows platform layer handles HWNDs, window visibility, and system events; the host manages the system tray, global shortcuts, single-instance coordination, installation, and task launching.

The current build target is Windows (x64 and ARM64). Plans for collection and system integration on other platforms are tracked in the [Roadmap](https://argustask.com/argus/en/docs/dev/roadmap/).

### [Touch Input](https://argustask.com/en/docs/dev/development/gpui/#touch-input)

Windows touchscreen `WM_POINTER` messages are translated into GPUI `TouchEvent` s, with coordinates scaled by window DPI and UI scale, and each contact assigned a distinct ID.

GPUI handles tap, double-tap, swipe, inertia, and long-press; on Windows, long-presses not claimed by text selection or tooltips enter the context-menu path. Losing pointer capture, system cancellation, hiding the window, or losing focus cancels active contacts.

Touch text input in the foreground window requests the system touch keyboard via `InputPane`.

### [Hit Testing and Remote Pointers](https://argustask.com/en/docs/dev/development/gpui/#hit-testing-and-remote-pointers)

The window distinguishes the title bar from the client area using coordinates in `WM_NCHITTEST`, allowing touch points to operate independently of the system mouse cursor.

For remotely forwarded pointer messages, the Windows platform layer queries the device type and input source first. When both are missing, a pointer-down message carrying primary, in-contact, and left-button flags can start a gesture, and subsequent messages are tracked by the same pointer ID. The `touch_input` test exercises this path in a hidden window at 150% UI scale.

## [UI Verification](https://argustask.com/en/docs/dev/development/gpui/#ui-verification)

UI changes are verified against isolated test instances: the window probe in `tools/window-probe` launches a hidden, non-activated test instance with a separate identifier and captures only the target window. For launch flags, smoke checks, screenshots, and recordings, see [UI Verification](https://argustask.com/argus/en/docs/dev/development/gpui/verification/); for controls sent in step files, see [Test Controls](https://argustask.com/argus/en/docs/dev/development/gpui/test-controls/); for probe commands and platform-path tests, see [Probe Commands and Related Tests](https://argustask.com/argus/en/docs/dev/development/gpui/probe/).

## [Vendored GPUI Patches and Upgrades](https://argustask.com/en/docs/dev/development/gpui/#vendored-gpui-patches-and-upgrades)

`vendor/gpui`, `vendor/gpui_platform_windows`, and `vendor/gpui_renderer_d3d11` are snapshots of the crates.io packages of the same names with local patches applied. For patch script usage, setting up the upstream branch in a fresh clone, and upgrading upstream, see [Vendored GPUI Patches and Upgrades](https://argustask.com/argus/en/docs/dev/development/gpui/vendor/).

Last updated December 22, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/development/gpui.md)

### On this page

[Code Structure](https://argustask.com/en/docs/dev/development/gpui/#code-structure) [Icons](https://argustask.com/en/docs/dev/development/gpui/#icons) [Icon Motion](https://argustask.com/en/docs/dev/development/gpui/#icon-motion) [Process Columns](https://argustask.com/en/docs/dev/development/gpui/#process-columns) [Platform Boundaries](https://argustask.com/en/docs/dev/development/gpui/#platform-boundaries) [Touch Input](https://argustask.com/en/docs/dev/development/gpui/#touch-input) [Hit Testing and Remote Pointers](https://argustask.com/en/docs/dev/development/gpui/#hit-testing-and-remote-pointers) [UI Verification](https://argustask.com/en/docs/dev/development/gpui/#ui-verification) [Vendored GPUI Patches and Upgrades](https://argustask.com/en/docs/dev/development/gpui/#vendored-gpui-patches-and-upgrades)
