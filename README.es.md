# Knowledge Graph Builder

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Aplicación que construye grafos de conocimiento a partir de documentos para visualización y preguntas y respuestas

Transforme datos no estructurados (PDF, DOC, TXT, vídeos de YouTube, páginas web, etc.) en un grafo de conocimiento estructurado almacenado en Neo4j, usando la potencia de los grandes modelos de lenguaje (LLM) y el marco LangChain.

Esta aplicación le permite cargar archivos de varias fuentes (máquina local, GCS, cubo S3 o fuentes web), elegir su modelo LLM preferido y generar un grafo de conocimiento.

¿Quiere **abrirlo y usarlo de inmediato**? Aquí hay una aplicación de escritorio transplataforma de un clic: haga doble clic para iniciar y levantará automáticamente el servidor incluido y cargará la interfaz. El entorno de ejecución está **todo incluido, y el primer arranque no necesita red**. La interfaz está **en chino por defecto** (puede cambiar a English en la esquina superior derecha) e incluye un panel de «**Ajustes del sistema**» donde puede configurar en la interfaz grandes modelos (incluidos compatibles con OpenAI / personalizados, como **DeepSeek**, Kimi, Zhipu y otros) y opciones del sistema.

- Descarga directa (Windows / Linux / macOS): <https://github.com/gatesenman/llm-graph-builder/releases> (no release published yet; build via [`desktop/README.md`](desktop/README.md))
- Método de compilación, principios de ejecución sin conexión y notas de ajustes del sistema: [`desktop/README.md`](desktop/README.md)

> La aplicación de escritorio no incluye una base de datos Neo4j. Tras el arranque, rellene una instancia local o de [Neo4j Aura](https://console.neo4j.io/) (nivel gratuito) en el diálogo «Conectar a Neo4j».

## Capturas de pantalla

![Grafo de todos los archivos](docs/frontend/images/AllFilesGraph.jpg)

*Grafo de todos los archivos*

![Cuadro modal del chatbot](docs/frontend/images/ChatBotModalView.jpg)

*Cuadro modal del chatbot*

![Cuadro de conexión](docs/frontend/images/ConnectionModal.jpg)

*Cuadro de conexión*

![Modo oscuro](docs/frontend/images/DarkMode.jpg)

*Modo oscuro*

![Conexión AuraDB](docs/frontend/images/AuraDBConnection.jpg)

*Conexión AuraDB*

## Requisitos

- Base de datos Neo4j **5.23 o posterior** con APOC instalado.
  - Se requiere Neo4j 5.23 porque el servidor usa la sintaxis de subconsulta de ámbito de variable de Cypher (`CALL (variable) { ... }`), que no es compatible con versiones anteriores de Neo4j 5.x como 5.20.
  - Se admiten bases de datos **Neo4j Aura** (incluido el nivel gratuito).
  - Si usa **Neo4j Desktop**, deberá desplegar el servidor y el front-end por separado (docker-compose no es compatible).

---

## Instalación

[English](README.md) · [简体中文](README.zh-CN.md)

Transforme datos no estructurados (PDF, DOC, TXT, vídeos de YouTube, páginas web, etc.) en un grafo de conocimiento estructurado almacenado en Neo4j, usando la potencia de los grandes modelos de lenguaje (LLM) y el marco LangChain.

Esta aplicación le permite cargar archivos de varias fuentes (máquina local, GCS, cubo S3 o fuentes web), elegir su modelo LLM preferido y generar un grafo de conocimiento.

## Uso

- Supervise y siga fácilmente el uso de tokens LLM de cada usuario y conexión de base de datos.
- Active esta función estableciendo la variable de entorno `TRACK_USER_USAGE` en `true` en la configuración del servidor.
- Consulte el consumo y los límites diarios y mensuales de tokens, para gestionar el uso y evitar excesos.
- Puede comprobar sus límites de tokens restantes en cualquier momento con el extremo de API proporcionado.

## Configuración

Véase la lista completa en la [tabla ENV del README en inglés](README.md#env) y en `backend/example.env` y `frontend/example.env`. Elementos habituales:

| Variable | Dónde | Notas |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | Servidor | Conexión Neo4j prellenada, se omite el diálogo de inicio de sesión |
| `OPENAI_API_KEY` | Servidor | Usar modelos OpenAI |
| `DIFFBOT_API_KEY` | Servidor | Extracción de entidades y relaciones de Diffbot |
| `LLM_MODEL_CONFIG_<nombre del modelo>` | Servidor | Configuración por modelo, por ejemplo `LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`, `EMBEDDING_MODEL`, `EMBEDDING_PROVIDER` | Servidor | Seguimiento de uso y modelos de incrustación |
| `YOUTUBE_TRANSCRIPT_PROXY` | Servidor | Proxy necesario para obtener subtítulos de YouTube |
| `VITE_BACKEND_API_URL` | Front-end | Dirección del servidor, por defecto `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | Front-end | Modelos disponibles en el menú desplegable |
| `VITE_REACT_APP_SOURCES` | Front-end | Fuentes de datos habilitadas |
| `VITE_CHAT_MODES` | Front-end | Modos de chat habilitados |
| `VITE_SKIP_AUTH`, `VITE_AUTH0_CLIENT_ID`, `VITE_AUTH0_DOMAIN` | Front-end | Autenticación de inicio de sesión |

## Stack tecnológico

- Servidor: Python 3.12, FastAPI (backend/score.py, arranque con uvicorn), LangChain, Neo4j
- Front-end: React + TypeScript + Vite, sistema de diseño Neo4j Needle (@neo4j-ndl/react)
- Edición de escritorio: Electron (desktop/), con un tiempo de ejecución de servidor integrado para uso sin conexión
- Despliegue: Docker / docker-compose, Google Cloud Run

## Documentación

- [Archivo de licencia](LICENSE)

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este proyecto se publica bajo la licencia Apache-2.0. Consulte el archivo [LICENSE](LICENSE) para más detalles.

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

