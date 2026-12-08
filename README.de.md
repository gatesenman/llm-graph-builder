# Knowledge Graph Builder

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md)

App, die aus Dokumenten Wissensgraphen für Visualisierung und Fragen und Antworten baut

Wandeln Sie unstrukturierte Daten (PDFs, DOCs, TXTs, YouTube-Videos, Webseiten usw.) in einen strukturierten Wissensgraphen um, der in Neo4j gespeichert wird, mit der Kraft großer Sprachmodelle (LLMs) und des LangChain-Rahmens.

Diese Anwendung lässt Sie Dateien aus verschiedenen Quellen hochladen (lokaler Rechner, GCS, S3-Eimer oder Webquellen), Ihr bevorzugtes LLM-Modell wählen und einen Wissensgraphen erzeugen.

Möchten Sie **öffnen und sofort nutzen**? Hier gibt es eine plattformübergreifende Ein-Klick-Desktop-App: doppelklicken Sie zum Start, und sie hebt automatisch das eingebaute Backend und lädt die Oberfläche. Die Laufzeit ist **vollständig mitgeliefert, und der erste Start braucht kein Netz**. Die Oberfläche ist **standardmäßig auf Chinesisch** (oben rechts können Sie auf English wechseln) und enthält eine Leiste „**Systemeinstellungen**“, in der Sie in der Oberfläche große Modelle (einschließlich OpenAI-kompatibler / benutzerdefinierter wie **DeepSeek**, Kimi, Zhipu und andere) und Systemoptionen konfigurieren können.

- Direkter Download (Windows / Linux / macOS): <https://github.com/gatesenman/llm-graph-builder/releases> (no release published yet; build via [`desktop/README.md`](desktop/README.md))
- Erstellungsmethode, Prinzipien des Offline-Laufs und Hinweise zu den Systemeinstellungen: [`desktop/README.md`](desktop/README.md)

> Die Desktop-App enthält keine Neo4j-Datenbank. Nach dem Start tragen Sie in dem Dialog „Mit Neo4j verbinden“ eine lokale oder [Neo4j Aura](https://console.neo4j.io/)-(kostenlose Stufe)-Instanz ein.

## Screenshots

![Graph aller Dateien](docs/frontend/images/AllFilesGraph.jpg)

*Graph aller Dateien*

![Chatbot-Modal](docs/frontend/images/ChatBotModalView.jpg)

*Chatbot-Modal*

![Verbindungsdialog](docs/frontend/images/ConnectionModal.jpg)

*Verbindungsdialog*

![Dunkler Modus](docs/frontend/images/DarkMode.jpg)

*Dunkler Modus*

![AuraDB-Verbindung](docs/frontend/images/AuraDBConnection.jpg)

*AuraDB-Verbindung*

## Voraussetzungen

- Neo4j-Datenbank **5.23 oder neuer** mit installiertem APOC.
  - Neo4j 5.23 ist erforderlich, weil das Backend die Cypher-Syntax für Variablenbereich-Unterabfragen (`CALL (variable) { ... }`) verwendet, die von früheren Neo4j-5.x-Versionen wie 5.20 nicht unterstützt wird.
  - **Neo4j-Aura**-Datenbanken (einschließlich der kostenlosen Stufe) werden unterstützt.
  - Bei **Neo4j Desktop** müssen Sie Backend und Front-End getrennt bereitstellen (docker-compose wird nicht unterstützt).

---

## Installation

[English](README.md) · [简体中文](README.zh-CN.md)

Wandeln Sie unstrukturierte Daten (PDFs, DOCs, TXTs, YouTube-Videos, Webseiten usw.) in einen strukturierten Wissensgraphen um, der in Neo4j gespeichert wird, mit der Kraft großer Sprachmodelle (LLMs) und des LangChain-Rahmens.

Diese Anwendung lässt Sie Dateien aus verschiedenen Quellen hochladen (lokaler Rechner, GCS, S3-Eimer oder Webquellen), Ihr bevorzugtes LLM-Modell wählen und einen Wissensgraphen erzeugen.

## Verwendung

- Überwachen und verfolgen Sie leicht den LLM-Token-Verbrauch jedes Benutzers und jeder Datenbankverbindung.
- Aktivieren Sie diese Funktion, indem Sie die Umgebungsvariable `TRACK_USER_USAGE` in der Backend-Konfiguration auf `true` setzen.
- Sehen Sie Ihren täglichen und monatlichen Tokenverbrauch und die Grenzen, um den Gebrauch zu steuern und Überschreitungen zu vermeiden.
- Sie können Ihre verbleibenden Tokengrenzen jederzeit über den bereitgestellten API-Endpunkt prüfen.

## Konfiguration

Die vollständige Liste steht in der [ENV-Tabelle des englischen README](README.md#env) sowie in `backend/example.env` und `frontend/example.env`. Häufige Einträge:

| Variable | Wo | Hinweise |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | Backend | Vorgeladene Neo4j-Verbindung, der Anmeldedialog wird übersprungen |
| `OPENAI_API_KEY` | Backend | OpenAI-Modelle verwenden |
| `DIFFBOT_API_KEY` | Backend | Diffbot-Entitäts- und Beziehungsextraktion |
| `LLM_MODEL_CONFIG_<Modellname>` | Backend | Konfiguration je Modell, zum Beispiel `LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`, `EMBEDDING_MODEL`, `EMBEDDING_PROVIDER` | Backend | Nutzungsverfolgung und Einbettungsmodelle |
| `YOUTUBE_TRANSCRIPT_PROXY` | Backend | Proxy, der zum Abrufen von YouTube-Untertiteln nötig ist |
| `VITE_BACKEND_API_URL` | Front-End | Backend-Adresse, Standard `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | Front-End | Im Aufklappmenü verfügbare Modelle |
| `VITE_REACT_APP_SOURCES` | Front-End | Aktivierte Datenquellen |
| `VITE_CHAT_MODES` | Front-End | Aktivierte Chatmodi |
| `VITE_SKIP_AUTH`, `VITE_AUTH0_CLIENT_ID`, `VITE_AUTH0_DOMAIN` | Front-End | Anmeldeauthentifizierung |

## Technik

- Backend: Python 3.12, FastAPI (backend/score.py, Start mit uvicorn), LangChain, Neo4j
- Front-End: React + TypeScript + Vite, Neo4j-Needle-Gestaltungssystem (@neo4j-ndl/react)
- Desktop-Ausgabe: Electron (desktop/), mit einer offline eingebauten Backend-Laufzeit
- Bereitstellung: Docker / docker-compose, Google Cloud Run

## Dokumentation

- [Lizenzdatei](LICENSE)

## Mitwirken

Issues und Pull Requests sind willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Falls [SECURITY.md](SECURITY.md) vorhanden ist, melden Sie Sicherheitsprobleme vertraulich gemäß dieser Datei, und halten Sie sich beim Mitwirken an [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Lizenz

Dieses Projekt steht unter der Apache-2.0-Lizenz. Details stehen in der Datei [LICENSE](LICENSE).

## 版本检查与更新

- **当前版本**：见本仓库 `package.json` / `VERSION` / 应用关于对话框中的版本号。
- **检查最新版**：打开 [GitHub Releases](https://github.com/gatesenman/llm-graph-builder/releases/latest)，或在桌面应用中使用 **帮助 → 检查更新…**（若提供）。
- **在线更新**：桌面安装版可从关于/帮助入口下载最新 Release 安装包并打开安装；库与 CLI 请使用对应包管理器或 `git pull` 后按文档重新安装。
- **命令行检查（可选）**：

```bash
curl -s https://api.github.com/repos/gatesenman/llm-graph-builder/releases/latest | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tag_name'), d.get('html_url'))"
```

## 版权说明

Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）

