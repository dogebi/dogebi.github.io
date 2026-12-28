---
title: "Build and Cache · Development · Argus Docs"
description: "This page covers Windows toolchains and release settings, build scripts, resources and icons, development settings and compile times, linkers, build …"
url: "https://argustask.com/en/docs/dev/development/build/"
---

[Home](https://argustask.com/argus/en/) [Download Argus v0.10.0](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# Build and Cache

This page covers Windows toolchains and release settings, build scripts, resources and icons, development settings and compile times, linkers, build caches, quick builds, and isolated worktrees.

## [Toolchain and Release Profile](https://argustask.com/en/docs/dev/development/build/#toolchain-and-release-profile)

Windows builds use `stable-x86_64-pc-windows-msvc` or `stable-aarch64-pc-windows-msvc`. On x64 development machines, the former is selected via the repository directory's rustup override.

GitHub Actions pins Rust to the version in [`.rust-version`](https://github.com/Ray-lea/Argus/blob/8b25d72cd360efe37383d2962844a4bc42a4bc18/.rust-version). See [Upgrading Rust](https://argustask.com/argus/en/docs/dev/development/release/#upgrading-rust).

The release profile enables LTO, statically links the VC runtime, and uses the system Universal CRT. `build-support/windows-runtime.rs` configures the runtime by target architecture (x64 or ARM64) for the application, service, and tests.

`argus-plugin`, `argus-core`, `argus-view-logic`, and `argus-app` separate cross-platform data models and interfaces from `#[cfg(windows)]` implementations. Run Clippy on these four crates targeting macOS to check platform boundaries.

```
rustup target add aarch64-apple-darwin   # Only needed once
pnpm check:portable
```

CI runs the same check in `check.yml`. `pnpm verify` runs it whenever any of these four crates changes.

## [Build Scripts](https://argustask.com/en/docs/dev/development/build/#build-scripts)

`scripts/build.mjs` builds the Task Manager launcher and recovery helpers first, then embeds them into `argus.exe`. `scripts/bundle.mjs` invokes NSIS to produce the installer and verifies the main binary's PE architecture and that all functions imported from `comctl32.dll` exist in the system's built-in version 5.82 (see [Application Resources and Icons](https://argustask.com/en/docs/dev/development/build/#application-resources-and-icons)).

At the end of each build, `bundle.mjs` lists the sizes of the app, the installer, and each executable section. It compares them with the architecture's budget in `packaging/size-budget.json`. Exceeding a budget by more than 5% produces a warning and lets the build continue. GitHub Actions includes the results in the job summary. For intentional increases, update the budget in the same commit.

Arguments for both scripts:

| Argument | Applicable scripts | Purpose |
| --- | --- | --- |
| `--arch x64`, `--arch arm64` | `build.mjs`, `bundle.mjs` | Specify the target architecture; defaults to the current Windows architecture |
| `--skip-helpers` | `build.mjs` | Reuse already-signed helper binaries; used by the signing pipeline |
| `--helpers-only` | `build.mjs` | Build only the Task Manager launcher and recovery program for the signing pipeline |
| `--probe` | `build.mjs` | Build only `target/release/argus-window-probe.exe` |
| `--quick` | `build.mjs` | Build with the `quick` profile; see [Quick Builds](https://argustask.com/en/docs/dev/development/build/#quick-builds) |

When cross-compiling for another architecture, `build.mjs` outputs to `target/<triple>/release`. `bundle.mjs` generates the installer for the corresponding architecture.

## [Application Resources and Icons](https://argustask.com/en/docs/dev/development/build/#application-resources-and-icons)

GPUI provides the application's Windows manifest, declaring standard privileges, PerMonitorV2 DPI awareness, and Common Controls. The application build script embeds icons and version resources; the Task Manager launcher and recovery helpers embed version resources only, and `argus-launcher.exe` used for administrator startup is a copy of that launcher.

The main executable does not rely on Common Controls 6 from the manifest to start. The installer runs a copy of the main executable (`argus-version.exe`) from a temporary directory to compare versions, and on some machines that process loads `comctl32.dll` 5.82 from `System32`. Importing a function missing from 5.82 causes the executable to fail at startup with a missing entry point error.

`GetWindowSubclass` is therefore imported by ordinal 411, matching the Windows SDK import library (see `src-gpui/src/subclass.rs`). `TaskDialogIndirect`, which exists only in 6.0, is looked up dynamically when showing a dialog (see `src/task_dialog.rs` in vendored GPUI).

### [Icon Sources](https://argustask.com/en/docs/dev/development/build/#icon-sources)

Icons at each size are generated via `node scripts/icons.mjs` from the following sources:

- 16, 20, 24, 30, 32, 36, 40, 42, 48 px: integer-pixel masters in `resources/icons/logo-<size>.svg`.
- 64 and 256 px: `resources/logo.svg`.

In-app logos select from the same set by device pixel size: below 64 px, the largest pixel master not exceeding the target size is centered; at 64 px and above, the vector logo is used. The tray's **App icon** style loads icon resources at the system small-icon size, likewise selecting the matching pixel master.

### [Refreshing the Icon Cache](https://argustask.com/en/docs/dev/development/build/#refreshing-the-icon-cache)

File Explorer caches icons by path and index. When an update replaces `argus.exe` and the administrator-launch `argus.ico` in place, File Explorer does not automatically switch to the new icons.

At the end of installation and updates, the installer runs the new `argus.exe --argus-refresh-icons`. It notifies the shell to discard its icon cache, then instructs the taskbar to reload each shortcut pinned by the current account. Desktop shortcuts, Start menu entries, and pinned taskbar items (including running buttons merged into pinned items) then pick up the new version's icon.

This notification must be sent by a process matching File Explorer's bitness; sending it from the 32-bit installer has no effect. The tray icon is loaded directly from the running executable's own resources and bypasses this cache.

## [Development Profile](https://argustask.com/en/docs/dev/development/build/#development-profile)

The development profile compiles dependencies, `argus`, `argus-view-logic`, and `argus-core` with `opt-level = 2` to maintain table scrolling and sampling performance. Project crates retain line tables for backtraces.

`cargo test` inherits the development profile, compiling `argus`, `argus-core`, and `argus-view-logic` at `opt-level = 0` under the test profile while third-party dependencies still use the development profile. Running a development instance uses the binary produced by `cargo build -p argus --bin argus`.

DirectX shaders in development builds enable optimization while retaining debug info. Performance comparisons use release builds with consistent window size, visual settings, and display conditions.

## [Linkers](https://argustask.com/en/docs/dev/development/build/#linkers)

Development builds and tests on x64 use Rust's bundled `rust-lld`, configured in [`.cargo/config.toml`](https://github.com/Ray-lea/Argus/blob/8b25d72cd360efe37383d2962844a4bc42a4bc18/.cargo/config.toml). Linking `argus.exe` fell from 11–36 seconds with `link.exe` to 5–7 seconds.

Release, quick, and window probe builds use MSVC's `link.exe`. Cargo lacks per-profile linker selection, so `scripts/build.mjs` sets it through an environment variable. `bundle.mjs` stops packaging if the main executable was linked with another linker. ARM64 always uses `link.exe`.

On x64, direct `cargo build --release` and `cargo run --release` commands use `rust-lld` and share `target/release` with `build.mjs`. Alternating between them rebuilds shared dependencies. Worktrees under `target/worktrees/` inherit the main workspace configuration, and older versions of `build.mjs` lack the `link.exe` override. In either case, set the linker in the current terminal first.

```
$env:CARGO_TARGET_X86_64_PC_WINDOWS_MSVC_LINKER = "link.exe"
```

## [UI Logic Compile Times](https://argustask.com/en/docs/dev/development/build/#ui-logic-compile-times)

UI logic that does not depend on GPUI lives in `argus-view-logic` (see [Native UI](https://argustask.com/argus/en/docs/dev/architecture/frontend/)), so its tests do not go through the UI crate. Editing a single function body under the development profile (i5-13500HX) cuts test compilation from about 22 seconds (`argus`) to about 4 seconds (`argus-view-logic`) and development builds from about 68 seconds to about 15 seconds; building `argus-view-logic`'s standalone dependency set takes about 2 minutes the first time and is reused thereafter.

## [Build Directory and Cache](https://argustask.com/en/docs/dev/development/build/#build-directory-and-cache)

The development script launches copies from `target/native-dev/runs` so the compiler can continue updating build outputs. Project checks use a separate `target/rust-analyzer` directory.

Important

Changing the linker, `RUSTFLAGS`, or toolchain triggers a dependency rebuild. See [Linkers](https://argustask.com/en/docs/dev/development/build/#linkers).

## [Dependency feature alignment](https://argustask.com/en/docs/dev/development/build/#dependency-feature-alignment)

Cargo unifies dependency features across the packages selected by one command. If only other workspace members request extra features, `-p argus` and `--workspace` each build their own copies of the dependency and its dependents, including GPUI.

`node scripts/feature-sharing.mjs` compares these feature sets without compiling. It runs in `pnpm check` and CI. `pnpm verify` runs it when `Cargo.toml` or `Cargo.lock` changes.

If the check fails, add the missing features listed in the report.

- For `windows`, use `workspace.dependencies` in the root `Cargo.toml`.
- For other dependencies, use `src-gpui/Cargo.toml`. If `argus` has no direct use for a dependency, still declare it there and explain why.

The check excludes individual builds of other workspace members, which may still use different features.

## [Reclaiming Stale Cache](https://argustask.com/en/docs/dev/development/build/#reclaiming-stale-cache)

`node scripts/build-cache.mjs` previews reclaimable build units and byte totals across target directories. Pass `--apply` to delete them, and `--profile` to restrict cleanup to a single directory.

| Profile | Directory | Default budget |
| --- | --- | --- |
| `debug` | `target/debug` | 40 GiB |
| `check` | `target/rust-analyzer/debug` | 48 GiB |
| `quick` | `target/quick` | 12 GiB |
| `release` | `target/release` | 16 GiB |

When a local `pnpm verify` run includes Rust tests and all checks pass, or after removing a worktree via the script, a low-priority background cleanup triggers at most once per day per checkout directory. CI and sessions with custom Cargo output-directory environment variables skip automatic cleanup. To disable automatic cleanup or adjust per-profile budgets, see [Environment Variables](https://argustask.com/argus/en/docs/dev/development/environment/#build-and-release).

The script compiles a scanner tool with `rustc` in a temporary directory, scanning recognizable build units and incremental caches in the Cargo 1.100 layout. Candidates include dependency versions removed from the lockfile, older compiler outputs untouched for at least 7 days, and incremental caches beyond the 3 most recent copies per crate name. In-use dependencies matching the most recently written compiler, build-script incremental caches, and files modified within the last 24 hours are always retained.

Candidates untouched for 14 days are reclaimed automatically. When a directory exceeds its budget, remaining candidates are also reclaimed oldest-write-first. Budgets act as soft caps measured by file length; hard links and similar filesystem features affect actual freed disk space. Switching back to an older branch or toolchain may require recompiling reclaimed units.

Directories currently in use or missing Cargo markers or lockfiles are skipped. Cleanup acquires Cargo's file lock per directory, re-verifies candidates, and removes only directories whose contents have not changed. Because editors may continue loading proc-macros after compilation finishes, entire build units containing executables or dynamic libraries are preserved. Worktrees, development instance copies, and top-level binaries or packaging artifacts in profile directories are all preserved.

The preview also counts superseded build units from repository crates, including vendored GPUI. It retains the three newest units with matching targets, features, and profiles, plus their dependencies. Age and size limits apply to the rest. Units with dynamic libraries and build scripts are excluded. These estimates are informational. Both `--apply` and automatic cleanup leave these units in place.

## [Quick Builds](https://argustask.com/en/docs/dev/development/build/#quick-builds)

`node scripts/build.mjs --quick` builds `target/quick/argus.exe` with the `quick` profile, also building and embedding the helper binaries. `target/quick` maintains its own full dependency cache.

### [Profile and Compile Times](https://argustask.com/en/docs/dev/development/build/#profile-and-compile-times)

The `quick` profile inherits from the release profile: no debug assertions, and shaders are compiled at build time. It disables cross-crate LTO, uses 16 codegen units, and retains line tables and symbol files.

Release builds re-run LTO across the entire dependency graph after any change, which accounts for nearly all rebuild time; `quick` skips this step.

After editing a single UI source file (i5-13500HX), `quick` rebuilds in about 1 minute 40 seconds versus about 7 minutes 30 seconds for a release build (thin LTO still took 3–4 minutes and was not adopted); clean builds take about 8.5 minutes and 16 minutes respectively.

### [When to Use Quick Builds](https://argustask.com/en/docs/dev/development/build/#when-to-use-quick-builds)

`quick` builds are used for in-development performance comparisons, probe call-stack sampling, and test binaries shared for trial on other machines.

Call-stack sampling cannot use release builds because symbols are stripped. Binaries shared with other machines cannot use development builds because development builds compile shaders at startup from the build machine's source directory and fail to run elsewhere.

Important

Baselines, differences within 10%, and numbers written into commit messages must still be measured with release builds.

For measured differences between `quick` and release builds, see [Performance Measurement](https://argustask.com/argus/en/docs/dev/development/performance/#building-and-running).

## [Isolated Worktrees](https://argustask.com/en/docs/dev/development/build/#isolated-worktrees)

Builds and edits that need to be isolated from the main workspace should run in a separate worktree. The main workspace's development script rebuilds on every save, and uncommitted changes from others can temporarily break compilation.

Subcommands of `node scripts/worktree.mjs`:

| Subcommand | Purpose |
| --- | --- |
| `add <name> [<ref>] [--branch <branch>] [--seed <profile>]` | Create a worktree at `target/worktrees/<name>` |
| `remove <name>` | Remove a worktree |
| `list` | List existing worktrees |

Worktrees live inside the repository directory and inherit its rustup override. Without `--branch`, the worktree checks out the specified commit (default `HEAD`).

`--seed quick` (or `debug`, `release`) filters precompiled registry and Git dependencies from the main workspace by package names present in the new worktree's `Cargo.lock`. File timestamps are preserved during copying, and the two worktrees write to independent copies thereafter. Workspace crates, vendored GPUI, and incremental caches are left for the new worktree to generate, and UI component crates depending on local packages also recompile.

Under the `quick` profile, seeding copies about 3.4 GB and cuts the first build from about 8.5 minutes to about 3 minutes 20 seconds (i5-13500HX).

Last updated December 27, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/development/build.md)

### On this page

[Toolchain and Release Profile](https://argustask.com/en/docs/dev/development/build/#toolchain-and-release-profile) [Build Scripts](https://argustask.com/en/docs/dev/development/build/#build-scripts) [Application Resources and Icons](https://argustask.com/en/docs/dev/development/build/#application-resources-and-icons) [Icon Sources](https://argustask.com/en/docs/dev/development/build/#icon-sources) [Refreshing the Icon Cache](https://argustask.com/en/docs/dev/development/build/#refreshing-the-icon-cache) [Development Profile](https://argustask.com/en/docs/dev/development/build/#development-profile) [Linkers](https://argustask.com/en/docs/dev/development/build/#linkers) [UI Logic Compile Times](https://argustask.com/en/docs/dev/development/build/#ui-logic-compile-times) [Build Directory and Cache](https://argustask.com/en/docs/dev/development/build/#build-directory-and-cache) [Dependency feature alignment](https://argustask.com/en/docs/dev/development/build/#dependency-feature-alignment) [Reclaiming Stale Cache](https://argustask.com/en/docs/dev/development/build/#reclaiming-stale-cache) [Quick Builds](https://argustask.com/en/docs/dev/development/build/#quick-builds) [Profile and Compile Times](https://argustask.com/en/docs/dev/development/build/#profile-and-compile-times) [When to Use Quick Builds](https://argustask.com/en/docs/dev/development/build/#when-to-use-quick-builds) [Isolated Worktrees](https://argustask.com/en/docs/dev/development/build/#isolated-worktrees)
