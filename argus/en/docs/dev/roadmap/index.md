---
title: "Roadmap · Development · Argus Docs"
description: "This page lists planned work grouped by platform and hardware, interface and interaction, and dependency maintenance."
url: "https://argustask.com/en/docs/dev/roadmap/"
---

[Home](https://argustask.com/argus/en/) [Download Argus v0.10.0](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# Roadmap

This page lists planned work grouped by platform and hardware, interface and interaction, and dependency maintenance. See the [User guide](https://argustask.com/argus/en/docs/dev/guide/) for current features and usage, and the [Changelog](https://github.com/Ray-lea/Argus/blob/8b25d72cd360efe37383d2962844a4bc42a4bc18/changelog/en-US.md) for released changes.

## [Platform and hardware](https://argustask.com/en/docs/dev/roadmap/#platform-and-hardware)

- **macOS support**: Platform decoupling for the `argus-core` domain models, `argus-view-logic`, and `argus-app` is complete and passes `aarch64-apple-darwin` compilation checks. Next steps are reusing the GPUI interface and application-layer services while adapting data collection, process control, system tray, shortcuts, permissions, and distribution for macOS.
- **More disk protocols**: Current support covers NVMe controller/device-level query fallback, ATA/SATA, USB-SAT, SCSI/SAS, and USB-to-NVMe bridge queries, mainstream SATA SSD mappings, and runtime and sector statistics for SATA/PATA HDDs. Future work extends SMART attribute interpretation for additional models and firmware, verifies unconfirmed host counter units, expands the USB bridge model table as hardware is tested, and adds support for RAID controllers and USB RAID enclosures that require vendor-specific commands.
- **Disks managed by vendor storage drivers**: Disks managed by Intel RST/VMD, vendor NVMe, or RAID drivers do not currently query temperature or NVMe health logs. Support will be enabled for specific drivers and versions once queries are verified to return reliably.
- **Older Intel integrated GPUs**: Building on existing Comet Lake S/H support, expand register layouts per model and verify sources for driver frequencies and measured reference clocks.
- **Granite Ridge and Raphael integrated GPU power**: Verify the graphics power-domain sensors and units, validate readings under workloads applied separately to the CPU and integrated GPU, and then expose wattage for PCI devices `1002:13C0` (Granite Ridge) and `1002:164E` (Raphael).
- **ARM64 kernel sensors**: Enable the kernel sensors toggle on ARM64 once officially signed modules provide temperature, frequency, or power readings. Current status:
  - PawnIO provides an ARM64 driver. The [signed modules](https://argustask.com/argus/en/docs/dev/architecture/privileged-service/sensors/#pawnio-modules) embedded in Argus load only on x64.
  - As of PawnIO.Modules 0.2.12, the only official ARM64 module, ARMMSR, only allows reading the processor identification register `MIDR_EL1` and does not provide temperature, frequency, or power readings.
- **Memory controller and temperature**: Add timing layouts for more processors beyond the [current coverage](https://argustask.com/argus/en/docs/dev/architecture/core/hardware/#memory-controller). Map temperature sensors to memory slots when motherboards provide a reliable mapping.
- **Other consumer hardware**. Extend coverage of models released since 2010 as interfaces and sensor layouts are confirmed. Check [Supported hardware](https://argustask.com/argus/en/docs/dev/guide/hardware-support/supported/) for current coverage or [submit a hardware report](https://argustask.com/argus/en/docs/dev/guide/hardware-support/).

## [Interface and interaction](https://argustask.com/en/docs/dev/roadmap/#interface-and-interaction)

- **Extended global shortcuts**: Evaluate input approaches that distinguish left and right modifier keys, support modifier-only shortcuts, and allow dual-primary-key combinations, and verify behavior when an elevated window is in the foreground as well as global input latency. See [Global shortcuts](https://argustask.com/argus/en/docs/dev/design/hotkey/) for current rules.

## [Dependency maintenance](https://argustask.com/en/docs/dev/roadmap/#dependency-maintenance)

- **Migrate unmaintained indirect dependencies**: Address `paste` and `ttf-parser` while preserving existing GPUI behavior and re-verifying fonts, icons, interaction, and performance. See [Dependencies and security maintenance](https://argustask.com/argus/en/docs/dev/development/security/#migrating-unmaintained-dependencies) for current dependency paths and candidate replacements.

Last updated December 27, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/roadmap.md)

### On this page

[Platform and hardware](https://argustask.com/en/docs/dev/roadmap/#platform-and-hardware) [Interface and interaction](https://argustask.com/en/docs/dev/roadmap/#interface-and-interaction) [Dependency maintenance](https://argustask.com/en/docs/dev/roadmap/#dependency-maintenance)
