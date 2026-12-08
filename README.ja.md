# Knowledge Graph Builder

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

文書から知識グラフを作り、可視化と質疑応答に使うアプリ

非構造化データ（PDF、DOC、TXT、YouTube 動画、ウェブページなど）を、大規模言語モデル（LLM）と LangChain フレームワークの力で、Neo4j に保存される構造化ナレッジグラフへ変換します。

このアプリケーションでは、さまざまな出所（ローカルマシン、GCS、S3 バケット、またはウェブ）からファイルをアップロードし、好みの LLM モデルを選び、ナレッジグラフを生成できます。

**開いてすぐ使いたい**ですか？クロスプラットフォームのワンクリックデスクトップアプリがあります。ダブルクリックで起動すると、組み込みバックエンドを自動で立ち上げ、画面を読み込みます。実行環境は**すべて同梱され、初回起動にネットは不要**です。画面は**既定で中国語**（右上で English に切り替え可能）で、組み込みの「**システム設定**」パネルから、大規模モデル（**DeepSeek**、Kimi、智譜などの OpenAI 互換 / カスタムを含む）とシステムオプションを直接構成できます。

- 直接ダウンロード（Windows / Linux / macOS）：<https://github.com/gatesenman/llm-graph-builder/releases> (no release published yet; build via [`desktop/README.md`](desktop/README.md))
- 構築方法、オフライン実行の原理、システム設定の説明：[`desktop/README.md`](desktop/README.md)

> デスクトップアプリに Neo4j データベースは同梱されていません。起動後、「Neo4j に接続」ダイアログに、ローカルまたは [Neo4j Aura](https://console.neo4j.io/)（無料版）のインスタンスを入れてください。

## スクリーンショット

![全ファイルのグラフ](docs/frontend/images/AllFilesGraph.jpg)

*全ファイルのグラフ*

![チャットボットのモーダル](docs/frontend/images/ChatBotModalView.jpg)

*チャットボットのモーダル*

![接続ダイアログ](docs/frontend/images/ConnectionModal.jpg)

*接続ダイアログ*

![ダークモード](docs/frontend/images/DarkMode.jpg)

*ダークモード*

![AuraDB 接続](docs/frontend/images/AuraDBConnection.jpg)

*AuraDB 接続*

## 動作環境

- APOC がインストールされた Neo4j Database **5.23 以降**。
  - バックエンドが Cypher の変数スコープ副照会構文（`CALL (variable) { ... }`）を使うため Neo4j 5.23 が必要です。これは 5.20 など、それより前の Neo4j 5.x ではサポートされません。
  - **Neo4j Aura** データベース（無料枠を含む）はサポートされます。
  - **Neo4j Desktop** を使う場合は、バックエンドとフロントエンドを別々に配備する必要があります（docker-compose はサポートされません）。

---

## インストール

[English](README.md) · [简体中文](README.zh-CN.md)

非構造化データ（PDF、DOC、TXT、YouTube 動画、ウェブページなど）を、大規模言語モデル（LLM）と LangChain フレームワークの力で、Neo4j に保存される構造化ナレッジグラフへ変換します。

このアプリケーションでは、さまざまな出所（ローカルマシン、GCS、S3 バケット、またはウェブ）からファイルをアップロードし、好みの LLM モデルを選び、ナレッジグラフを生成できます。

## 使い方

- 各ユーザーとデータベース接続の LLM トークン使用量を簡単に監視・追跡できます。
- バックエンド設定で環境変数 `TRACK_USER_USAGE` を `true` にすると、この機能が有効になります。
- 日次と月次のトークン消費と上限を表示し、使用量の管理と超過の回避に役立ちます。
- 用意された API エンドポイントで、残りのトークン上限をいつでも確認できます。

## 設定

完全な一覧は [英語 README の ENV 表](README.md#env)、および `backend/example.env`、`frontend/example.env` を参照してください。よく使う項目：

| 変数 | 場所 | 説明 |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | バックエンド | Neo4j 接続を事前設定し、ログインダイアログを飛ばす |
| `OPENAI_API_KEY` | バックエンド | OpenAI モデルを使う |
| `DIFFBOT_API_KEY` | バックエンド | Diffbot の実体と関係の抽出 |
| `LLM_MODEL_CONFIG_<モデル名>` | バックエンド | 各モデルの設定。例：`LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`、`EMBEDDING_MODEL`、`EMBEDDING_PROVIDER` | バックエンド | 使用量の追跡と埋め込みモデル |
| `YOUTUBE_TRANSCRIPT_PROXY` | バックエンド | YouTube 字幕の取得に必要なプロキシ |
| `VITE_BACKEND_API_URL` | フロントエンド | バックエンドアドレス。既定は `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | フロントエンド | ドロップダウンで選べるモデル |
| `VITE_REACT_APP_SOURCES` | フロントエンド | 有効なデータ出所 |
| `VITE_CHAT_MODES` | フロントエンド | 有効な会話モード |
| `VITE_SKIP_AUTH`、`VITE_AUTH0_CLIENT_ID`、`VITE_AUTH0_DOMAIN` | フロントエンド | ログイン認証 |

## 技術スタック

- バックエンド：Python 3.12、FastAPI（backend/score.py、uvicorn で起動）、LangChain、Neo4j
- フロントエンド：React + TypeScript + Vite、Neo4j Needle デザインシステム（@neo4j-ndl/react）
- デスクトップ版：Electron（desktop/）。オフラインで組み込みのバックエンドランタイム
- 配備：Docker / docker-compose、Google Cloud Run

## 関連ドキュメント

- [ライセンスファイル](LICENSE)

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このプロジェクトは Apache-2.0 ライセンスです。詳細は [LICENSE](LICENSE) を参照してください。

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

