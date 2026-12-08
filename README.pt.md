# Knowledge Graph Builder

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

Aplicação que constrói grafos de conhecimento a partir de documentos para visualização e perguntas e respostas

Transforme dados não estruturados (PDFs, DOCs, TXTs, vídeos do YouTube, páginas web, etc.) num grafo de conhecimento estruturado armazenado no Neo4j, usando o poder dos grandes modelos de linguagem (LLMs) e do enquadramento LangChain.

Esta aplicação permite carregar ficheiros de várias fontes (máquina local, GCS, balde S3 ou fontes web), escolher o modelo LLM preferido e gerar um grafo de conhecimento.

Quer **abrir e usar de imediato**? Há aqui uma aplicação de ambiente de trabalho multiplataforma de um clique: faça duplo clique para iniciar e ela levanta automaticamente o servidor incluído e carrega a interface. O tempo de execução está **tudo incluído, e a primeira arranque não precisa de rede**. A interface está **em chinês por predefinição** (pode mudar para English no canto superior direito) e inclui um painel «**Definições do sistema**» onde pode configurar na interface grandes modelos (incluindo compatíveis com OpenAI / personalizados, como **DeepSeek**, Kimi, Zhipu e outros) e opções do sistema.

- Transferência direta (Windows / Linux / macOS): <https://github.com/gatesenman/llm-graph-builder/releases> (no release published yet; build via [`desktop/README.md`](desktop/README.md))
- Método de compilação, princípios de execução sem ligação e notas das definições do sistema: [`desktop/README.md`](desktop/README.md)

> A aplicação de ambiente de trabalho não inclui uma base de dados Neo4j. Após o arranque, preencha uma instância local ou [Neo4j Aura](https://console.neo4j.io/) (nível gratuito) no diálogo «Ligar ao Neo4j».

## Capturas de ecrã

![Grafo de todos os ficheiros](docs/frontend/images/AllFilesGraph.jpg)

*Grafo de todos os ficheiros*

![Janela modal do chatbot](docs/frontend/images/ChatBotModalView.jpg)

*Janela modal do chatbot*

![Caixa de diálogo de ligação](docs/frontend/images/ConnectionModal.jpg)

*Caixa de diálogo de ligação*

![Modo escuro](docs/frontend/images/DarkMode.jpg)

*Modo escuro*

![Ligação AuraDB](docs/frontend/images/AuraDBConnection.jpg)

*Ligação AuraDB*

## Requisitos

- Base de dados Neo4j **5.23 ou posterior** com APOC instalado.
  - É necessário o Neo4j 5.23 porque o servidor usa a sintaxe de subconsulta de âmbito de variável do Cypher (`CALL (variable) { ... }`), que não é suportada por versões anteriores do Neo4j 5.x como a 5.20.
  - As bases de dados **Neo4j Aura** (incluindo o nível gratuito) são suportadas.
  - Se usar o **Neo4j Desktop**, terá de implantar o servidor e o front-end em separado (o docker-compose não é suportado).

---

## Instalação

[English](README.md) · [简体中文](README.zh-CN.md)

Transforme dados não estruturados (PDFs, DOCs, TXTs, vídeos do YouTube, páginas web, etc.) num grafo de conhecimento estruturado armazenado no Neo4j, usando o poder dos grandes modelos de linguagem (LLMs) e do enquadramento LangChain.

Esta aplicação permite carregar ficheiros de várias fontes (máquina local, GCS, balde S3 ou fontes web), escolher o modelo LLM preferido e gerar um grafo de conhecimento.

## Utilização

- Monitorize e acompanhe facilmente o uso de tokens LLM de cada utilizador e ligação à base de dados.
- Ative esta funcionalidade definindo a variável de ambiente `TRACK_USER_USAGE` como `true` na configuração do servidor.
- Consulte o consumo e os limites diários e mensais de tokens, para gerir o uso e evitar excessos.
- Pode verificar os limites de tokens restantes a qualquer momento com o extremo de API fornecido.

## Configuração

Ver a lista completa na [tabela ENV do README em inglês](README.md#env) e em `backend/example.env` e `frontend/example.env`. Itens habituais:

| Variável | Onde | Notas |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | Servidor | Ligação Neo4j pré-preenchida, o diálogo de início de sessão é saltado |
| `OPENAI_API_KEY` | Servidor | Usar modelos OpenAI |
| `DIFFBOT_API_KEY` | Servidor | Extração de entidades e relações Diffbot |
| `LLM_MODEL_CONFIG_<nome do modelo>` | Servidor | Configuração por modelo, por exemplo `LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`, `EMBEDDING_MODEL`, `EMBEDDING_PROVIDER` | Servidor | Acompanhamento de uso e modelos de incorporação |
| `YOUTUBE_TRANSCRIPT_PROXY` | Servidor | Proxy necessário para obter legendas do YouTube |
| `VITE_BACKEND_API_URL` | Front-end | Endereço do servidor, predefinição `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | Front-end | Modelos disponíveis no menu pendente |
| `VITE_REACT_APP_SOURCES` | Front-end | Fontes de dados ativadas |
| `VITE_CHAT_MODES` | Front-end | Modos de conversa ativados |
| `VITE_SKIP_AUTH`, `VITE_AUTH0_CLIENT_ID`, `VITE_AUTH0_DOMAIN` | Front-end | Autenticação de início de sessão |

## Stack tecnológica

- Servidor: Python 3.12, FastAPI (backend/score.py, arranque com uvicorn), LangChain, Neo4j
- Front-end: React + TypeScript + Vite, sistema de conceção Neo4j Needle (@neo4j-ndl/react)
- Edição de ambiente de trabalho: Electron (desktop/), com um tempo de execução de servidor integrado para uso sem ligação
- Implementação: Docker / docker-compose, Google Cloud Run

## Documentação

- [Ficheiro de licença](LICENSE)

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este projeto é licenciado sob a licença Apache-2.0. Consulte o ficheiro [LICENSE](LICENSE) para mais pormenores.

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

