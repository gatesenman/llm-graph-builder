# Knowledge Graph Builder

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

문서에서 지식 그래프를 만들어 시각화와 질의응답에 쓰는 앱

비정형 데이터(PDF, DOC, TXT, YouTube 영상, 웹 페이지 등)를 대규모 언어 모델(LLM)과 LangChain 프레임워크의 힘으로 Neo4j에 저장되는 구조화된 지식 그래프로 변환합니다.

이 애플리케이션에서는 다양한 출처(로컬 머신, GCS, S3 버킷 또는 웹)에서 파일을 올리고, 선호하는 LLM 모델을 고른 뒤 지식 그래프를 생성할 수 있습니다.

**열어서 바로 쓰고 싶으신가요?** 크로스 플랫폼 원클릭 데스크톱 앱이 있습니다. 두 번 클릭하여 시작하면 내장 백엔드를 자동으로 올리고 화면을 불러옵니다. 실행 환경은 **모두 내장되어 있으며, 첫 시작에 네트워크가 필요 없습니다**. 화면은 **기본적으로 중국어**이며(오른쪽 위에서 English로 전환 가능), 내장 「**시스템 설정**」 패널에서 대규모 모델(**DeepSeek**, Kimi, 지푸 등의 OpenAI 호환 / 사용자 지정 포함)과 시스템 옵션을 직접 구성할 수 있습니다.

- 직접 다운로드(Windows / Linux / macOS): <https://github.com/gatesenman/llm-graph-builder/releases> (no release published yet; build via [`desktop/README.md`](desktop/README.md))
- 빌드 방법, 오프라인 실행 원리, 시스템 설정 설명: [`desktop/README.md`](desktop/README.md)

> 데스크톱 앱에는 Neo4j 데이터베이스가 내장되어 있지 않습니다. 시작 후 「Neo4j에 연결」 대화 상자에 로컬 또는 [Neo4j Aura](https://console.neo4j.io/)(무료 요금제) 인스턴스를 넣으면 됩니다.

## 스크린샷

![모든 파일의 그래프](docs/frontend/images/AllFilesGraph.jpg)

*모든 파일의 그래프*

![챗봇 모달](docs/frontend/images/ChatBotModalView.jpg)

*챗봇 모달*

![연결 대화 상자](docs/frontend/images/ConnectionModal.jpg)

*연결 대화 상자*

![다크 모드](docs/frontend/images/DarkMode.jpg)

*다크 모드*

![AuraDB 연결](docs/frontend/images/AuraDBConnection.jpg)

*AuraDB 연결*

## 요구 사항

- APOC가 설치된 Neo4j Database **5.23 이상**.
  - 백엔드가 Cypher 변수 범위 하위 질의 구문(`CALL (variable) { ... }`)을 쓰므로 Neo4j 5.23이 필요합니다. 이 구문은 5.20 같은 이전 Neo4j 5.x에서는 지원되지 않습니다.
  - **Neo4j Aura** 데이터베이스(무료 요금제 포함)가 지원됩니다.
  - **Neo4j Desktop**을 쓰는 경우 백엔드와 프론트엔드를 따로 배포해야 합니다(docker-compose는 지원되지 않음).

---

## 설치

[English](README.md) · [简体中文](README.zh-CN.md)

비정형 데이터(PDF, DOC, TXT, YouTube 영상, 웹 페이지 등)를 대규모 언어 모델(LLM)과 LangChain 프레임워크의 힘으로 Neo4j에 저장되는 구조화된 지식 그래프로 변환합니다.

이 애플리케이션에서는 다양한 출처(로컬 머신, GCS, S3 버킷 또는 웹)에서 파일을 올리고, 선호하는 LLM 모델을 고른 뒤 지식 그래프를 생성할 수 있습니다.

## 사용 방법

- 각 사용자와 데이터베이스 연결의 LLM 토큰 사용량을 쉽게 모니터링하고 추적할 수 있습니다.
- 백엔드 구성에서 환경 변수 `TRACK_USER_USAGE`를 `true`로 설정하면 이 기능이 켜집니다.
- 일별·월별 토큰 소비와 한도를 보여 주어 사용량을 관리하고 초과를 피하는 데 도움이 됩니다.
- 제공된 API 끝점에서 남은 토큰 한도를 언제든지 확인할 수 있습니다.

## 구성

전체 목록은 [영어 README의 ENV 표](README.md#env)와 `backend/example.env`, `frontend/example.env`를 보세요. 자주 쓰는 항목:

| 변수 | 위치 | 설명 |
| --- | --- | --- |
| `NEO4J_URI` / `NEO4J_USERNAME` / `NEO4J_PASSWORD` / `NEO4J_DATABASE` | 백엔드 | Neo4j 연결을 미리 넣어 로그인 대화 상자를 건너뜀 |
| `OPENAI_API_KEY` | 백엔드 | OpenAI 모델 사용 |
| `DIFFBOT_API_KEY` | 백엔드 | Diffbot 개체와 관계 추출 |
| `LLM_MODEL_CONFIG_<모델 이름>` | 백엔드 | 각 모델 구성. 예: `LLM_MODEL_CONFIG_ollama_llama3` |
| `TRACK_USER_USAGE`, `EMBEDDING_MODEL`, `EMBEDDING_PROVIDER` | 백엔드 | 사용량 추적과 임베딩 모델 |
| `YOUTUBE_TRANSCRIPT_PROXY` | 백엔드 | YouTube 자막을 가져오는 데 필요한 프록시 |
| `VITE_BACKEND_API_URL` | 프론트엔드 | 백엔드 주소. 기본은 `http://localhost:8000` |
| `VITE_LLM_MODELS` / `VITE_LLM_MODELS_PROD` | 프론트엔드 | 드롭다운에서 고를 수 있는 모델 |
| `VITE_REACT_APP_SOURCES` | 프론트엔드 | 사용 중인 데이터 출처 |
| `VITE_CHAT_MODES` | 프론트엔드 | 사용 중인 대화 모드 |
| `VITE_SKIP_AUTH`, `VITE_AUTH0_CLIENT_ID`, `VITE_AUTH0_DOMAIN` | 프론트엔드 | 로그인 인증 |

## 기술 스택

- 백엔드: Python 3.12, FastAPI(backend/score.py, uvicorn으로 시작), LangChain, Neo4j
- 프론트엔드: React + TypeScript + Vite, Neo4j Needle 디자인 시스템(@neo4j-ndl/react)
- 데스크톱 판: Electron(desktop/). 오프라인 내장 백엔드 런타임
- 배포: Docker / docker-compose, Google Cloud Run

## 관련 문서

- [라이선스 파일](LICENSE)

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 프로젝트는 Apache-2.0 라이선스입니다. 자세한 내용은 [LICENSE](LICENSE) 파일을 참고하세요.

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

