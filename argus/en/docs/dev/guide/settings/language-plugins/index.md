---
title: "Language plugins · Development · Argus Docs"
description: "A language plugin adds a third-party translation to Argus or replaces a built-in translation. Each .argusplugin file contains text only."
url: "https://argustask.com/en/docs/dev/guide/settings/language-plugins/"
---

/

[Home](https://argustask.com/argus/en/) [Download Argus v0.10.0](https://argustask.com/argus/en/download/) [Switch to Chinese documentation](https://argustask.com/argus/docs/) [GitHub repository](https://github.com/Ray-lea/Argus)

# Language plugins

A language plugin adds a third-party translation to Argus or replaces a built-in translation. Each `.argusplugin` file contains text only. Argus never executes its contents or downloads plugins. For authoring instructions, see [Writing a language plugin](https://argustask.com/argus/en/docs/dev/development/plugins/).

## [Add and use a plugin](https://argustask.com/en/docs/dev/guide/settings/language-plugins/#add-and-use-a-plugin)

In **Settings → Language and appearance → Language plugins**, click **Browse community plugins** to open [Language Plugins on GitHub](https://github.com/Ray-lea/Argus/discussions/categories/language-plugins). See [Community language plugins](https://argustask.com/argus/en/docs/dev/guide/community-language-plugins/) for help finding, trying, updating, and sharing plugins.

After downloading a plugin, add it from the local file.

1. Open **Settings → Language and appearance → Language plugins**, click **Add**, and select the file.
2. Check the name, author, version, and language in the dialog, then click **Use**.
3. Check the new translation and click **Keep** within 15 seconds. Otherwise Argus restores the previous language.

Argus saves a copy. Moving or deleting the original file does not affect it. Adding a plugin with the same ID replaces the saved copy. Up to 64 plugins can be installed.

Added plugins also appear under **Display language**. Choose a built-in language or click **Stop using** next to the plugin to deactivate it.

## [Translation limits](https://argustask.com/en/docs/dev/guide/settings/language-plugins/#translation-limits)

Third-party translations can contain mistakes. Argus does not review them and applies the following safeguards.

- Important prompts for ending processes, deleting services, granting permissions, and running new tasks always use built-in text in the plugin's fallback language. The same applies to digital signature status and language plugin settings.
- Translations containing URLs, hidden characters, or mismatched placeholders revert to the fallback language. Argus shows a count of rejected translations below the plugin.
- If an update changes the source text, the existing translation remains visible. Argus lists how many entries need review. New strings use the fallback language until the plugin is updated.

Plugins do not change the installer, Windows dialogs, system errors, changelogs, or the website. [Exporting settings](https://argustask.com/argus/en/docs/dev/guide/settings/#import-and-export) excludes language plugins.

## [Recover from a plugin problem](https://argustask.com/en/docs/dev/guide/settings/language-plugins/#recover-from-a-plugin-problem)

If startup with a plugin fails to finish, the next launch skips that plugin, uses the built-in language from Settings, and explains the issue on the **Language plugins** card. Choose the plugin again or delete it. Leaving it unchanged makes Argus retry on the following launch.

A missing or damaged file also triggers a return to the built-in language with an explanation. Click **Stop using** to stop looking for that plugin on startup.

## [Delete a plugin](https://argustask.com/en/docs/dev/guide/settings/language-plugins/#delete-a-plugin)

Click **Delete** next to the plugin and confirm. Argus removes its saved copy and leaves the original file intact.

Last updated December 27, 2026

[Edit on GitHub](https://github.com/Ray-lea/Argus/edit/main/docs-en/guide/settings/language-plugins.md)

### On this page

[Add and use a plugin](https://argustask.com/en/docs/dev/guide/settings/language-plugins/#add-and-use-a-plugin) [Translation limits](https://argustask.com/en/docs/dev/guide/settings/language-plugins/#translation-limits) [Recover from a plugin problem](https://argustask.com/en/docs/dev/guide/settings/language-plugins/#recover-from-a-plugin-problem) [Delete a plugin](https://argustask.com/en/docs/dev/guide/settings/language-plugins/#delete-a-plugin)
