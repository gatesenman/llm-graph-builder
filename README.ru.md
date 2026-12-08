# Knowledge Graph Builder

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский**

Приложение, которое строит графы знаний из документов для визуализации и вопросов-ответов

Преобразуйте неструктурированные данные (PDF, DOC, TXT, видео YouTube, веб-страницы и т. д.) в структурированный граф знаний, хранящийся в Neo4j, с помощью больших языковых моделей (LLM) и каркаса LangChain.

Это приложение позволяет загружать файлы из разных источников (локальная машина, GCS, корзина S3 или веб), выбирать предпочтительную модель LLM и строить граф знаний.

Хотите **открыть и сразу пользоваться**? Здесь есть одноклавишное кроссплатформенное настольное приложение: дважды щёлкните для запуска, и оно автоматически поднимет встроенный сервер и загрузит интерфейс. Среда выполнения **полностью входит в поставку, и первый запуск не требует сети**. Интерфейс **по умолчанию на китайском** (в правом верхнем углу можно переключить на English) и включает панель «**Системные настройки**», где в интерфейсе можно настроить большие модели (включая совместимые с OpenAI / пользовательские, например **DeepSeek**, Kimi, Zhipu и другие) и системные параметры.

- Прямая загрузка (Windows / Linux / macOS): <https://github.com/gatesenman/llm-graph-builder/releases> (no release published yet; build via [`desktop/README.md`](desktop/README.md))
- Способ сборки, принципы офлайн-работы и описание системных настроек: [`desktop/README.md`](desktop/README.md)

> В настольное приложение база Neo4j не входит. После запуска в диалоге «Подключиться к Neo4j» укажите локальный экземпляр или [Neo4j Aura](https://console.neo4j.io/) (бесплатный уровень).

## Снимки экрана

![Граф всех файлов](docs/frontend/images/AllFilesGraph.jpg)

*Граф всех файлов*

![Модальное окно чат-бота](docs/frontend/images/ChatBotModalView.jpg)

*Модальное окно чат-бота*

![Диалог подключения](docs/frontend/images/ConnectionModal.jpg)

*Диалог подключения*

![Тёмная тема](docs/frontend/images/DarkMode.jpg)

*Тёмная тема*

![Подключение AuraDB](docs/frontend/images/AuraDBConnection.jpg)

*Подключение AuraDB*

## Требования

- База данных Neo4j **5.23 или новее** с установленным APOC.
  - Требуется Neo4j 5.23, потому что сервер использует синтаксис подзапроса Cypher с областью переменной (`CALL (variable) { ... }`), который не поддерживается более ранними выпусками Neo4j 5.x, например 5.20.
  - Базы данных **Neo4j Aura** (включая бесплатный уровень) поддерживаются.
  - Если вы используете **Neo4j Desktop**, сервер и интерфейс нужно разворачивать отдельно (docker-compose не поддерживается).

---

## Установка

[English](README.md) · [简体中文](README.zh-CN.md)

Преобразуйте неструктурированные данные (PDF, DOC, TXT, видео YouTube, веб-страницы и т. д.) в структурированный граф знаний, хранящийся в Neo4j, с помощью больших языковых моделей (LLM) и каркаса LangChain.

Это приложение позволяет загружать файлы из разных источников (локальная машина, GCS, корзина S3 или веб), выбирать предпочтительную модель LLM и строить граф знаний.

## Использование

- Легко отслеживайте использование токенов LLM для каждого пользователя и подключения к базе данных.
- Включите эту функцию, задав переменную окружения `TRACK_USER_USAGE` в значение `true` в конфигурации сервера.
- Смотрите дневное и месячное потребление токенов и лимиты, чтобы управлять использованием и избегать превышений.
- Остаток лимитов токенов можно в любой момент проверить через предоставленную конечную точку API.

## Конфигурация

Полный список см. в [таблице ENV английского README](README.md#env), а также в `backend/example.env` и `frontend/example.env`. Часто используемые пункты:

| Переменная | Где | Пояснение |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | Сервер | Предзаполненное подключение Neo4j, диалог входа пропускается |
| `OPENAI_API_KEY` | Сервер | Использовать модели OpenAI |
| `DIFFBOT_API_KEY` | Сервер | Извлечение сущностей и связей Diffbot |
| `LLM_MODEL_CONFIG_<имя модели>` | Сервер | Конфигурация каждой модели, например `LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`, `EMBEDDING_MODEL`, `EMBEDDING_PROVIDER` | Сервер | Учёт использования и модели эмбеддингов |
| `YOUTUBE_TRANSCRIPT_PROXY` | Сервер | Прокси, нужный для получения субтитров YouTube |
| `VITE_BACKEND_API_URL` | Интерфейс | Адрес сервера, по умолчанию `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | Интерфейс | Модели, доступные в выпадающем списке |
| `VITE_REACT_APP_SOURCES` | Интерфейс | Включённые источники данных |
| `VITE_CHAT_MODES` | Интерфейс | Включённые режимы чата |
| `VITE_SKIP_AUTH`, `VITE_AUTH0_CLIENT_ID`, `VITE_AUTH0_DOMAIN` | Интерфейс | Аутентификация входа |

## Технологии

- Сервер: Python 3.12, FastAPI (backend/score.py, запуск через uvicorn), LangChain, Neo4j
- Интерфейс: React + TypeScript + Vite, система оформления Neo4j Needle (@neo4j-ndl/react)
- Настольная редакция: Electron (desktop/), со встроенной офлайн-средой сервера
- Развёртывание: Docker / docker-compose, Google Cloud Run

## Документация

- [Файл лицензии](LICENSE)

## Участие

Приветствуются обращения и запросы на слияние. См. [CONTRIBUTING.md](CONTRIBUTING.md). Если есть [SECURITY.md](SECURITY.md), сообщайте о проблемах безопасности конфиденциально по описанной там процедуре и соблюдайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Лицензия

Этот проект распространяется по лицензии Apache-2.0. Подробности см. в файле [LICENSE](LICENSE).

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

