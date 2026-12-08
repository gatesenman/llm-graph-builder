# 知識圖譜構建器（Knowledge Graph Builder）

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

從文檔構建知識圖譜的應用（抽取、可視化與問答）

[English](README.md) · **簡體中文**

藉助大語言模型（LLM）和 LangChain 框架，把非結構化資料（PDF、DOC、TXT、YouTube 影片、網頁等）轉換爲存儲在 Neo4j 中的結構化知識圖譜。

你可以從多種來源（本地、GCS、S3 存儲桶或網頁）上傳文件，選擇偏好的 LLM 模型，然後生成知識圖譜。

想要**點開即用**？這裡提供跨平臺的一鍵桌面應用：雙擊啓動即自動拉起內建後端並載入介面，運行環境**全部內建、首次啓動無需聯網**，介面**預設中文**（右上角可切 English），並內建「**系統設定**」面板，可在介面裏直接配置大模型（含 OpenAI 相容 / 自定義，如 **DeepSeek**、Kimi、智譜等）與系統選項。

- 直接下載（Windows / Linux / macOS）：<https://github.com/gatesenman/llm-graph-builder/releases>（目前尚未發布版本，可按 `desktop/README.md` 自行構建）
- 構建方式、離線運行原理與系統設定說明：[`desktop/README.md`](desktop/README.md)

> 桌面應用未內建 Neo4j 資料庫，啓動後在「連接到 Neo4j」對話框填入本地或 [Neo4j Aura](https://console.neo4j.io/)（免費版）實例即可。

以下截圖來自前端開發伺服器（`cd frontend && yarn && yarn run dev`），用無頭 Chromium 拍攝；未啓動後端、未連接 Neo4j，因此文件列表爲空：

| 主介面（中文） | 連接到 Neo4j |
| --- | --- |

- **Python 3.12 或更高版本**（本地 / 前後端分離部署後端時需要）
- Neo4j 資料庫 **5.23 或更高版本**，並安裝 APOC。
- 需要 Neo4j 5.23，因爲後端使用了變量作用域子查詢語法（`CALL (variable) { ... }`），5.20 等更早的 5.x 版本不支持。
- 支持 **Neo4j Aura**（含免費版）。
- 使用 **Neo4j Desktop** 時需要分別部署後端和前端（不支持 docker-compose）。

## 介面截圖

![全部文件圖譜](docs/frontend/images/AllFilesGraph.jpg)

*全部文件圖譜*

![聊天機器人對話框](docs/frontend/images/ChatBotModalView.jpg)

*聊天機器人對話框*

![連接對話框](docs/frontend/images/ConnectionModal.jpg)

*連接對話框*

![深色模式](docs/frontend/images/DarkMode.jpg)

*深色模式*

![AuraDB 連接](docs/frontend/images/AuraDBConnection.jpg)

*AuraDB 連接*

## 執行環境

- **後端**：Python 3.12、FastAPI（`backend/score.py`，`uvicorn` 啓動）、LangChain、Neo4j
- **前端**：React + TypeScript + Vite、Neo4j Needle 設計系統（`@neo4j-ndl/react`）
- **桌面版**：Electron（`desktop/`），離線內建後端運行時
- **部署**：Docker / docker-compose、Google Cloud Run

## 安裝

[English](README.md) · **簡體中文**

藉助大語言模型（LLM）和 LangChain 框架，把非結構化資料（PDF、DOC、TXT、YouTube 影片、網頁等）轉換爲存儲在 Neo4j 中的結構化知識圖譜。

你可以從多種來源（本地、GCS、S3 存儲桶或網頁）上傳文件，選擇偏好的 LLM 模型，然後生成知識圖譜。

## 使用說明

1. 連接 Neo4j 實例（AURA DS 或 AURA DB）：可以通過後端環境變量傳入 URI 和密碼、在登入對話框中填寫，或拖入 Neo4j 憑據文件。
2. 「Neo4j 連接」標籤下用不同圖標區分：AURA DB 顯示資料庫圖標，AURA DS 顯示分子圖標。
3. 從非結構化資料來源列表中選擇來源。
4. 如有需要，在下拉框中切換用於生成圖譜的 LLM。
5. 可選：在實體圖譜抽取設定中定義 schema（節點和關係標籤）。
6. 選擇多個文件後點擊「生成圖譜」；不選擇時，所有「New」狀態的文件都會被處理。
7. 在列表中用「View」查看單個文件的圖譜，或選擇一個或多個文件後點擊「預覽圖譜」。
8. 向聊天機器人提問已處理完成的資料，並查看 LLM 生成答案的詳細資訊。

## 設定

完整列表見 [英文 README 的 ENV 表格](README.md#env) 以及 `backend/example.env`、`frontend/example.env`。常用項：

| 變量 | 位置 | 說明 |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | 後端 | 預置 Neo4j 連接，跳過登入對話框 |
| `OPENAI_API_KEY` | 後端 | 使用 OpenAI 模型 |
| `DIFFBOT_API_KEY` | 後端 | Diffbot 實體與關係抽取 |
| `LLM_MODEL_CONFIG_<模型名>` | 後端 | 各模型配置，例如 `LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`、`EMBEDDING_MODEL`、`EMBEDDING_PROVIDER` | 後端 | 用量追蹤與嵌入模型 |
| `YOUTUBE_TRANSCRIPT_PROXY` | 後端 | 獲取 YouTube 字幕所需代理 |
| `VITE_BACKEND_API_URL` | 前端 | 後端地址，預設 `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | 前端 | 下拉框中可選的模型 |
| `VITE_REACT_APP_SOURCES` | 前端 | 啓用的資料來源 |
| `VITE_CHAT_MODES` | 前端 | 啓用的對話模式 |
| `VITE_SKIP_AUTH`、`VITE_AUTH0_CLIENT_ID`、`VITE_AUTH0_DOMAIN` | 前端 | 登入認證 |

## 技術棧

- 後端：Python 3.12、FastAPI（backend/score.py，uvicorn 啓動）、LangChain、Neo4j
- 前端：React + TypeScript + Vite、Neo4j Needle 設計系統（@neo4j-ndl/react）
- 桌面版：Electron（desktop/），離線內建後端運行時
- 部署：Docker / docker-compose、Google Cloud Run

## 相關文件

- [許可證文件](LICENSE)

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/llm-graph-builder/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 Apache-2.0 授權條款。詳見 [LICENSE](LICENSE) 檔案。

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

