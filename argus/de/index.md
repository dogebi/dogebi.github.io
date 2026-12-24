---
title: "Argus · Ein schneller, moderner und informativer Windows-Task-Manager"
description: "Argus ist ein quelloffener Task-Manager für Windows: native GPU-Oberfläche, Kurven im Takt des Displays, Ports, Dateisperren, Datenträger-I/O pro Prozess, Datenträgerzustand und 30 Tage Verlauf."
url: "https://argustask.com/de/"
---

# Ein schneller, moderner, informativer Task-Manager für Windows

Ersetzt den Task-Manager `Ctrl` `Shift` `Esc` öffnet Argus

Argus liest Windows direkt mit Rust aus und zeichnet sein Fenster auf der GPU. Prozesse, Leistung, Dienste, Autostart, Netzwerkverbindungen und Dateisperren sind in einem flüssigen Fenster vereint.

[Für Windows herunterladen](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Portable Version und Prüfsummen](https://argustask.com/argus/de/download/)

[**v0.9.2** Veröffentlicht am 21. Dez. 2026 · Neuerungen](https://argustask.com/de/changelog/#v0.9.2)

Windows 10 / 11 · x64 · ARM64 · Installation: 15.3 MiB · Open Source · AGPL-3.0

Sponsoren [Sponsor werden →](mailto:contact@argustask.com)

[Real official LLM APIs, clear pricing.](https://zhenapi.ai/p/argus)

## Demo der Oberfläche

- ![Die Seite Prozesse wechselt von der App-Ansicht zur Prozessstruktur; eine Suche nach code lässt Visual Studio Code und seine untergeordneten Prozesse übrig](https://argustask.com/assets/feature-stills/processes-de-light.svg)![Die Seite Prozesse wechselt von der App-Ansicht zur Prozessstruktur; eine Suche nach code lässt Visual Studio Code und seine untergeordneten Prozesse übrig](https://argustask.com/assets/feature-stills/processes-de-dark.svg)
  **Prozesse**: Ansicht nach App, als Prozessstruktur, Liste oder Verteilung; suchen, sortieren und ganze Strukturen beenden. Mehrere Prozesse gemeinsam beenden oder ihre Priorität ändern, CPU-Kerne wählen sowie Handles, Module und Threads untersuchen. Markierungen neben dem Namen zeigen 32-Bit-Programme, nicht signierte und nicht reagierende Programme sowie mögliche Ressourcenlecks.
- ![Die Seite Leistung zeigt Auslastung, Geschwindigkeit, Temperatur und Leistung der CPU mit einem Diagramm je P- und E-Kern](https://argustask.com/assets/feature-stills/performance-de-light.svg)![Die Seite Leistung zeigt Auslastung, Geschwindigkeit, Temperatur und Leistung der CPU mit einem Diagramm je P- und E-Kern](https://argustask.com/assets/feature-stills/performance-de-dark.svg)
  **Leistung**: CPU-Last je Kern, Takt, Temperatur und Leistungsaufnahme, Netzwerkdurchsatz sowie Details zu Arbeitsspeicher, Datenträgern (SMART) und GPU
- ![Auf der Seite Verlauf wird in der Liste der Zeiträume „3 Tage“ gewählt, dann werden nacheinander zwei Abschnitte im Diagramm angeklickt; darunter erscheinen jeweils die aktivsten Prozesse](https://argustask.com/assets/feature-stills/history-de-light.svg)![Auf der Seite Verlauf wird in der Liste der Zeiträume „3 Tage“ gewählt, dann werden nacheinander zwei Abschnitte im Diagramm angeklickt; darunter erscheinen jeweils die aktivsten Prozesse](https://argustask.com/assets/feature-stills/history-de-dark.svg)
  **Verlauf**: nach Wahl des Zeitraums zeigt ein Klick auf einen Zeitpunkt im Diagramm die damals aktivsten Prozesse
- ![Nach dem Ziehen einer Tabelle auf das Fenster listet ein Dialog Excel und den Windows-Explorer als verwendende Prozesse auf; einer davon wird beendet](https://argustask.com/assets/feature-stills/files-de-light.svg)![Nach dem Ziehen einer Tabelle auf das Fenster listet ein Dialog Excel und den Windows-Explorer als verwendende Prozesse auf; einer davon wird beendet](https://argustask.com/assets/feature-stills/files-de-dark.svg)
  **Dateisperren**: Datei oder Ordner auf das Fenster ziehen, um die verwendenden Prozesse aufzulisten
- ![Per Rechtsklick auf HandBrake wird die Priorität auf Niedrig gesetzt und danach der Effizienzmodus aktiviert](https://argustask.com/assets/feature-stills/rules-de-light.svg)![Per Rechtsklick auf HandBrake wird die Priorität auf Niedrig gesetzt und danach der Effizienzmodus aktiviert](https://argustask.com/assets/feature-stills/rules-de-dark.svg)
  **Kontextmenü**: Priorität festlegen, Effizienzmodus aktivieren oder eine Regel für jeden Start hinzufügen
- ![Eine Suche nach 8080 auf der Seite Verbindungen findet den Prozess, der den Port abhört, und den damit verbundenen Prozess; die Verbindung wird geschlossen](https://argustask.com/assets/feature-stills/ports-de-light.svg)![Eine Suche nach 8080 auf der Seite Verbindungen findet den Prozess, der den Port abhört, und den damit verbundenen Prozess; die Verbindung wird geschlossen](https://argustask.com/assets/feature-stills/ports-de-dark.svg)
  **Verbindungen und Ports**: Verbindungen und ihre Prozesse nach Port finden und schließen

Telefon quer halten, um den ganzen Desktop zu sehen

- GitHub-Sterne **35k** Stand: 24. Dez.
- Downloads **445.247** Aus GitHub Releases
- Versionen **14** Seit 16. Okt.
- Commits **20** Seit 22. Dez.

Entwickelt, um Probleme aufzuspüren. Seiten erscheinen innerhalb weniger Dutzend Millisekunden, Kurven bewegen sich im Takt des Displays. Ports, Dateisperren, Prozess-I/O, Datenträgerzustand und 30 Tage Verlauf sind zentral verfügbar.

## Schnell

Vom Klick bis zur sichtbaren Seite benötigt Argus einen Bruchteil der Zeit des Task-Managers. Nach PID sortieren: 52 ms gegenüber 871 ms.

AMD Ryzen 9 9950X, während der Messungen etwa 12 % CPU-Auslastung

Median vom Mausklick (beim Kaltstart vom Programmstart) bis zur vollständigen Anzeige des Zielinhalts im Fenster. [Rohdaten](https://argustask.com/benchmarks/windows-interaction.json)

## Modern

Ein natives, von der GPU gezeichnetes Fenster im Takt jedes Display-Frames. Darstellung, Akzentfarbe und Design folgen Windows.

### Fließende Kurven

Dieselbe aufgezeichnete Last, auf zwei Arten gezeichnet: Argus verschiebt die Kurve mit der Bildwiederholrate; der Task-Manager springt bei jeder Aktualisierung weiter.

### Systemakzent übernehmen

Mica unter Windows 11. Eine Akzentfarbe wählen, um das Fenster oben anzupassen.

### Jederzeit ein- oder ausblenden

Das globale Tastenkürzel lässt sich ändern oder deaktivieren. Im Infobereich verborgen stoppt das Fenster seine Darstellung; Datenerfassung, Verlauf und Regeln laufen weiter.

### Durchgehend nativ

Die Oberfläche nutzt Rust und GPUI Kit. Prozess- und Hardwaredaten stammen aus NT- und Win32-Schnittstellen; Direct3D 11 zeichnet das Fenster, DirectComposition setzt es zusammen.

## Umfassende Informationen

Informationen, für die der Task-Manager andere Werkzeuge benötigt oder die er nicht anzeigt. Die Tabelle zeigt die Unterschiede.

| Aufgabe | Argus | Task-Manager |
| --- | --- | --- |
| Welcher Prozess einen Port belegt | Die Seite „Verbindungen“ listet TCP- und UDP-Endpunkte auf; sie ermöglicht die Suche nach einer exakten Portnummer und das Schließen von Verbindungen | Erfordert Ressourcenmonitor oder Befehlszeile |
| Welcher Prozess eine Datei belegt | Datei oder Ordner ins Fenster ziehen und den belegenden Prozess beenden | Erfordert den Ressourcenmonitor |
| Über- und untergeordnete Prozesse | Prozessbaumansicht | Nur nach Anwendung gruppiert |
| Datenträger-Lese- und Schreibzugriffe | Getrennte Lese-, Schreib- und I/O-Raten je Prozess | Eine gemeinsame Datenträgerspalte |
| Zustand und Abnutzung des Datenträgers | Die Detailseite des Datenträgers zeigt Zustand, verbleibende Lebensdauer, Temperatur und SMART-Attribute | Nur Modell, Kapazität und Übertragungsraten |
| Ein ausgelasteter Moment von gestern | Kurven standardmäßig 30 Tage lang, mit den jeweils aktivsten Prozessen zu jedem Zeitpunkt oder Zeitraum | Der App-Verlauf zeigt kumulierte Summen |
| Priorität und Effizienzmodus | Als Regel speichern, die bei jedem Programmstart greift | Gilt nur für den laufenden Prozess |
| Starttyp eines Dienstes ändern | Auf der Seite „Dienste“ direkt auf Automatisch, Manuell oder Deaktiviert stellen | Erfordert die Dienste-Konsole |
| CPU-Temperatur und Leistungsaufnahme | CPU-Pakettemperatur, Leistungsaufnahme und Messwerte je Kern mit optionalen Kernelsensoren | Nicht angezeigt |
| Leistungs- und Effizienzkerne | Kernansicht nach P- und E-Kernen filtern, mit getrennten Taktraten | Logische Prozessoren ohne Kerntypen |
| Leistungsaufnahme und Taktraten der GPU | Die Seite „Leistung“ zeigt Leistungsaufnahme, Kern- und Grafikspeichertakt der GPU sowie die Auslastung jeder Engine | Nur Auslastung, Speicher und Temperatur |
| Akkuzustand | Die Seite „Leistung“ zeigt Zustand, Ladezyklen, Auslegungskapazität sowie Lade- oder Entladeleistung | Nicht angezeigt |

## KI-Zugriff

KI-Clients auf diesem Computer können über MCP Prozesse, Leistung, Verlauf, Dienste und Autostartelemente nur lesend abfragen. Standardmäßig ausgeschaltet und ohne Netzwerkport; Clients können keine Prozesse beenden und keine Einstellungen ändern.

### Nur lesend, nur auf diesem Computer

- **Nur lesend**
  Prozesse, Leistung, Verlauf, Dienste und Autostartelemente lassen sich abfragen; Clients können keine Prozesse beenden und weder Dienste noch Autostartelemente oder Einstellungen ändern.
- **Nur auf diesem Computer**
  Clients erreichen Argus über eine Named Pipe, die nur Programmen desselben Windows-Benutzers antwortet, die nicht in einer Sandbox laufen; es wird kein Netzwerkport geöffnet.
- **Standardmäßig aus**
  Einschalten unter Einstellungen → KI-Zugriff; die Karte „Zugriffsstatus“ zeigt Client und Zeitpunkt der letzten Abfrage.
- **Nicht weitergegeben**
  Befehlszeilen, Kontonamen, Netzwerkverbindungen und Adressen, Seriennummern, Datenträgerdetails und SMART-Daten. Benutzerordner in Pfaden erscheinen als Umgebungsvariablen.

Ein KI-Client kann Abfrageergebnisse an den von ihm genutzten Modelldienst senden; vor dem Einschalten daher die Datenschutzbestimmungen des Clients prüfen. [Guide](https://argustask.com/en/docs/guide/settings/ai-access/)

### Argus in einem KI-Client hinzufügen

KI-Zugriff in den Einstellungen einschalten, dann die Anweisung an einen KI-Client senden, der Befehle ausführen oder Dateien bearbeiten kann, oder die Konfiguration von Hand hinzufügen.

Fügen Sie Argus als lokalen MCP-Server (Name argus, Transport stdio, Befehl \`C:\\Program Files\\Argus\\argus.exe\`, Argumente \`--mcp\`) zur MCP-Konfiguration dieses KI-Clients hinzu und erklären Sie, wie sie neu geladen wird, damit die Änderung wirksam wird.

Maßgeblich ist der Programmpfad auf der Karte in den Einstellungen; bei der portablen Version ist es der Speicherort des Programms.

## Stetige Weiterentwicklung

Seit der ersten Veröffentlichung am 16. Okt. 2026: 14 Versionen. Jede Änderung wird im Änderungsprotokoll festgehalten.

1. [v0.9.2](https://argustask.com/argus/de/changelog/#v0.9.2) 21. Dez. 2026
   Neueste Version
   Version v0.9.2 ergänzt Kennzeichen neben Prozessnamen, die Prüfung digitaler Signaturen, die Ansicht „Verteilung“ auf der Prozessseite und den Stil „Zweizeilige Kurven“ für die Taskleistenanzeige und verbessert das Scrollgefühl mit Mausrad und Touchpad. Außerdem senkt diese Version auf einigen Motherboards das Risiko, dass der gesamte Rechner nach dem Einschalten der Kernelsensoren einfriert, und korrigiert die Position der Taskleistenanzeige bei verschiedenen Taskleisten-Layouts. Wenn Sie den privilegierten Dienst oder den KI-Zugriff verwenden, lesen Sie zuerst „Hinweise zur Aktualisierung“.
   - Kennzeichen neben Prozessnamen
   - Kennzeichen in Verlauf und Prozessbeobachtung
   - Prüfung digitaler Signaturen
   - Ansicht „Verteilung“
   - Scrollen und Touchpad-Gesten
   - Tastaturbedienung im Verlauf
   Neue Funktionen 16 · Fehlerbehebungen 19
2. [v0.9.1](https://argustask.com/argus/de/changelog/#v0.9.1) 17. Dez. 2026
   Taskleistenanzeige auf der neueren Taskleiste: Neuere Windows-11-Versionen legen die Infobereichssymbole und die Uhr in denselben Bereich wie die Schaltflächen der Taskleiste.
   - Taskleistenanzeige auf der neueren Taskleiste
   - Taskleistenanzeige erscheint und verschwindet
   - Ausführung als Administrator und portable Version
   - Speichern der Oberflächeneinstellungen
   Fehlerbehebungen 4
3. [v0.9.0](https://argustask.com/argus/de/changelog/#v0.9.0) 17. Dez. 2026
   Version v0.9.0 ergänzt auf der Leistungsseite Detailansichten für Arbeitsspeicher und GPU. Damit lassen sich Speichermodule je Steckplatz vergleichen sowie aktuelle RAM-Timings und Temperaturen, GPU-Sensoren, Leistungskurven, Taktdrosselungsdauern und die PCIe-Verbindung einsehen. Die Datenträgerdetails lesen den USB-Verbindungsmodus sowie Zustandsdaten von NVMe-Laufwerken in ausgewählten USB-Gehäusen aus. Auf der Prozessseite kommen ein Fenster zur Prozessuntersuchung, die Auswahl von CPU-Kernen (CPU-Sets) auf Prozessoren mit Hybridarchitektur, gemerkte Prozesse und Aufgabenbeschreibungen für Browser-Unterprozesse hinzu; in der Ansicht „Apps“ werden außerdem Taskleistenfenster aufgeführt. Neu sind darüber hinaus eine Suche auf den Seiten „Einstellungen“ und „Komponenten“, der Import und Export von Konfigurationsdateien, das Ausblenden des Symbols im Infobereich, Abstand und Verschieben der Taskleistenanzeige per Ziehen, Schriftstärke und benutzerdefinierte Farben für Anzeigen sowie zusätzliche Messwerte und Schwellenwerte. Die Oberfläche unterstützt nun auch Türkisch, brasilianisches Portugiesisch, Hebräisch, Ukrainisch und Arabisch (mit gespiegeltem Rechts-nach-links-Layout für Hebräisch und Arabisch). Verlaufsaufzeichnungen und Prozessbeobachtung nutzen ein neues spaltenorientiertes Kompressionsformat, das den Platzbedarf auf Datenträger und im Arbeitsspeicher deutlich senkt und Abfragen beschleunigt. Lesen Sie bei Verwendung des privilegierten Dienstes oder eines gemeinsam mit älteren Versionen genutzten Verlaufsordners zuerst „Hinweise zur Aktualisierung“. Die ausführliche Verwendung aller Funktionen finden Sie auf der Dokumentationswebsite (auf Englisch).
   - Arbeitsspeicherdetails
   - GPU-Details
   - USB- und externe Datenträgerdetails
   - Intel- und Motherboard-Sensoren
   - Gerätenamen auf der Leistungsseite
   - Prozess untersuchen
   Neue Funktionen 23 · Leistung 6 · Fehlerbehebungen 22

[Vollständiges Änderungsprotokoll](https://argustask.com/argus/de/changelog/) [GitHub Releases](https://github.com/Ray-lea/Argus/releases)

## Open Source

Argus wird auf GitHub öffentlich unter AGPL-3.0 entwickelt. Code, Probleme und Veröffentlichungen sind öffentlich; Rückmeldungen und Beiträge sind willkommen.

[Ray-lea / Argus](https://github.com/Ray-lea/Argus) Ein schneller, moderner und informativer Windows-Task-Manager

- 34.831 Sterne
- 1.136 Forks
- AGPL-3.0

- Rust
- GPUI
- Direct3D 11
- NT API
- Windows 11

[Auf GitHub einen Stern vergeben](https://github.com/Ray-lea/Argus) [Fork erstellen](https://github.com/Ray-lea/Argus/fork)

### Fortlaufende Entwicklung

20 Commits seit Entwicklungsbeginn am 22. Dez..

22. Dez. 23. Dez.

### Aus dem Quellcode bauen

Benötigt Visual Studio C++ Build Tools, stable MSVC Rust, Node.js und pnpm.

```
git clone https://github.com/Ray-lea/Argus.git
cd Argus
rustup override set stable-x86_64-pc-windows-msvc
pnpm install
start.bat build
# Erstellt target\release\argus.exe
```

[Development guide](https://argustask.com/en/docs/development/)

### Rückmeldung und Unterstützung

- [**Offizieller Discord-Server** Fragen stellen, Feedback teilen und sich mit anderen austauschen](https://discord.gg/DUJzvrTNDq)
- [**Telegram-Kanal** Neuigkeiten zu Versionen und zum Projekt erhalten](https://t.me/argustask)
- [**GitHub Issues** Fehler melden oder Funktion vorschlagen](https://github.com/Ray-lea/Argus/issues/new/choose)
- [**Sicherheitsberichte** Sicherheitslücke vertraulich melden](https://argustask.com/argus/de/security/)

**Argus** Projektunterstützung & besonderer Dank [bronyaicu](https://github.com/bronyaicu)

Argus entwickelt sich dank dieser Unterstützung weiter.

## Häufige Fragen

**Kann Argus den Windows-Task-Manager ersetzen?**

Ja. Unter Einstellungen → Berechtigungen die Ersetzung aktivieren: Ctrl+Shift+Esc, das Taskleistenmenü und taskmgr öffnen dann Argus. Erforderlich sind der optionale privilegierte Dienst und eine Administratorfreigabe. Das Abschalten stellt den Task-Manager wieder her.

[Mehr erfahren](https://argustask.com/en/docs/architecture/task-manager/)

**Warum meldet Sicherheitssoftware die Ersetzung des Task-Managers?**

Die Ersetzung leitet Starts von taskmgr.exe über den IFEO-Wert Debugger an Argus weiter, einen Mechanismus, den auch manche Schadsoftware nutzt. Kaspersky, Malwarebytes und andere melden diesen Registrierungswert deshalb möglicherweise. Ausnahmen für Dateien oder Ordner decken diese Erkennung nicht ab. Melden Sie dem Hersteller einen Fehlalarm, oder stellen Sie unter Einstellungen → Berechtigungen den Task-Manager wieder her und öffnen Sie Argus mit der globalen Tastenkombination, standardmäßig Ctrl+Alt+Esc.

[Mehr erfahren](https://argustask.com/en/docs/guide/settings/task-manager/#antivirus-interference)

**Sind Administratorrechte erforderlich?**

Standardrechte genügen für Prozesse und Ressourcen. Der optionale privilegierte Dienst übernimmt Vorgänge und Erfassung mit zusätzlichen Rechten, etwa die Dienststeuerung und den Netzwerkverkehr pro Prozess. Seine Installation benötigt Administratorfreigabe; die Oberfläche kann mit Standardrechten laufen.

[Mehr erfahren](https://argustask.com/en/docs/guide/settings/permissions/)

**Welche Windows-Versionen werden unterstützt?**

Windows 10 22H2 (Build 19045) und neuer, einschließlich Windows 11, auf x64 und ARM64 mit DirectX-11-fähiger Grafik und Treiber.

[Mehr erfahren](https://argustask.com/en/docs/guide/hardware-data/#system-compatibility)

**Wie hoch ist der Ressourcenbedarf im Hintergrund?**

Im Infobereich und im minimierten Zustand gilt standardmäßig ein 5-Sekunden-Intervall, und ausgeblendete Oberflächencaches werden automatisch freigegeben. Bei aktivem Desktop- oder Taskleistenmonitor gilt die Vordergrund-Aktualisierungsrate.

[Mehr erfahren](https://argustask.com/en/docs/guide/resident-mode/)

**Warum fehlt die CPU-Temperatur?**

Windows meldet die Prozessortemperatur nicht direkt. Mit Kernelsensoren unter Einstellungen → Berechtigungen liest Argus Temperaturen, Leistung und Kernwerte über den privilegierten Dienst und den signierten PawnIO-Treiber.

[Mehr erfahren](https://argustask.com/en/docs/guide/hardware-data/)

**Welche Daten können KI-Clients lesen?**

Wenn Einstellungen → KI-Zugriff aktiviert ist, sind nur schreibgeschützte Daten zu Prozessen, Leistung, Verlauf, Diensten und Autostartelementen abrufbar. Sensible Felder wie Befehlszeilen, Kontonamen, Netzwerkverbindungen und SMART-Daten werden nicht bereitgestellt; die vollständige Liste steht in der Anleitung.

[Mehr erfahren](https://argustask.com/en/docs/guide/settings/ai-access/)

**Lädt Argus Daten hoch?**

Prozesslisten, Verlauf und Einstellungen bleiben auf dem Rechner. Argus enthält keine Nutzungstelemetrie, Werbeverfolgung oder automatischen Absturzberichte. Netzwerkzugriffe betreffen Updates, optionale PawnIO-Downloads und bewusst geöffnete externe Links. Updateprüfungen lassen sich auf manuell stellen. Ist der KI-Zugriff eingeschaltet, hängt es vom jeweiligen KI-Client ab, ob die gelesenen Daten hochgeladen werden.

[Mehr erfahren](https://argustask.com/argus/de/privacy/)

**Installierte oder portable Version?**

Die Installationsversion bietet In-App-Updates, Startmenü-Verknüpfungen und systemweite Installation; die portable Version ist eine einzelne ausführbare Datei mit manuellen Updates. Beide teilen sich Einstellungen und Verlauf.

[Mehr erfahren](https://argustask.com/argus/de/download/)

**Warum liegen Argus-Ordner unter Program Files, obwohl Argus woanders installiert ist?**

Der privilegierte Dienst, „Als Administrator ausführen“ und die Kernelsensoren laufen ohne jedesmalige Bestätigung als SYSTEM oder Administrator. Ihre Dateien liegen deshalb unabhängig vom Installationsort unter Program Files, wo nur Administratoren Änderungen vornehmen können. Sie werden erst angelegt, wenn diese Funktionen aktiviert werden.

[Mehr erfahren](https://argustask.com/en/docs/guide/settings/permissions/)

## Argus herunterladen

Kostenlos und quelloffen. Die installierte Version lädt Updates im Hintergrund und prüft vor der Installation jede Signatur.

[Installationspaket herunterladen](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Portable Version und Prüfsummen](https://argustask.com/argus/de/download/)

v0.9.2 · Windows 10 22H2, Build 19045, oder neuer, einschließlich Windows 11; x64 und ARM64. · [Documentation](https://argustask.com/en/docs/)
