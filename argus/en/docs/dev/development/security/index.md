---
title: "Dependencies and Security Maintenance · Development · Argus Docs"
description: "This page describes toolchain and dependency version management and vulnerability checks, outlines the security boundaries for process operations, th…"
url: "https://argustask.com/en/docs/dev/development/security/"
---

[Home](https://argustask.com/argus/en/) [Download Argus v0.9.2](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# Dependencies and Security Maintenance

This page describes toolchain and dependency version management and vulnerability checks, outlines the security boundaries for process operations, the privileged service, update signing, and diagnostic logs, and tracks planned migrations off unmaintained dependencies.

## [Toolchains and Dependencies](https://argustask.com/en/docs/dev/development/security/#toolchains-and-dependencies)

`Cargo.toml`, `.node-version`, and `package.json` declare toolchain versions, while `Cargo.lock` and `pnpm-lock.yaml` pin dependencies. `pnpm check:security` checks for dependency vulnerabilities.

After upgrading dependencies, complete the following steps in order:

1. Run `node scripts/notices.mjs` to update third-party notices.
2. Run `start.bat check`.

## [Security Boundaries](https://argustask.com/en/docs/dev/development/security/#security-boundaries)

The following sections describe the rules for process operations, the privileged service, update signing, diagnostic logs, and verification environments.

### [Process Operations](https://argustask.com/en/docs/dev/development/security/#process-operations)

Process operations verify target identity by PID and creation time and block critical processes; see [Process Operations and Sessions](https://argustask.com/argus/en/docs/dev/architecture/core/operations/). When running a new task as another user, the password enters `argus_app::tasks` by value as a `SecretString`, `TaskOptions` debug formatting redacts the command and credentials, and both UTF-8 and UTF-16 buffers are zeroized on drop.

### [Privileged Service](https://argustask.com/en/docs/dev/development/security/#privileged-service)

The privileged service authorizes requests by calling account and command type, and reads kernel sensors through fixed PawnIO modules. For permission boundaries, see [Privileged Service](https://argustask.com/argus/en/docs/dev/architecture/privileged-service/).

### [Update Signing](https://argustask.com/en/docs/dev/development/security/#update-signing)

Clients use the public key (and optional post-quantum public keys) in `resources/app.json` to verify the signatures and version numbers of update installers and release notes; for key management and the signing pipeline, see [Update Signing Keys](https://argustask.com/argus/en/docs/dev/development/release/#update-signing-keys).

### [Diagnostic Logs](https://argustask.com/en/docs/dev/development/security/#diagnostic-logs)

Diagnostic logs record only the failing stage, system error code, and the path directly involved in the failure, rate-limiting repeated errors by category; for the mechanism, see [Collection Layer](https://argustask.com/argus/en/docs/dev/architecture/core/).

### [Verification Environments](https://argustask.com/en/docs/dev/development/security/#verification-environments)

Installation, uninstallation, and service changes are verified in isolated environments.

## [Migrating Unmaintained Dependencies](https://argustask.com/en/docs/dev/development/security/#migrating-unmaintained-dependencies)

The following indirect dependencies in Windows builds were reviewed on 2026-11-06. Replacements were deferred for v0.4.0 while keeping maintenance advisories visible in regular audits; future migrations must re-verify component interfaces, text and icon rendering, input interaction, and resource overhead.

| Dependency | Current path | Advisory | Planned direction |
| --- | --- | --- | --- |
| `paste 1.0.15` | `gpui-component` | [RUSTSEC-2024-0436](https://rustsec.org/advisories/RUSTSEC-2024-0436.html) | Evaluate maintained `pastey` and review macro expansion |
| `ttf-parser 0.25.1` | `gpui` | [RUSTSEC-2026-0192](https://rustsec.org/advisories/RUSTSEC-2026-0192.html) | Follow upstream direct font lookup migration, evaluate Skrifa / Fontations, keep font coverage checks |

After migrating to GPUI Kit 1.0 and the official `gpui` 0.3.0 on 2026-12-18, `instant 0.1.13` ([RUSTSEC-2024-0384](https://rustsec.org/advisories/RUSTSEC-2024-0384.html)) and `chrono 0.4.45` ([RUSTSEC-2026-0543](https://rustsec.org/advisories/RUSTSEC-2026-0543.html)) are no longer in the dependency tree. The table above lists only `paste`, brought in by GPUI Kit, and `ttf-parser`, brought in by vendored GPUI.

After upgrading to GPUI Kit 0.12.0 on 2026-12-05, GPUI Kit still brings in `instant` and `paste`, and vendored GPUI brings in `chrono` and `ttf-parser`. The SVG dependency `usvg` 0.49 switched to HarfRust, removing `rustybuzz` ([RUSTSEC-2026-0206](https://rustsec.org/advisories/RUSTSEC-2026-0206.html)) from the dependency tree. Migrations must be evaluated alongside existing local GPUI patches.

The lockfile also triggers unmaintained advisories for `rustls-pemfile`, `zbus_names`, `zvariant`, and `zvariant_derive`, none of which are used in the current Windows target dependency tree. Re-check them when adding new platforms.

For each release, verify against the latest advisory database and actual target dependency tree with the following commands, where `<package>` is the dependency to inspect:

```
pnpm check:security
cargo tree --target x86_64-pc-windows-msvc -i <package>
```

Last updated December 22, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/development/security.md)

### On this page

[Toolchains and Dependencies](https://argustask.com/en/docs/dev/development/security/#toolchains-and-dependencies) [Security Boundaries](https://argustask.com/en/docs/dev/development/security/#security-boundaries) [Process Operations](https://argustask.com/en/docs/dev/development/security/#process-operations) [Privileged Service](https://argustask.com/en/docs/dev/development/security/#privileged-service) [Update Signing](https://argustask.com/en/docs/dev/development/security/#update-signing) [Diagnostic Logs](https://argustask.com/en/docs/dev/development/security/#diagnostic-logs) [Verification Environments](https://argustask.com/en/docs/dev/development/security/#verification-environments) [Migrating Unmaintained Dependencies](https://argustask.com/en/docs/dev/development/security/#migrating-unmaintained-dependencies)
