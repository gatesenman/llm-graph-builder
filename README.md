# Knowledge Graph Builder

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

App that builds knowledge graphs from documents for visualization and Q&A

Transform unstructured data (PDFs, DOCs, TXTs, YouTube videos, web pages, etc.) into a structured Knowledge Graph stored in Neo4j using the power of Large Language Models (LLMs) and the LangChain framework.

This application allows you to upload files from various sources (local machine, GCS, S3 bucket, or web sources), choose your preferred LLM model, and generate a Knowledge Graph.

Want to **open it and start using it immediately**? A one-click cross-platform desktop app is provided here: double-click to start, and it automatically brings up the built-in backend and loads the UI. The runtime is **fully bundled, and the first start does not need a network**. The UI **defaults to Chinese** (you can switch to English in the upper right) and includes a **System settings** panel, where you can configure large models in the UI (including OpenAI-compatible / custom ones such as **DeepSeek**, Kimi, Zhipu, and others) and system options.

- Direct download (Windows / Linux / macOS): <https://github.com/gatesenman/llm-graph-builder/releases> (no release published yet; build from source via [`desktop/README.md`](desktop/README.md))
- Build method, offline-run principles, and system-settings notes: [`desktop/README.md`](desktop/README.md)

> The desktop app does not bundle a Neo4j database. After start, fill in a local or [Neo4j Aura](https://console.neo4j.io/) (free tier) instance in the "Connect to Neo4j" dialog.

## Screenshots

![Graph of all files](docs/frontend/images/AllFilesGraph.jpg)

*Graph of all files*

![Chatbot modal](docs/frontend/images/ChatBotModalView.jpg)

*Chatbot modal*

![Connection dialog](docs/frontend/images/ConnectionModal.jpg)

*Connection dialog*

![Dark mode](docs/frontend/images/DarkMode.jpg)

*Dark mode*

![AuraDB connection](docs/frontend/images/AuraDBConnection.jpg)

*AuraDB connection*

## Requirements

- Neo4j Database **5.23 or later** with APOC installed.
  - Neo4j 5.23 is required because the backend uses the Cypher variable-scope subquery syntax (`CALL (variable) { ... }`), which is not supported by earlier Neo4j 5.x releases such as 5.20.
  - **Neo4j Aura** databases (including the free tier) are supported.
  - If using **Neo4j Desktop**, you will need to deploy the backend and frontend separately (docker-compose is not supported).

---

## Installation

[English](README.md) · [简体中文](README.zh-CN.md)

Transform unstructured data (PDFs, DOCs, TXTs, YouTube videos, web pages, etc.) into a structured Knowledge Graph stored in Neo4j using the power of Large Language Models (LLMs) and the LangChain framework.

This application allows you to upload files from various sources (local machine, GCS, S3 bucket, or web sources), choose your preferred LLM model, and generate a Knowledge Graph.

## Usage

- Easily monitor and track your LLM token usage for each user and database connection.
- Enable this feature by setting the `TRACK_USER_USAGE` environment variable to `true` in your backend configuration.
- View your daily and monthly token consumption and limits, helping you manage usage and avoid overages.
- You can check your remaining token limits at any time using the provided API endpoint.

## Configuration

See the complete list in the [ENV table in the English README](README.md#env) and in `backend/example.env` and `frontend/example.env`. Common items:

| Variable | Where | Notes |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | Backend | Prefill the Neo4j connection and skip the login dialog |
| `OPENAI_API_KEY` | Backend | Use OpenAI models |
| `DIFFBOT_API_KEY` | Backend | Diffbot entity and relation extraction |
| `LLM_MODEL_CONFIG_<model name>` | Backend | Per-model config, for example `LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`, `EMBEDDING_MODEL`, `EMBEDDING_PROVIDER` | Backend | Usage tracking and embedding models |
| `YOUTUBE_TRANSCRIPT_PROXY` | Backend | Proxy needed to fetch YouTube captions |
| `VITE_BACKEND_API_URL` | Front end | Backend address, default `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | Front end | Models available in the dropdown |
| `VITE_REACT_APP_SOURCES` | Front end | Enabled data sources |
| `VITE_CHAT_MODES` | Front end | Enabled chat modes |
| `VITE_SKIP_AUTH`, `VITE_AUTH0_CLIENT_ID`, `VITE_AUTH0_DOMAIN` | Front end | Login authentication |

## Tech stack

- Backend: Python 3.12, FastAPI (backend/score.py, started with uvicorn), LangChain, Neo4j
- Front end: React + TypeScript + Vite, Neo4j Needle design system (@neo4j-ndl/react)
- Desktop edition: Electron (desktop/), with a built-in offline backend runtime
- Deployment: Docker / docker-compose, Google Cloud Run

## Documentation

- [License file](LICENSE)

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/llm-graph-builder/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the Apache-2.0 license. See the [LICENSE](LICENSE) file for details.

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

