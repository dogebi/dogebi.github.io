---
title: "Supported hardware · Development · Argus Docs"
description: "This page lists supported consumer hardware, available readings, and exceptions."
url: "https://argustask.com/en/docs/dev/guide/hardware-support/supported/"
---

/

[Home](https://argustask.com/argus/en/) [Download Argus v0.10.0](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# Supported hardware

This page lists supported consumer hardware, available readings, and exceptions. For unlisted hardware, Argus still shows data from Windows and drivers. To request additional readings, [submit hardware data](https://argustask.com/argus/en/docs/dev/guide/hardware-support/#submit-hardware-data).

## [Requirements](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#requirements)

Argus targets consumer products released since 2010. Detection and available readings depend on the device.

| Device | Requirement | For unlisted models |
| --- | --- | --- |
| Processor | [Kernel sensors](https://argustask.com/argus/en/docs/dev/guide/settings/kernel-sensors/) | Windows usage and frequency, without temperature or voltage |
| Motherboard sensor chip | Kernel sensors | No motherboard fan speeds |
| Memory controller | Kernel sensors | Firmware module specifications without live timings |
| SATA drive | Privileged service | For SSDs, raw SMART attributes without remaining life or total reads and writes |
| USB enclosure | Privileged service | Standard commands, which some enclosures cannot use for health data |
| NVMe drive | Windows inbox NVMe driver | Standard interface across models |
| GPU | Graphics driver | Fields exposed by the driver |

Kernel sensors require a single-socket x64 PC. ARM64 and multi-socket systems are unsupported. For sources and calculations, see [Hardware data sources and limits](https://argustask.com/argus/en/docs/dev/guide/hardware-data/).

## [Processors](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#processors)

Argus selects a method by processor generation. Unsupported readings show “—”.

### [Intel processors](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#intel-processors)

Support covers Family 6 Core, Pentium, Celeron, Atom, and Xeon processors with the same architecture.

| Reading | Coverage |
| --- | --- |
| Core and package temperatures, thermal status, power | All, subject to available hardware meters |
| Requested voltage (VID) | Verified models from 2nd-generation Core through Core Ultra 200, excluding Atom |
| Ring frequency and multiplier | Verified models from 4th-generation Core onward |
| Performance limit reasons | 6th- through 14th-generation Core |

Argus uses DTS and package temperatures and reads power from RAPL MSRs. It checks temperature validity bits and temperature targets. Some Atom generations use different energy units.

For 6th- through 14th-generation Core, Argus reads core performance limit register `0x64F`. It uses the Intel SDM bit definitions for PL1, PL2, turbo ratio limits, turbo transition attenuation, VR thermal alerts, current (VR TDC), running average thermal limits, residency state regulation, and other limits. PL1 and PL2 replace the generic package thermal power-limit flag. Models with unverified bit definitions show thermal status only.

Argus does not estimate ring or graphics domain limit reasons, hardware core or package C-state counters, laptop EC fan speeds, or voltage regulator telemetry.

### [Early AMD processors](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#early-amd-processors)

Family 10h–16h includes Phenom II, Athlon, FX, A-series, and early APUs. These processors use the corresponding module's PCI/SMU temperature interface and COFVID. Legacy Tctl appears as “Control temperature (Tctl)” to reflect its purpose.

### [AMD Ryzen and Threadripper](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#amd-ryzen-and-threadripper)

Family 17h–1Ah provides SMN temperatures, per-core and package energy, and APERF/MPERF. Extended readings such as power limits, supply rails, and memory clocks use SMU tables for these families.

| Family | Code names |
| --- | --- |
| Ryzen 2000G and 3000G APUs and mobile counterparts | Raven Ridge, Picasso, Dali |
| Ryzen 3000 desktop, Threadripper 3000 | Matisse, Castle Peak |
| Ryzen 4000 APUs and some 5000 mobile processors | Renoir, Lucienne |
| Ryzen 5000 desktop, Threadripper PRO 5000 | Vermeer, Chagall |
| Ryzen 5000 APUs | Cezanne |
| Ryzen 6000 and 7035 mobile | Rembrandt |
| Ryzen 7000 desktop | Raphael, selected table versions |
| Ryzen 8000G | Phoenix desktop |
| Ryzen 9000 desktop, including Ryzen 9 9950X | Granite Ridge |
| Ryzen AI 300 | Strix Point |
| Threadripper 7000 and 9000 | Storm Peak, Shimada Peak |

A BIOS update may change the SMU table version on the same processor. Argus requires an exact match. Unknown versions retain basic MSR/SMN readings and skip extended fields.

Extended readings are unavailable for the following families.

- Ryzen 1000 and 2000 desktop and Threadripper 1000 and 2000.
- Common table versions on Ryzen 7040 and 8040 mobile processors.
- Ryzen AI Max and the Krackan Point models in Ryzen AI 300.
- Van Gogh handheld processors.

Zen 4 and Zen 5 supply voltages come from SVI3 telemetry. On models with disabled cores, such as some 6-core and 12-core configurations, Argus skips disabled slots to avoid false per-core readings. For exact versions and the bitmap, see [SMU and motherboard sensors](https://argustask.com/argus/en/docs/dev/architecture/privileged-service/sensors/#smu-and-motherboard-sensors).

Hygon temperatures and voltages are unavailable due to a PawnIO module limitation. See [Unsupported hardware notices](https://argustask.com/argus/en/docs/dev/guide/hardware-support/#unsupported-hardware-notices).

## [Motherboard sensor chips](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#motherboard-sensor-chips)

Argus displays fan speeds by hardware channel number on these chips.

| Vendor | Fan channels | Chips |
| --- | --- | --- |
| Nuvoton | 5 | NCT6779D |
| Nuvoton | 6 | NCT6791D, NCT6792D, NCT6792DA, NCT6793D, NCT6795D, NCT6796D |
| Nuvoton | 7 | NCT6796DR, NCT6797D, NCT6798D, NCT6799D |
| ITE | 5 | IT8728F |

Motherboard voltages and temperatures require model-specific support. Only the ASUS ROG STRIX X670E-A GAMING WIFI is currently supported. Intel platforms also show chipset temperature. See [Motherboard sensors](https://argustask.com/argus/en/docs/dev/guide/hardware-data/#motherboard-sensors).

Laptop fans controlled by an embedded controller are outside the scope of this feature.

## [Memory controllers](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#memory-controllers)

Live timings come from the memory controller for the following processor and memory combinations.

| Processor | Memory |
| --- | --- |
| Intel 2nd- through 5th-generation Core | DDR3 |
| Intel 6th- through 9th-generation Core and 10th-generation Core (Comet Lake) | DDR3, DDR4 |
| Intel 11th-generation Core | DDR4, plus LPDDR4 on Tiger Lake |
| Intel 12th- through 14th-generation Core | DDR4, DDR5, LPDDR4, LPDDR5 |
| Intel Core Ultra 100 and 200 | DDR5, LPDDR5 |
| AMD Ryzen 1000 through 5000 | DDR4 |
| AMD Ryzen 6000 through 9000 and Ryzen AI 300 | DDR5 |

Exceptions include 10th-generation Ice Lake, Intel HEDT and server platforms, Threadripper 3000 and later, and LPDDR on AMD platforms. For register layouts and sources, see [Memory controller](https://argustask.com/argus/en/docs/dev/architecture/core/hardware/#memory-controller).

Temperature readings require DDR4 or DDR5 modules with sensors and exclude soldered memory. These readings are unavailable on Intel server and HEDT platforms. See [Memory module parameters](https://argustask.com/argus/en/docs/dev/guide/hardware-data/#memory-module-parameters).

## [Drives](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#drives)

NVMe drives use a standard interface. SATA drives and USB enclosures use model-specific detection.

### [SATA SSDs](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#sata-ssds)

These families support decoding of remaining life, cumulative reads and writes, and power-on statistics, subject to the exceptions below.

| Brand | Supported families |
| --- | --- |
| Samsung | 750, 830 through 870, 883 DCT, PM863, PM883, PM893, SM863, SM883, selected OEM models |
| Crucial | MX100, MX200, MX300, MX500, BX100, BX200, BX300, BX500, M500, M550 |
| Micron | 1100, 1300, M600, 5100, 5200, 5210, 5300, 5400 |
| Intel / Solidigm | X25-M, 320, 330, 335, 510, 520, 525, 530, 535, 545s, 730, DC S3500 through S4620 |
| Kingston | A400, KC310, KC400, KC600, UV400, UV500, DC500, HyperX Savage |
| Western Digital / SanDisk | WD Blue, Green, and Red SATA models, SanDisk Ultra II and Ultra 3D |
| Seagate | BarraCuda SSD, IronWolf 110, IronWolf 125, IronWolf Pro 125 |
| Toshiba / Kioxia | TR150, TR200, TL100, EXCERIA SATA, THNSNC, THNSNJ, THNSNK, KSG60 |
| SK hynix | Gold S31, SC311, SC313, SC401 |
| Plextor | M3, M5, M6, M7V, M8V, S2G |
| ADATA | SP550, SU630, SU635, SU650, SU655, SU800, SU900 |
| ZHITAI | SC001 Active, SC001 XT |
| Lexar | NS100, NQ100 |
| PNY | CS900, CS1311, CS2211, Elite portable SSD |
| Patriot | Blast, Blaze, Burst, Burst Elite, Flare, Ignite |
| Goodram | CX400, Iridium Pro, IRDM |
| HP | S600, S700 |
| Other brands | Fanxiang S101, Hikvision E100, Acer SA100, MSI S270, Verbatim Vi550 and Vi560, Corsair Force LE, and others |

The same model can ship with different controllers. ADATA, HP, ZHITAI, Lexar, PNY, Patriot, Goodram, the other brands listed above, and Crucial BX100 and BX200 require a matching SMART attribute set or firmware version. A mismatch leaves that model unsupported.

Some drives lack individual readings.

- SK hynix models omit total reads and writes.
- Lexar NS100 omits remaining life.
- Phison-based models with firmware starting with `S9` omit total reads and writes.

For controllers, units, and sources, see [ATA health data](https://argustask.com/argus/en/docs/dev/architecture/core/disk-details/#ata-health-data).

### [Mechanical drives](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#mechanical-drives)

These families show power-on statistics, start/stop cycles, head load counts, sector errors, and interface CRC counts.

| Brand | Supported families |
| --- | --- |
| Seagate | ST-prefixed BarraCuda, IronWolf, Exos, and others, including total reads and writes |
| Western Digital / HGST | WD-prefixed models, Ultrastar, Hitachi Deskstar and Travelstar |
| Toshiba | DT, HDW, MD, MG, MK, MQ, and others |
| Older brands | Selected Samsung SpinPoint, Maxtor, and Fujitsu models |

### [USB enclosures](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#usb-enclosures)

Argus reads health data from NVMe enclosures and portable SSDs through commands specific to these USB bridge chips.

| Bridge | Supported products |
| --- | --- |
| Realtek RTL9210, RTL9211, RTL9220 | Lexar E300, Transcend TS-CM10G, selected Netac and Sabrent enclosures |
| JMicron JMS581, JMS583 | Kioxia EXCERIA PLUS and selected Lexar portable SSDs |
| ASMedia ASM2362, ASM2364, ASM2464PD | Samsung T7, T7 Shield, T9, Crucial X9 Pro, X10, selected SanDisk portable SSDs |

ASMedia products also include Western Digital Elements SE, Seagate FireCuda Gaming SSD, ASUS ROG Strix Arion, OWC Express 1M2, StarTech enclosures, and Buffalo SSD-PSTA/N.

Some JMS583 revisions are shared with USB-to-SATA adapters. Only confirmed NVMe revisions receive special commands. SATA enclosures use standard SAT commands and rarely need model-specific support. See [USB bridges](https://argustask.com/argus/en/docs/dev/architecture/core/disk-details/#usb-bridges) for models and matching rules.

## [Graphics cards](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#graphics-cards)

GPU drivers supply telemetry. Argus accepts any model and shows “—” for fields the driver omits.

### [NVIDIA GPUs](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#nvidia-gpus)

Argus uses the driver's NVML for temperature, clocks, board power, power limits, and clock policies. NVML does not expose voltage.

### [AMD GPUs](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#amd-gpus)

AMD cards use ADL2 PMLog. Discrete cards can use Overdrive 6 for chip power. Integrated GPUs use the PMLog graphics-core readings. Overdrive 5 supplements temperature, clocks, and voltage. Older drivers or models without these APIs retain D3DKMT readings.

### [Intel GPUs](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#intel-gpus)

Intel HD, UHD, Iris, and Arc use D3DKMT. On supported devices, IGCL supplements temperature, clocks, voltage, and power according to field availability. IGCL excludes 10th-generation Core.

IGCL telemetry such as temperature works without a power domain. Argus keeps multiple unlabeled power domains separate. Missing integrated GPU fields stay unavailable even when CPU temperature or package power is available.

On an integrated GPU, IGCL chip energy covers the entire processor package including CPU cores. On 13th-generation Core it matches RAPL package energy, and power domain labels omit the scope. Argus therefore skips IGCL power for integrated GPUs. Single-socket Intel systems use RAPL PP1, read directly when kernel sensors are enabled or via Windows Energy Meter otherwise. If neither source is available, the reading stays blank.

### [Comet Lake integrated graphics](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#comet-lake-integrated-graphics)

On single-socket 10th-generation Core (Comet Lake S/H, such as UHD 630), enabling kernel sensors allows IntelMCHBAR to read GT temperature, frequency, requested voltage (VID), GT and media activity, and performance limit status. Integrated GPU power uses RAPL PP1 with a fallback to Windows counters.

In RC6 sleep or with slices powered down, the current clock can be a valid 0 MHz. Minimum and maximum clocks reflect hardware limits. The DDR transfer rate is about twice the shared memory clock. For register definitions and conversions, see [Comet Lake integrated GPU registers](https://argustask.com/argus/en/docs/dev/architecture/privileged-service/sensors/#comet-lake-integrated-gpu-registers).

Last updated December 27, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/guide/hardware-support/supported.md)

### On this page

[Requirements](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#requirements) [Processors](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#processors) [Intel processors](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#intel-processors) [Early AMD processors](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#early-amd-processors) [AMD Ryzen and Threadripper](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#amd-ryzen-and-threadripper) [Motherboard sensor chips](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#motherboard-sensor-chips) [Memory controllers](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#memory-controllers) [Drives](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#drives) [SATA SSDs](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#sata-ssds) [Mechanical drives](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#mechanical-drives) [USB enclosures](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#usb-enclosures) [Graphics cards](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#graphics-cards) [NVIDIA GPUs](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#nvidia-gpus) [AMD GPUs](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#amd-gpus) [Intel GPUs](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#intel-gpus) [Comet Lake integrated graphics](https://argustask.com/en/docs/dev/guide/hardware-support/supported/#comet-lake-integrated-graphics)
