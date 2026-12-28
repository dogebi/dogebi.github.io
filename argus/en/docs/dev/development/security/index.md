---
title: "Dependencies and Security Maintenance · Development · Argus Docs"
description: "This page describes toolchain and dependency version management and vulnerability checks, outlines the security boundaries for process operations, th…"
url: "https://argustask.com/en/docs/dev/development/security/"
---

[Home](https://argustask.com/argus/en/) [Download Argus v0.10.0](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# Dependencies and Security Maintenance

This page describes toolchain and dependency version management and vulnerability checks, outlines the security boundaries for process operations, the privileged service, update signing, and diagnostic logs, and tracks planned migrations off unmaintained dependencies.

## [Toolchains and Dependencies](https://argustask.com/en/docs/dev/development/security/#toolchains-and-dependencies)

`Cargo.toml`, `.rust-version`, `.node-version`, and `package.json` specify toolchain versions. `Cargo.lock` and `pnpm-lock.yaml` pin dependencies. Run `pnpm check:security` to check dependency vulnerabilities.

After upgrading dependencies, complete the following steps in order:

1. Run `node scripts/notices.mjs` to update third-party notices.
2. Run `start.bat check`.

## [Security Boundaries](https://argustask.com/en/docs/dev/development/security/#security-boundaries)

The following sections describe the rules for process operations, the privileged service, update signing, diagnostic logs, and verification environments.

### [Process Operations](https://argustask.com/en/docs/dev/development/security/#process-operations)

Process operations verify target identity by PID and creation time and block critical processes; see [Process Operations and Sessions](https://argustask.com/argus/en/docs/dev/architecture/core/operations/). When running a new task as another user, the password enters `argus_app::tasks` by value as a `SecretString`, `TaskOptions` debug formatting redacts the command and credentials, and both UTF-8 and UTF-16 buffers are zeroized on drop.

### [Privileged Service](https://argustask.com/en/docs/dev/development/security/#privileged-service)

The privileged service checks the caller's account, executable, and command type. It reads kernel sensors through fixed PawnIO modules. See [Privileged Service](https://argustask.com/argus/en/docs/dev/architecture/privileged-service/) for permission boundaries.

### [Update Signing](https://argustask.com/en/docs/dev/development/security/#update-signing)

The client uses the public keys in `resources/app.json` to verify Minisign (Ed25519) and ML-DSA-65 signatures on installers and release notes. Both signatures must be valid and bound to the target version. Argus blocks installation if the installer fails verification and hides release notes that fail verification. See [Update Signing Keys](https://argustask.com/argus/en/docs/dev/development/release/#update-signing-keys).

### [Language plugins](https://argustask.com/en/docs/dev/development/security/#language-plugins)

[Language plugins](https://argustask.com/argus/en/docs/dev/guide/settings/language-plugins/) are untrusted third-party data. Argus applies these safeguards.

- `crates/argus-plugin` parses bytes into validated strings without file, network, or system access. It forbids `unsafe`. The test in `scripts/tests/plugin-policy.test.mjs` limits its dependencies.
- Every load checks the file size, entry count, fields, and each translation again.
- Authorization, deletion, process termination, and trust status always use built-in strings. Unclassified keys are protected by default. See [Strings that plugins can replace](https://argustask.com/argus/en/docs/dev/development/i18n/#strings-that-plugins-can-replace).
- Plugins live in local app data under file names derived from a digest of the ID. Argus rejects linked files and directories.
- A newly enabled plugin requires confirmation within 15 seconds. An incomplete startup with a plugin makes Argus skip it on the next launch.
- The privileged service, installer, and read-only AI queries use built-in text. Plugin logs include only language tags and counts.

### [Diagnostic Logs](https://argustask.com/en/docs/dev/development/security/#diagnostic-logs)

Diagnostic logs record only the failing stage, system error code, and the path directly involved in the failure, rate-limiting repeated errors by category; for the mechanism, see [Collection Layer](https://argustask.com/argus/en/docs/dev/architecture/core/).

### [Verification Environments](https://argustask.com/en/docs/dev/development/security/#verification-environments)

Installation, uninstallation, and service changes are verified in isolated environments.

## [Migrating Unmaintained Dependencies](https://argustask.com/en/docs/dev/development/security/#migrating-unmaintained-dependencies)

A review on November 6, 2026 deferred replacing these indirect dependencies in Windows builds and kept maintenance notices visible in routine audits. Future migrations must recheck component APIs, text and icon rendering, input handling, and resource use.

| Dependency | Current path | Advisory | Planned direction |
| --- | --- | --- | --- |
| `paste 1.0.15` | `gpui-component` | [RUSTSEC-2024-0436](https://rustsec.org/advisories/RUSTSEC-2024-0436.html) | Evaluate maintained `pastey` and review macro expansion |
| `ttf-parser 0.25.1` | `gpui` | [RUSTSEC-2026-0192](https://rustsec.org/advisories/RUSTSEC-2026-0192.html) | Follow upstream direct font lookup migration, evaluate Skrifa / Fontations, keep font coverage checks |

After migrating to GPUI Kit 1.0 and the official `gpui` 0.3.0 on 2026-12-18, `instant 0.1.13` ([RUSTSEC-2024-0384](https://rustsec.org/advisories/RUSTSEC-2024-0384.html)) and `chrono 0.4.45` ([RUSTSEC-2026-0543](https://rustsec.org/advisories/RUSTSEC-2026-0543.html)) are no longer in the dependency tree. The table above lists only `paste`, brought in by GPUI Kit, and `ttf-parser`, brought in by vendored GPUI.

On December 5, 2026, GPUI Kit 0.12.0 still depended on `instant` and `paste`, and vendored GPUI on `chrono` and `ttf-parser`. The switch to HarfRust in `usvg` 0.49 removed `rustybuzz` ([RUSTSEC-2026-0206](https://rustsec.org/advisories/RUSTSEC-2026-0206.html)). Evaluate migrations alongside the local GPUI patches.

The GPUI Kit 1.1 base library uses `zbus` 6.x through `ashpd` 0.14. With the Windows host [using the component and platform layers directly](https://argustask.com/argus/en/docs/dev/development/gpui/vendor/#upgrading-upstream), the lockfile now contains only `zbus` 6.9.0, which fixes [RUSTSEC-2026-0724](https://rustsec.org/advisories/RUSTSEC-2026-0724.html). Review the full lockfile audit when restoring the cross-platform launcher or adding a platform.

For each release, verify against the latest advisory database and actual target dependency tree with the following commands, where `<package>` is the dependency to inspect:

```
pnpm check:security
cargo tree --target x86_64-pc-windows-msvc -i <package>
```

Last updated December 27, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/development/security.md)

### On this page

[Toolchains and Dependencies](https://argustask.com/en/docs/dev/development/security/#toolchains-and-dependencies) [Security Boundaries](https://argustask.com/en/docs/dev/development/security/#security-boundaries) [Process Operations](https://argustask.com/en/docs/dev/development/security/#process-operations) [Privileged Service](https://argustask.com/en/docs/dev/development/security/#privileged-service) [Update Signing](https://argustask.com/en/docs/dev/development/security/#update-signing) [Language plugins](https://argustask.com/en/docs/dev/development/security/#language-plugins) [Diagnostic Logs](https://argustask.com/en/docs/dev/development/security/#diagnostic-logs) [Verification Environments](https://argustask.com/en/docs/dev/development/security/#verification-environments) [Migrating Unmaintained Dependencies](https://argustask.com/en/docs/dev/development/security/#migrating-unmaintained-dependencies)
