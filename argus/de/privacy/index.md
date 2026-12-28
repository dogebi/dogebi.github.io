---
title: "Datenschutz · Argus"
description: "Wie Argus Daten speichert und Update-Dienste nutzt."
url: "https://argustask.com/de/privacy/"
---

# Datenschutz

Wie Argus Daten speichert und Update-Dienste nutzt.

Argus verarbeitet Informationen zu Prozessen, Hardware, Netzwerkverbindungen und Ressourcen lokal. Einstellungen, der Verlauf (standardmäßig 30 Tage aufbewahrt), die Prüfergebnisse für die digitalen Signaturen von Programmdateien und Diagnoseprotokolle bleiben auf dem Gerät. Argus enthält weder Nutzungstelemetrie noch Werbetracker oder automatische Absturzberichte und lädt Prozesslisten, Befehlszeilen, Kontonamen, Dateiinhalte oder Verlauf nicht automatisch hoch.

### Netzwerkfunktionen und Einstellungen

| Funktion | Verbindungszeitpunkt, Empfänger und gesendete Daten | Steuerung |
| --- | --- | --- |
| Updateprüfung und Downloads | Argus sucht standardmäßig etwa eine Minute nach dem Start und dann täglich nach Updates. Nach Fehlern folgt nach sechs Stunden ein neuer Versuch. Installierte Kopien laden Updates automatisch herunter. Die Automatik bevorzugt die zuletzt erfolgreiche Quelle und kann GitHub Releases samt Dateiservern und den Cloudflare-Spiegel (update.argustask.com und dl.argustask.com) gleichzeitig anfragen. Bei Fehlern folgen der gewählte Proxy, `gh-proxy.com` und `gh-proxy.org`. Bis 0.9.2 kam auch die stillgelegte Domain `ghfast.top` zum Einsatz. Bei „Nur offizieller Spiegelserver“ kontaktiert der Updater nur diesen. Empfänger sehen IP-Adresse, Uhrzeit, URL (Kanal, Version oder Sprache), User-Agent `Argus/<version>` und angeforderte Bytebereiche. Quellenauswahl und Teildownloads bleiben lokal. | Unter Einstellungen → Updates → Automatisch nach Updates suchen abschalten, um künftig manuell zu prüfen; laufende Downloads können fertig werden. Downloadquelle → Nur GitHub deaktiviert Proxy-Fallbacks; alternativ lässt sich ein Proxy wählen. Auch portable Versionen prüfen Updates und öffnen den Browser zum Download. |
| PawnIO installieren oder aktualisieren | Nach manuellem Aktivieren der Kernelsensoren und Freigabe der Treiberinstallation oder -aktualisierung lädt Argus benötigte Installationsdateien von den offiziellen PawnIO-GitHub-Releases und Auslieferungsdomains. Diese Dienste sehen IP-Adresse, Anfragezeit, Datei-URL und Argus-Version. | Kernelsensoren sind optional; ausgeschaltet erfolgt dieser Download nicht. Wiederhergestellte Einstellungen laden oder installieren keine Treiber automatisch. |
| Externe Links und Rückmeldungen | Links zum Projekt, zu Releases, PawnIO, QQ-Gruppen, dem Discord-Server oder zum Telegram-Kanal öffnen Browser oder zugeordnete Anwendung. Eingereichte Meldungen, Gruppennachrichten, Protokolle oder Screenshots geben ihren Inhalt und zugehörige Kontoinformationen an den Empfänger weiter. Beim Öffnen des GitHub-Formulars aus dem Bericht zur Hardwareunterstützung enthält die Adresse den Prozessornamen und den Hardwarecode, nicht den Bericht. | Benutzer öffnen Links, wählen Anhänge und senden Inhalte selbst. Protokolle können System- und Hardwareinformationen sowie Fehlerpfade einschließlich Benutzerordnernamen enthalten; sensible Inhalte können vor dem Versand geprüft und entfernt werden. Der Bericht zur Hardwareunterstützung enthält Hardwaremodelle, die BIOS-Version und Sensorrohdaten, jedoch keine Seriennummern, Kontonamen oder Pfade. Bei einem noch nicht unterstützten Datenträger enthält er auch die SMART-Attribute, etwa Betriebsstunden und geschriebene Datenmenge. Er wird vor dem Kopieren vollständig angezeigt und vom Benutzer selbst eingefügt. Öffentliche Meldungen und Anhänge sind für andere sichtbar. |

Der KI-Zugriff ist standardmäßig ausgeschaltet. Ist er eingeschaltet, können KI-Clients desselben Windows-Benutzers auf diesem Computer Daten zu Prozessen, Leistung, Verlauf, Diensten und Autostartelementen lesen. Argus gibt keine Befehlszeilen, Kontonamen, Netzwerkverbindungen oder Adressen weiter. KI-Clients können Gelesenes an die von ihnen genutzten Modelldienste senden; dafür gelten die Datenschutzbestimmungen des jeweiligen Clients. Siehe [KI-Zugriff](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/ai-access.md) (auf vereinfachtem Chinesisch).

Cloudflare stellt Website, Dokumentation und Downloads bereit und kann IP-Adresse, Anfragezeit, Ressourcenpfad sowie Browser- oder Clientkennung verarbeiten. Die Dokumentensuche läuft im Browser. Cloudflare leitet Projekt-E-Mails an den Verantwortlichen weiter. Siehe [Cloudflare-Datenschutzrichtlinie](https://www.cloudflare.com/privacypolicy/).

Die Argus-Server rufen öffentliche Projektstatistiken von GitHub ab. Der Browser ruft sie bei Argus ohne Cookies oder Referrer ab. Der Spiegelserver zählt Anfragen für vollständige Downloads pro Datei ohne Besucherkennungen.

Drittdienste verarbeiten Anfragedaten nach ihren eigenen Datenschutzregeln:

- GitHub-Downloads, Downloads des PawnIO-Installers und Problemmeldungen: [GitHub-Datenschutzerklärung](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- `gh-proxy.com` und das derzeit dorthin umleitende `gh-proxy.org`: [GH-Proxy-Datenschutzrichtlinie](https://gh-proxy.com/privacy). Betreiber eigener Proxys veröffentlichen ihre Regeln selbst und verwalten ihren Dienst. Nur GitHub vermeidet Updateanfragen an Proxys.
- QQ-Gruppen und QQ-Dienste: die über die [Produktrichtlinien von Tencent](https://www.tencent.com/zh-cn/policies/) verlinkten QQ-Datenschutzregeln.
- [Discord-Datenschutzrichtlinie](https://discord.com/privacy).
- Telegram-Kanal: [Telegram-Datenschutzrichtlinie](https://telegram.org/privacy). Andere manuell geöffnete Websites verwenden ihre eigenen veröffentlichten Richtlinien.

Anleitungen auf vereinfachtem Chinesisch finden sich unter [Update-Einstellungen](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/updates.md) und [Kernelsensoren](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/kernel-sensors.md). Datenschutzfragen können über [GitHub Issues](https://github.com/Ray-lea/Argus/issues) gestellt werden; für Sicherheitslücken oder sensible Inhalte dient ein [vertraulicher Sicherheitsbericht](https://github.com/Ray-lea/Argus/security/advisories/new).
