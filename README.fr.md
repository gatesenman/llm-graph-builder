# Knowledge Graph Builder

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Application qui construit des graphes de connaissances à partir de documents pour la visualisation et les questions-réponses

Transformez des données non structurées (PDF, DOC, TXT, vidéos YouTube, pages web, etc.) en un graphe de connaissances structuré stocké dans Neo4j, grâce aux grands modèles de langage (LLM) et au cadre LangChain.

Cette application vous permet de téléverser des fichiers depuis diverses sources (machine locale, GCS, seau S3 ou sources web), de choisir votre modèle LLM préféré et de générer un graphe de connaissances.

Vous voulez **l'ouvrir et l'utiliser tout de suite** ? Une application de bureau multiplateforme en un clic est fournie ici : double-cliquez pour démarrer, elle lance automatiquement le serveur inclus et charge l'interface. L'environnement d'exécution est **entièrement inclus, et le premier démarrage n'a pas besoin de réseau**. L'interface est **en chinois par défaut** (vous pouvez passer à English en haut à droite) et comprend un panneau « **Réglages système** » où vous pouvez configurer dans l'interface de grands modèles (y compris compatibles OpenAI / personnalisés, comme **DeepSeek**, Kimi, Zhipu et d'autres) et des options système.

- Téléchargement direct (Windows / Linux / macOS) : <https://github.com/gatesenman/llm-graph-builder/releases> (no release published yet; build via [`desktop/README.md`](desktop/README.md))
- Méthode de construction, principes d'exécution hors ligne et notes des réglages système : [`desktop/README.md`](desktop/README.md)

> L'application de bureau n'inclut pas de base de données Neo4j. Après le démarrage, renseignez une instance locale ou [Neo4j Aura](https://console.neo4j.io/) (offre gratuite) dans le dialogue « Se connecter à Neo4j ».

## Captures d'écran

![Graphe de tous les fichiers](docs/frontend/images/AllFilesGraph.jpg)

*Graphe de tous les fichiers*

![Fenêtre modale du chatbot](docs/frontend/images/ChatBotModalView.jpg)

*Fenêtre modale du chatbot*

![Boîte de dialogue de connexion](docs/frontend/images/ConnectionModal.jpg)

*Boîte de dialogue de connexion*

![Mode sombre](docs/frontend/images/DarkMode.jpg)

*Mode sombre*

![Connexion AuraDB](docs/frontend/images/AuraDBConnection.jpg)

*Connexion AuraDB*

## Prérequis

- Base de données Neo4j **5.23 ou plus récente** avec APOC installé.
  - Neo4j 5.23 est requis parce que le serveur utilise la syntaxe de sous-requête à portée de variable de Cypher (`CALL (variable) { ... }`), non prise en charge par les versions antérieures de Neo4j 5.x telles que 5.20.
  - Les bases de données **Neo4j Aura** (y compris l'offre gratuite) sont prises en charge.
  - Si vous utilisez **Neo4j Desktop**, vous devrez déployer le serveur et le front-end séparément (docker-compose n'est pas pris en charge).

---

## Installation

[English](README.md) · [简体中文](README.zh-CN.md)

Transformez des données non structurées (PDF, DOC, TXT, vidéos YouTube, pages web, etc.) en un graphe de connaissances structuré stocké dans Neo4j, grâce aux grands modèles de langage (LLM) et au cadre LangChain.

Cette application vous permet de téléverser des fichiers depuis diverses sources (machine locale, GCS, seau S3 ou sources web), de choisir votre modèle LLM préféré et de générer un graphe de connaissances.

## Utilisation

- Surveillez et suivez facilement l'usage de jetons LLM de chaque utilisateur et connexion de base de données.
- Activez cette fonction en réglant la variable d'environnement `TRACK_USER_USAGE` sur `true` dans la configuration du serveur.
- Consultez votre consommation et vos plafonds de jetons quotidiens et mensuels, pour gérer l'usage et éviter les dépassements.
- Vous pouvez vérifier vos plafonds de jetons restants à tout moment via le point d'API fourni.

## Configuration

Voir la liste complète dans le [tableau ENV du README anglais](README.md#env) ainsi que `backend/example.env` et `frontend/example.env`. Éléments courants :

| Variable | Où | Notes |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | Serveur | Connexion Neo4j préremplie, le dialogue de connexion est sauté |
| `OPENAI_API_KEY` | Serveur | Utiliser des modèles OpenAI |
| `DIFFBOT_API_KEY` | Serveur | Extraction d'entités et de relations Diffbot |
| `LLM_MODEL_CONFIG_<nom du modèle>` | Serveur | Configuration par modèle, par exemple `LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`, `EMBEDDING_MODEL`, `EMBEDDING_PROVIDER` | Serveur | Suivi de l'usage et modèles d'embedding |
| `YOUTUBE_TRANSCRIPT_PROXY` | Serveur | Proxy requis pour obtenir les sous-titres YouTube |
| `VITE_BACKEND_API_URL` | Front-end | Adresse du serveur, par défaut `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | Front-end | Modèles disponibles dans le menu déroulant |
| `VITE_REACT_APP_SOURCES` | Front-end | Sources de données activées |
| `VITE_CHAT_MODES` | Front-end | Modes de discussion activés |
| `VITE_SKIP_AUTH`, `VITE_AUTH0_CLIENT_ID`, `VITE_AUTH0_DOMAIN` | Front-end | Authentification de connexion |

## Pile technique

- Serveur : Python 3.12, FastAPI (backend/score.py, démarrage avec uvicorn), LangChain, Neo4j
- Front-end : React + TypeScript + Vite, système de conception Neo4j Needle (@neo4j-ndl/react)
- Édition de bureau : Electron (desktop/), avec un runtime serveur intégré hors ligne
- Déploiement : Docker / docker-compose, Google Cloud Run

## Documentation

- [Fichier de licence](LICENSE)

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce projet est placé sous licence Apache-2.0. Voir le fichier [LICENSE](LICENSE) pour les détails.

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

