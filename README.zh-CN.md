# 知识图谱构建器（Knowledge Graph Builder）

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

从文档构建知识图谱的应用（抽取、可视化与问答）

[English](README.md) · **简体中文**

借助大语言模型（LLM）和 LangChain 框架，把非结构化数据（PDF、DOC、TXT、YouTube 视频、网页等）转换为存储在 Neo4j 中的结构化知识图谱。

你可以从多种来源（本地、GCS、S3 存储桶或网页）上传文件，选择偏好的 LLM 模型，然后生成知识图谱。

想要**点开即用**？这里提供跨平台的一键桌面应用：双击启动即自动拉起内置后端并加载界面，运行环境**全部内置、首次启动无需联网**，界面**默认中文**（右上角可切 English），并内置「**系统设置**」面板，可在界面里直接配置大模型（含 OpenAI 兼容 / 自定义，如 **DeepSeek**、Kimi、智谱等）与系统选项。

- 直接下载（Windows / Linux / macOS）：<https://github.com/gatesenman/llm-graph-builder/releases>（目前尚未发布版本，可按 `desktop/README.md` 自行构建）
- 构建方式、离线运行原理与系统设置说明：[`desktop/README.md`](desktop/README.md)

> 桌面应用未内置 Neo4j 数据库，启动后在「连接到 Neo4j」对话框填入本地或 [Neo4j Aura](https://console.neo4j.io/)（免费版）实例即可。

以下截图来自前端开发服务器（`cd frontend && yarn && yarn run dev`），用无头 Chromium 拍摄；未启动后端、未连接 Neo4j，因此文件列表为空：

| 主界面（中文） | 连接到 Neo4j |
| --- | --- |

- **Python 3.12 或更高版本**（本地 / 前后端分离部署后端时需要）
- Neo4j 数据库 **5.23 或更高版本**，并安装 APOC。
- 需要 Neo4j 5.23，因为后端使用了变量作用域子查询语法（`CALL (variable) { ... }`），5.20 等更早的 5.x 版本不支持。
- 支持 **Neo4j Aura**（含免费版）。
- 使用 **Neo4j Desktop** 时需要分别部署后端和前端（不支持 docker-compose）。

## 界面截图

![全部文件图谱](docs/frontend/images/AllFilesGraph.jpg)

*全部文件图谱*

![聊天机器人对话框](docs/frontend/images/ChatBotModalView.jpg)

*聊天机器人对话框*

![连接对话框](docs/frontend/images/ConnectionModal.jpg)

*连接对话框*

![深色模式](docs/frontend/images/DarkMode.jpg)

*深色模式*

![AuraDB 连接](docs/frontend/images/AuraDBConnection.jpg)

*AuraDB 连接*

## 运行环境

- **后端**：Python 3.12、FastAPI（`backend/score.py`，`uvicorn` 启动）、LangChain、Neo4j
- **前端**：React + TypeScript + Vite、Neo4j Needle 设计系统（`@neo4j-ndl/react`）
- **桌面版**：Electron（`desktop/`），离线内置后端运行时
- **部署**：Docker / docker-compose、Google Cloud Run

## 安装

[English](README.md) · **简体中文**

借助大语言模型（LLM）和 LangChain 框架，把非结构化数据（PDF、DOC、TXT、YouTube 视频、网页等）转换为存储在 Neo4j 中的结构化知识图谱。

你可以从多种来源（本地、GCS、S3 存储桶或网页）上传文件，选择偏好的 LLM 模型，然后生成知识图谱。

## 使用说明

1. 连接 Neo4j 实例（AURA DS 或 AURA DB）：可以通过后端环境变量传入 URI 和密码、在登录对话框中填写，或拖入 Neo4j 凭据文件。
2. 「Neo4j 连接」标签下用不同图标区分：AURA DB 显示数据库图标，AURA DS 显示分子图标。
3. 从非结构化数据来源列表中选择来源。
4. 如有需要，在下拉框中切换用于生成图谱的 LLM。
5. 可选：在实体图谱抽取设置中定义 schema（节点和关系标签）。
6. 选择多个文件后点击「生成图谱」；不选择时，所有「New」状态的文件都会被处理。
7. 在列表中用「View」查看单个文件的图谱，或选择一个或多个文件后点击「预览图谱」。
8. 向聊天机器人提问已处理完成的数据，并查看 LLM 生成答案的详细信息。

## 配置

完整列表见 [英文 README 的 ENV 表格](README.md#env) 以及 `backend/example.env`、`frontend/example.env`。常用项：

| 变量 | 位置 | 说明 |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | 后端 | 预置 Neo4j 连接，跳过登录对话框 |
| `OPENAI_API_KEY` | 后端 | 使用 OpenAI 模型 |
| `DIFFBOT_API_KEY` | 后端 | Diffbot 实体与关系抽取 |
| `LLM_MODEL_CONFIG_<模型名>` | 后端 | 各模型配置，例如 `LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`、`EMBEDDING_MODEL`、`EMBEDDING_PROVIDER` | 后端 | 用量追踪与嵌入模型 |
| `YOUTUBE_TRANSCRIPT_PROXY` | 后端 | 获取 YouTube 字幕所需代理 |
| `VITE_BACKEND_API_URL` | 前端 | 后端地址，默认 `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | 前端 | 下拉框中可选的模型 |
| `VITE_REACT_APP_SOURCES` | 前端 | 启用的数据来源 |
| `VITE_CHAT_MODES` | 前端 | 启用的对话模式 |
| `VITE_SKIP_AUTH`、`VITE_AUTH0_CLIENT_ID`、`VITE_AUTH0_DOMAIN` | 前端 | 登录认证 |

## 技术栈

- 后端：Python 3.12、FastAPI（backend/score.py，uvicorn 启动）、LangChain、Neo4j
- 前端：React + TypeScript + Vite、Neo4j Needle 设计系统（@neo4j-ndl/react）
- 桌面版：Electron（desktop/），离线内置后端运行时
- 部署：Docker / docker-compose、Google Cloud Run

## 相关文档

- [许可证文件](LICENSE)

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/llm-graph-builder/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 Apache-2.0 许可证。详见 [LICENSE](LICENSE) 文件。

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

