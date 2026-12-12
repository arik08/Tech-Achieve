# 색인

build.py 가 만든 파일입니다. 직접 고치지 마세요.
문서 51건, 분류 8개. 한 줄에 문서 하나이며, 자세한 내용은 연결된 md 파일에 있습니다.

## 개발 도구 (10)

- [Utopia — 언제 바뀐 사실인지 근거와 함께 기록하는 기업 지식 그래프](docs/utopia-world-model.md) · 공개 2026-08-07 · 확인 2026-12-12 · 보관 2026-12-08
  - 요약: 문서에서 읽은 사실이 언제 유효했는지, 시스템이 언제 알았는지를 나눠 기록하는 오픈소스 지식 그래프다. 에이전트는 MCP로 근거가 붙은 정보를 읽으며, 새 기록은 사람 검토를 거치게 할 수 있다.
  - 태그: 지식 그래프, 지식 관리, MCP
  - 검색어: 시점 데이터, GraphRAG, 감사 추적
  - 링크: [GitHub 저장소](https://github.com/deeplethe/utopia) · [공식 철학·설계](https://utopia.bi/philosophy) · [사용 안내](https://github.com/deeplethe/utopia/tree/main/docs) · [MCP 안내](https://github.com/deeplethe/utopia)
- [OpenAI Agents API의 Memory와 History — 다음 세션에서 메모와 대화 찾기](docs/openai-agents-memory-history.md) · 공개 시기 미확인 · 확인 2026-12-12 · 보관 2026-12-08
  - 요약: Agents API에 Memory와 History 저장소를 연결하면 에이전트가 이전 세션의 메모를 읽고 대화를 검색할 수 있다. Memory는 수정 가능한 텍스트 노트, History는 세션의 대화 기록을 맡는다.
  - 태그: 에이전트 메모리, 컨텍스트 관리, API 연동
  - 검색어: 세션 기억, 에이전트 API, MCP와 에이전트
  - 링크: [Memory와 History 가이드](https://developers.openai.com/api/docs/guides/agents-api/sessions/memory-and-history) · [세션 안내](https://developers.openai.com/api/docs/guides/agents-api/sessions) · [에이전트 설정](https://developers.openai.com/api/docs/guides/agents-api/configuration)
- [Oracle Always Free VM — 개인 서버와 Mac mini 비교 읽기](docs/oracle-always-free-vm.md) · 공개 시기 미확인 · 확인 2026-12-12 · 보관 2026-12-02
  - 요약: Oracle Cloud의 Ampere A1 무료 사용량을 VM 두 대로 나눠 계산합니다. 원격 Linux 서버와 개인용 Mac mini를 고를 때 필요한 운영체제와 관리 조건을 비교합니다.
  - 태그: 배포·호스팅, 비용 비교
  - 검색어: ARM, 셀프 호스팅
  - 링크: [Oracle Always Free 자원](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm) · [OCI Ampere A1 인스턴스 화면](https://docs.oracle.com/ja/learn/oci_graalvm_ampere_a1/index.html) · [Apple Mac mini 사양](https://www.apple.com/mac-mini/specs/)
- [AI 애니메이션용 GitHub 도구 15개 — 그리기부터 렌더링까지](docs/animation-toolbox-github.md) · 공개 시기 미확인 · 확인 2026-12-12 · 보관 2026-12-02
  - 요약: 손그림, 모션, 렌더링, 후처리, 3D 작업에 쓰는 GitHub 프로젝트 15개를 제작 단계별로 정리했습니다.
  - 태그: 영상 제작, 도구 모음, 그래픽 디자인
  - 링크: [anidoodle](https://github.com/alexgreensh/anidoodle) · [papercraft](https://github.com/xikhar/papercraft) · [Excalidraw](https://github.com/excalidraw/excalidraw) · [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) · [Lottie Web](https://github.com/airbnb/lottie-web) · [rembg](https://github.com/danielgatis/rembg) · [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) · [unslop](https://github.com/heydamir/unslop) · [Hallmark](https://github.com/Nutlope/hallmark) · [Open Design](https://github.com/nexu-io/open-design) · [ComfyUI](https://github.com/Comfy-Org/ComfyUI) · [Three.js](https://github.com/mrdoob/three.js) · [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) · [HyperFrames](https://github.com/heygen-com/HyperFrames) · [Remotion](https://github.com/remotion-dev/remotion)
- [Skullet — 실제 컴포넌트를 재서 로딩 뼈대 화면을 자동으로 그려 주는 라이브러리](docs/skullet.md) · 공개 2026-10-19 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 데이터가 오기 전에 보여 주는 회색 뼈대 화면(스켈레톤)을 따로 디자인하지 않아도, 실제 컴포넌트를 보이지 않게 배치해 크기를 잰 뒤 같은 자리에 그려 주는 오픈소스 라이브러리. React·Vue·Svelte·순수 JS 지원, MIT.
  - 태그: 프런트엔드
  - 검색어: 로딩 화면, 로딩 UI, 레이아웃 흔들림, 바이브 코딩
  - 링크: [GitHub](https://github.com/lochie/skullet) · [공식 사이트](https://skullet.lochie.me) · [패키지 문서](https://github.com/lochie/skullet/blob/main/packages/skullet/README.md)
- [Open Notebook — 직접 설치해 쓰는 오픈소스 NotebookLM 대안](docs/open-notebook.md) · 공개 2024-10-21 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 구글 NotebookLM처럼 문서·링크·영상을 넣으면 요약하고 노트를 쓰고 그 내용으로 대화하는 오픈소스 도구. 내 PC나 서버에 Docker로 설치하고, OpenAI·Anthropic·Ollama 등 20여 개 제공자 중 골라 내 API 키로 쓴다. MIT 라이선스.
  - 태그: 지식 관리, 문서 처리, RAG
  - 검색어: 노트북LM, 셀프호스팅, 문서 요약, 자료 정리
  - 링크: [GitHub](https://github.com/lfnovo/open-notebook) · [공식 사이트](https://www.open-notebook.ai) · [문서](https://github.com/lfnovo/open-notebook/tree/main/docs)
- [MarkItDown — 문서를 LLM이 읽기 좋은 Markdown으로 바꾸는 마이크로소프트 오픈소스](docs/markitdown.md) · 공개 2024-11-13 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: PDF, 워드, 엑셀, 파워포인트, 이미지, 오디오, HTML, 유튜브 주소 등을 Markdown으로 바꿔 주는 가벼운 Python 도구. 사람이 보기 좋은 변환이 아니라 LLM과 텍스트 분석에 넣기 위한 변환이 목적이다. MIT 라이선스.
  - 태그: 문서 처리, 음성 인식, MCP
  - 검색어: 마크잇다운, Markdown 변환, 문서 변환, RAG 전처리
  - 링크: [GitHub](https://github.com/microsoft/markitdown) · [PyPI](https://pypi.org/project/markitdown/) · [MCP 서버 패키지](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp)
- [DeepInfer — DeepSeek이 공개한 자사 서비스용 대규모 추론 프레임워크](docs/deepinfer.md) · 공개 2026-10-20 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: DeepSeek이 실제 서비스에 쓰는 추론 프레임워크를 오픈소스로 낸 것. 지금은 DeepSeek-V4.1-Flash의 오프라인 추론을 지원하고, NVIDIA SM100 GPU와 Huawei Ascend 950 NPU에서 돈다. Apache 2.0 라이선스.
  - 태그: 모델 추론, 벤치마크
  - 검색어: 딥인퍼, 딥시크, 추론 엔진, 모델 서빙
  - 링크: [GitHub](https://github.com/deepseek-ai/DeepInfer) · [deepseek-recipe (요청·프롬프트·토큰 변환)](https://github.com/deepseek-ai/deepseek-recipe) · [모델(Hugging Face)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Astryx — Meta가 8년간 내부에서 쓰던 디자인 시스템을 공개한 것 (사람과 에이전트가 같은 도구로 UI 제작)](docs/astryx.md) · 공개 2026-06 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: Meta가 사내에서 8년간 키운 디자인 시스템을 오픈소스로 낸 것. 접근성을 갖춘 React 컴포넌트 150개 이상, 테마, 다크 모드, 템플릿, CLI를 한 묶음으로 준다. CLI와 문서를 사람과 AI 에이전트가 똑같이 쓰도록 설계했다. MIT 라이선스, 현재 베타.
  - 태그: 디자인 시스템, 프런트엔드
  - 검색어: 메타, UI 컴포넌트, 에이전트용 UI
  - 링크: [GitHub](https://github.com/meta/astryx) · [공식 사이트·문서](https://astryx.atmeta.com) · [Storybook 데모](https://astryx.atmeta.com/storybook/) · [Sandbox](https://astryx.atmeta.com/sandbox/) · [npm (@astryxdesign/core)](https://www.npmjs.com/package/@astryxdesign/core)
- [agent-desktop — 에이전트가 데스크톱 앱을 직접 조작하게 해 주는 Vercel Labs의 CLI](docs/agent-desktop.md) · 공개 2026-02-19 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 화면 캡처 대신 운영체제의 접근성 트리를 읽어 에이전트가 맥·윈도우·리눅스 앱을 누르고 입력하게 해 주는 CLI. 마우스를 움직이거나 포커스를 뺏지 않고 동작하며 MCP 서버로도 쓸 수 있다. Apache-2.0.
  - 태그: 앱 자동화, CLI, MCP
  - 검색어: 컴퓨터 사용, computer use, 데스크톱 자동화, 윈도우 앱 조작
  - 링크: [GitHub](https://github.com/vercel-labs/agent-desktop) · [공식 문서](https://agent-browser.dev/desktop) · [스킬 페이지 (skills.sh)](https://skills.sh/vercel-labs/agent-desktop/agent-desktop)

## 모델 (3)

- [Seedance 1.0 Pro — 텍스트나 이미지로 시작하는 ByteDance 영상 모델](docs/seedance-1-pro.md) · 공개 2025-06-10 · 확인 2026-12-12 · 보관 2026-12-08
  - 요약: ByteDance Seed의 영상 생성 모델이다. 텍스트나 입력 이미지에서 영상을 만들고, 여러 장면을 연결하는 기능을 제공한다고 BytePlus가 안내한다.
  - 태그: 영상 제작
  - 링크: [BytePlus 모델 출시 안내](https://docs.byteplus.com/en/docs/ModelArk/Model-Release-Announcements-2025) · [BytePlus 모델 개요](https://docs.byteplus.com/en/docs/ModelArk/seedance_1_pro) · [ByteDance Seed 공식 블로그](https://seed.bytedance.com/en/blog/sound-and-vision-all-in-one-take-the-official-release-of-seedance-1-5-pro) · [Seedance 1.0 기술 보고서](https://arxiv.org/abs/2506.09113)
- [Cohere Transcribe 2 — 한국어 등 14개 언어를 받아쓰는 오픈 웨이트 모델](docs/cohere-transcribe-2.md) · 공개 2026-12-07 · 확인 2026-12-12 · 보관 2026-12-08
  - 요약: Cohere의 2B·450M 음성 인식 모델이다. 한국어를 포함한 14개 언어를 지원하며, 자동 언어 감지·단어별 시각·원문형 또는 정리형 전사를 제공한다. 가중치는 Apache 2.0으로 공개됐다.
  - 태그: 음성 인식, 모델 추론, 벤치마크
  - 검색어: 음성 전사, 다국어
  - 링크: [Cohere 발표](https://cohere.com/blog/transcribe-2) · [API 변경 기록](https://docs.cohere.com/changelog/transcribe-2) · [API 문서](https://docs.cohere.com/v2/docs/transcribe) · [2B 모델 카드](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) · [Nano 모델 카드](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · [체험 데모](https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0) · [기술 보고서](https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07)
- [Gemini 4 (Argon·Carbon)와 Gemini 3.8 Flash — 캡처 속 "Gemini 4 Pro" 소문과 실제 출시 내용](docs/gemini-4-argon-carbon.md) · 공개 2026-10-13 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: Google 발표 자료를 바탕으로 Gemini 4 Argon·Carbon의 공개 시점과 입력·출력 단가를 정리하고, 출시 전 소문과 확인된 내용을 구분합니다.
  - 태그: 벤치마크, 비용 비교
  - 검색어: 모델 가격
  - 링크: [Gemini 4 Argon 발표 글](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/) · [Gemini 4 Carbon 발표 글](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) · [Gemini 4 Carbon 일반 공개 글](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) · [Gemini 3.8 Flash 발표 글](https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/)

## 스킬·플러그인·MCP (14)

- [pixelcore — 코딩 에이전트가 조명과 레이어를 코드로 만드는 픽셀 아트](docs/pixelcore.md) · 공개 2026-12-04 · 확인 2026-12-12 · 보관 2026-12-08
  - 요약: 코딩 에이전트가 범용 도형·재질·레이어·빛·움직임을 조합해 픽셀 아트 장면과 애니메이션을 만드는 스킬과 WebGL2 엔진이다. 저장소는 엔진 출력과 이미지 모델이 만든 예시를 구분해 공개한다.
  - 태그: 게임 제작, 그래픽 디자인
  - 검색어: Agent Skill, 2D 게임, Claude Code, 이미지 생성
  - 링크: [GitHub 저장소](https://github.com/xikhar/pixelcore) · [설치 안내](https://github.com/xikhar/pixelcore#install) · [변경 내역](https://github.com/xikhar/pixelcore/blob/main/CHANGELOG.md)
- [osk-system — 대화에서 근거가 남는 기억을 만들고 다음 세션에서 찾기](docs/osk-system.md) · 공개 2026-05-25 · 확인 2026-12-12 · 보관 2026-12-08
  - 요약: 에이전트 대화에서 나중에도 쓸 내용을 골라 출처와 연결된 Markdown 노트로 저장하고, 다음 세션에서 MCP로 찾게 하는 로컬 기억 도구다. Obsidian은 선택 사항이며 노트는 사용자가 관리하는 vault에 남는다.
  - 태그: 에이전트 메모리, 지식 관리, MCP
  - 검색어: 장기 기억, 출처 추적
  - 링크: [GitHub 저장소](https://github.com/lpaiu-cs/osk-system) · [설치 안내](https://github.com/lpaiu-cs/osk-system/blob/main/docs/INSTALL-AGENT.md) · [사용 시작하기](https://github.com/lpaiu-cs/osk-system/blob/main/docs/GETTING-STARTED.md) · [릴리스](https://github.com/lpaiu-cs/osk-system/releases)
- [canvas-design — 콘셉트에서 포스터를 설계하는 Anthropic 스킬](docs/canvas-design.md) · 공개 2025-10-16 · 확인 2026-12-12 · 보관 2026-12-02
  - 요약: Anthropic의 포스터 제작 스킬입니다. 야간 철도 전시를 예로 들어 색과 여백에 관한 규칙을 세우고 PNG·PDF로 옮기는 과정을 설명합니다.
  - 태그: 그래픽 디자인
  - 검색어: 캔버스 디자인, 디자인 철학
  - 링크: [GitHub 저장소](https://github.com/anthropics/skills) · [canvas-design 안내](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md) · [라이선스](https://github.com/anthropics/skills/blob/main/skills/canvas-design/LICENSE.txt)
- [Modern Web Guidance — 코딩 에이전트에게 최신 웹 표준 사용법을 넣어 주는 Google Chrome 팀의 스킬](docs/modern-web-guidance.md) · 공개 2026-01-27 · 확인 2026-12-12 · 보관 2026-11-15
  - 요약: 코딩 에이전트가 학습 데이터의 낡은 웹 코드 패턴 대신 최신 브라우저 기능(뷰 전환, 컨테이너 쿼리, 앵커 위치 지정, Popover 등)을 쓰도록, 기능별 안내문을 찾아 컨텍스트에 넣어 주는 스킬·CLI. Google Chrome 팀이 Edge·Firefox·MDN 팀과 함께 관리. Claude Code·Codex·Antigravity 등에 설치, Apache-2.0.
  - 태그: 프런트엔드, 코딩 에이전트, 컨텍스트 관리
  - 검색어: 웹 베스트 프랙티스, 에이전트 스킬, 브라우저 호환성, 레거시 코드 현대화
  - 링크: [GitHub (소스)](https://github.com/GoogleChrome/modern-web-guidance-src) · [GitHub (배포판 스킬)](https://github.com/GoogleChrome/modern-web-guidance) · [공식 문서](https://developer.chrome.com/docs/modern-web-guidance) · [평가 대시보드](https://googlechrome.github.io/modern-web-guidance-src/) · [npm](https://www.npmjs.com/package/modern-web-guidance)
- [teardown — 기계를 분해해 볼 수 있는 3D 시뮬레이터로 만들어 주는 Claude Code 스킬](docs/teardown.md) · 공개 2026-10-30 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: "이건 어떻게 움직여?"라고 물으면 가운데서 기계가 돌아가고 버튼으로 부품을 열어 볼 수 있는 3D 시뮬레이터를 인터넷 없이 열리는 HTML 한 파일로 만들어 주는 Claude Code 스킬. 영상과 효과음도 뽑는다. MIT.
  - 태그: 시각화, 학습 도구, 영상 제작
  - 검색어: 기계 설명
  - 링크: [GitHub](https://github.com/elvarofficial/teardown) · [바탕이 된 저장소 claude-motion](https://github.com/whaleyxbt/claude-motion)
- [Stageshow — 에이전트가 진짜 제품처럼 보이는 가짜 UI 그림과 데모를 만들게 하는 스킬](docs/stageshow.md) · 공개 2026-10-31 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 랜딩 페이지나 문서에 넣을 "제품 화면처럼 보이는 그림"(정지 화면, 기능 카드, 커서 데모, 벤토 그리드)을 에이전트가 React로 만들게 돕는 Agent Skill. 결과물을 녹화해 스스로 점검하는 도구까지 들어 있다. MIT 라이선스.
  - 태그: 그래픽 디자인, 프런트엔드, 영상 제작
  - 검색어: 스테이지쇼, 에이전트 스킬, 제품 UI 일러스트, 모션 디자인
  - 링크: [GitHub](https://github.com/benjitaylor/skills) · [소개 글](https://benji.org/stageshow) · [스킬 본문](https://github.com/benjitaylor/skills/blob/main/stageshow/SKILL.md)
- [pstack — 에이전트가 덜 쓰되 검증된 코드를 내게 하는 Cursor의 스킬 묶음](docs/pstack.md) · 공개 2026-05-23 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: Cursor의 pstack은 요청에 맞는 작업 절차를 고르고 재현부터 수정과 검증까지 이어 가는 플러그인입니다. 버그 수정과 성능 개선을 비롯해 22개 절차를 제공합니다.
  - 태그: 코딩 에이전트, 코드 품질
  - 검색어: Cursor 플러그인, 에이전트 스킬, 코딩 워크플로
  - 링크: [GitHub (원본, cursor/plugins의 pstack 폴더)](https://github.com/cursor/plugins/tree/main/pstack) · [다른 에이전트용 포트 pstack-claude](https://github.com/michael-denyer/pstack-claude) · [미러 backnotprop/pstack](https://github.com/backnotprop/pstack)
- [insane-search — Claude Code에서 공개 웹 자료를 찾아 읽기](docs/insane-search.md) · 공개 2026-04-07 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: Claude Code에서 공개 웹 자료를 읽는 플러그인입니다. 검색 결과와 원문을 구분하고 접근할 수 없는 자료를 다루는 방법을 살펴봅니다.
  - 태그: 웹 조사, 웹 자동화
  - 검색어: 웹 검색, 크롤링, 공개 자료 검증, Claude Code 플러그인, 트위터 X, 유튜브 자막
  - 링크: [GitHub](https://github.com/fivetaku/insane-search) · [공식 사이트](https://fivetaku.github.io/gptaku_plugins/insane-search/) · [플러그인 마켓플레이스(gptaku_plugins)](https://github.com/fivetaku/gptaku_plugins)
- [insane-design — 사이트 주소 하나로 디자인 시스템을 뽑아 design.md로 만드는 Claude Code 플러그인](docs/insane-design.md) · 공개 2026-04-12 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 웹사이트 주소를 주면 실제 CSS를 내려받아 색·글꼴·간격·둥글기·그림자 값을 뽑고, AI 에이전트가 읽을 design.md와 눌러서 복사하는 HTML 리포트를 만들어 주는 Claude Code 플러그인. 미리 분석한 사이트 100곳이 들어 있다. MIT 라이선스.
  - 태그: 디자인 시스템, 프런트엔드
  - 검색어: 디자인 시스템 추출, 바이브 디자인
  - 링크: [GitHub](https://github.com/fivetaku/insane-design) · [갤러리 데모](https://fivetaku.github.io/insane-design/) · [플러그인 마켓플레이스(gptaku_plugins)](https://github.com/fivetaku/gptaku_plugins)
- [Diagram Design — 설명을 HTML과 SVG 다이어그램으로 바꾸는 스킬](docs/diagram-design.md) · 공개 2026-04-16 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 설명을 바탕으로 HTML 파일에 SVG 다이어그램을 그리는 스킬입니다. 54가지 유형을 제공하며 사이트에서 쓰는 색과 글꼴을 반영할 수 있습니다.
  - 태그: 시각화, 그래픽 디자인
  - 검색어: 에이전트 스킬, Mermaid 대안, 아키텍처 도식
  - 링크: [GitHub](https://github.com/cathrynlavery/diagram-design) · [공식 사이트](https://diagramdesign.dev) · [갤러리 데모](https://cathrynlavery.github.io/diagram-design/) · [변경 내역 문서](https://github.com/cathrynlavery/diagram-design/blob/main/CHANGELOG.md)
- [Dashi PPT Skill — 문서를 주면 브라우저에서 고칠 수 있는 PPT를 만들어 주는 스킬](docs/dashi-ppt-skill.md) · 공개 2026-06-10 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 문서를 에이전트에게 주면 웹 화면에서 바로 고칠 수 있는 발표 자료를 만들고, 편집 가능한 PPTX·PDF·HTML로 내보내는 Agent Skill. 테마 12종, 레이아웃 1,020개, 차트와 분석 모델(SWOT 등) 내장. AGPL-3.0.
  - 태그: 시각화, 문서 처리, 그래픽 디자인
  - 검색어: 슬라이드, 에이전트 스킬, PPTX 내보내기, HTML 덱, 大师PPT
  - 링크: [GitHub](https://github.com/chuspeeism/dashi-ppt-skill) · [영문 README](https://github.com/chuspeeism/dashi-ppt-skill/blob/main/README.en.md)
- [claude-mem — 코딩 에이전트의 작업을 압축해 다음 세션에 기억으로 넣어 주는 플러그인](docs/claude-mem.md) · 공개 2025-08-31 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 에이전트가 세션 중에 읽고 고치고 실행한 것을 옆에서 두 번째 에이전트가 짧은 관찰 기록으로 압축해 두었다가, 다음 세션 시작 때 관련 색인을 넣어 주는 오픈소스 메모리 시스템. Claude Code, Codex, Cursor, OpenCode 등 여러 에이전트 지원. Apache-2.0.
  - 태그: 에이전트 메모리, 컨텍스트 관리, 코딩 에이전트
  - 검색어: 클로드 멤, 세션 간 기억, 컨텍스트 주입, Claude Code 플러그인, 장기 기억
  - 링크: [GitHub](https://github.com/thedotmack/claude-mem) · [공식 사이트](https://claude-mem.ai) · [문서](https://docs.claude-mem.ai/)
- [Architecture Diagram Generator — 설명만 주면 어두운 테마의 아키텍처 다이어그램을 HTML로 그려 주는 Claude 스킬](docs/architecture-diagram-generator.md) · 공개 2025-12-22 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 시스템 구성을 글로 설명하면 Claude가 어두운 테마의 아키텍처 다이어그램을 HTML 파일 하나(인라인 SVG)로 만들어 주는 스킬. 파일 안에 복사·PNG·PDF 내보내기 버튼이 들어 있다. MIT 라이선스.
  - 태그: 시각화, 그래픽 디자인
  - 검색어: 시스템 구성도, 다크 테마
  - 링크: [GitHub](https://github.com/Cocoon-AI/architecture-diagram-generator) · [만든 곳(Cocoon AI)](https://cocoon-ai.com) · [자매 스킬(프로세스 흐름도)](https://github.com/Cocoon-AI/process-flow-diagram-generator)
- [AI Website Cloner Template — 주소 하나로 웹사이트를 Next.js 앱으로 다시 만드는 템플릿](docs/ai-website-cloner-template.md) · 공개 2026-03-13 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 코딩 에이전트에서 `/clone-website 주소`를 실행하면 그 사이트를 살펴보고 Next.js 앱으로 다시 짓는 템플릿 저장소. 원본과 나란히 비교해 차이를 고치는 단계까지 스킬에 들어 있다. MIT.
  - 태그: 웹사이트 재현, 프런트엔드, 코딩 에이전트
  - 검색어: 웹사이트 복제, 사이트 클론, 에이전트 스킬, 마이그레이션
  - 링크: [GitHub](https://github.com/JCodesMore/ai-website-cloner-template) · [데모 영상](https://youtu.be/O669pVZ_qr0)

## 업계 동향 (3)

- [AI 시대 제약·바이오 직무 융합 — 2040 시나리오와 근거](docs/ai-pharma-job-convergence.md) · 공개 시기 미확인 · 확인 2026-12-12 · 보관 2026-12-02
  - 요약: 제약·바이오 직무가 2040년에 어떻게 달라질지 가정한 표를 영국 Skills England 자료와 대조합니다. 업무 자동화와 실제 채용 인원을 구분해 봅니다.
  - 태그: 일의 변화
  - 검색어: AI 직무, 인력 전환
  - 링크: [Skills England 생명과학 직무·기술 분석](https://www.gov.uk/government/publications/skills-england-annual-skills-report-and-sectoral-skills-needs-assessments-2026/sector-skills-needs-assessment-life-sciences) · [UK Life Sciences Sector Plan](https://www.gov.uk/government/publications/life-sciences-sector-plan)
- [샘 알트만의 YC 대담 — 코딩 에이전트로 개발 시간을 줄인 사례](docs/sam-altman-startup-school-2026.md) · 공개 2026-07-28 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 샘 알트만이 YC 대담에서 소개한 개발 시간 단축 사례를 원문과 대조했습니다. 첫 시연과 실제 출시까지의 시간을 구분해 읽습니다.
  - 태그: 일의 변화, 코딩 에이전트, AI 산업
  - 링크: [대담 녹취 (podscripts)](https://podscripts.co/podcasts/y-combinator-startup-podcast/sam-altman-never-a-better-time-to-do-a-startup) · [영상 (YouTube)](https://www.youtube.com/watch?v=ZIaOBAjvc38)
- [GitHub 트렌딩 Top 10 (2026-10-28) — 에이전트 하네스와 디자인 스킬이 대부분](docs/github-trending-2026-10-28.md) · 공개 시기 미확인 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 2026년 10월 28일 트렌딩 소개 글에 나온 프로젝트 10개를 각 저장소의 설명과 대조했습니다. 순서는 당시 소개 글을 따릅니다.
  - 태그: 도구 모음
  - 링크: [GitHub 트렌딩 (실시간 목록)](https://github.com/trending)

## 에이전트·하네스 (11)

- [Game-Anything — 배울 내용을 플레이할 수 있는 게임으로 만들기](docs/game-anything.md) · 공개 2026-12-06 · 확인 2026-12-12 · 보관 2026-12-08
  - 요약: 배우고 싶은 개념을 설명하면 코딩 에이전트가 그 규칙을 넣은 브라우저 게임을 만든다. 사람은 직접 플레이하며 익히고, AI 에이전트는 같은 게임 환경에서 별도로 연습할 수 있다.
  - 태그: 게임 제작, 학습 도구, 코딩 에이전트
  - 검색어: 게임 기반 학습, 에이전트 학습
  - 링크: [GitHub 저장소](https://github.com/HKUDS/Game-Anything) · [공식 GameHub](https://agx.cool) · [빠른 시작](https://github.com/HKUDS/Game-Anything#quick-start) · [라이선스](https://github.com/HKUDS/Game-Anything/blob/main/LICENSE)
- [Anthropic Knowledge Wiki — 문서를 위키로 만들어 반복 질문에 답하기](docs/anthropic-knowledge-wiki.md) · 공개 2026-08-03 · 확인 2026-12-12 · 보관 2026-12-08
  - 요약: 매번 원문을 다시 검색하지 않도록 Claude Managed Agents가 문서를 출처가 붙은 Markdown 위키로 정리하는 공식 예제다. Anthropic의 기준 실험에서는 작은 모델이 위키를 읽어 대형 모델의 원문 검색과 비슷한 점수를 내면서 질문당 비용을 낮췄다.
  - 태그: 지식 관리, RAG, 벤치마크
  - 검색어: 문서 검색, 출처 추적
  - 링크: [공식 예제 저장소](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki) · [에이전트 메모리 구성 요소](https://www.anthropic.com/research/components-of-agent-memory) · [Claude Managed Agents 문서](https://platform.claude.com/docs/en/agent-sdk/managed-agents/overview)
- [CLI-Anything — 데스크톱 소프트웨어를 에이전트용 CLI로 연결](docs/cli-anything.md) · 공개 2026-03-08 · 확인 2026-12-12 · 보관 2026-12-02
  - 요약: HKUDS의 오픈소스 프로젝트로, 소프트웨어별 CLI 하네스를 만들고 CLI-Hub에서 발견·설치·사용하게 한다. 데스크톱 앱까지 명령으로 다루려는 접근이지만 대상 앱 설치와 소프트웨어별 검증은 여전히 필요하다.
  - 태그: 앱 자동화, CLI, 하네스 설계
  - 검색어: AI 에이전트, 에이전트 네이티브
  - 링크: [GitHub 저장소](https://github.com/HKUDS/CLI-Anything) · [CLI-Hub](https://clianything.cc/) · [첫 공개 릴리스](https://github.com/HKUDS/CLI-Anything/releases/tag/v0.2.0)
- [Learn Harness Engineering — 하네스 엔지니어링을 0부터 배우는 프로젝트형 강의](docs/learn-harness-engineering.md) · 공개 2026-03-29 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: AI 코딩 에이전트가 안정적으로 일하도록 환경·상태 관리·검증·제어 장치를 만드는 법을 가르치는 무료 공개 강의. 강의 14개와 실습 8개, Pi·Claude Code·Codex·DeepSeek 하네스 분석이 있고 한국어를 포함해 15개 언어로 제공된다. MIT.
  - 태그: 하네스 설계, 코딩 에이전트, 코드 품질
  - 검색어: 튜토리얼
  - 링크: [GitHub](https://github.com/walkinglabs/learn-harness-engineering) · [강의 사이트](https://walkinglabs.github.io/learn-harness-engineering/) · [관련 목록 (Awesome Harness Engineering)](https://github.com/walkinglabs/awesome-harness-engineering)
- [Energy — 로그인된 브라우저로 업무를 대신 처리하는 데스크톱 AI 에이전트](docs/energy.md) · 공개 2026-08 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 오픈AI 출신 Gabriel Petersson이 만든 업무용 AI 에이전트 앱. 내 계정으로 로그인된 브라우저와 파일, 메일을 오가며 일을 끝까지 처리한다. 무료 요금제는 이미 쓰는 ChatGPT 요금제로 돌아가고, 내려받기는 macOS만 확인됐다.
  - 태그: 웹 자동화, 앱 자동화
  - 검색어: 에너지, 가브리엘 피터슨, 업무 자동화, 브라우저 에이전트, 데스크톱 에이전트, 일반 사용자용 에이전트, ChatGPT 구독 연결
  - 링크: [공식 사이트](https://getenergy.com) · [요금 안내](https://getenergy.com/pricing) · [보안 안내(Trust Center)](https://trust.getenergy.com) · [출시 글(X)](https://x.com/gabriel1/status/2085418582192841147)
- [ego lite — 코딩 에이전트와 함께 쓰는 브라우저 (Aside와 비교)](docs/ego-lite.md) · 공개 2026-04-16 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: Claude Code나 Codex 같은 에이전트가 내 로그인 상태를 그대로 쓰면서, 내 화면을 빼앗지 않고 별도 작업 공간(Space)에서 웹 작업을 하게 해 주는 무료 브라우저. macOS와 Windows를 지원한다. 같은 때 화제가 된 AI 브라우저 Aside와의 차이도 정리했다.
  - 태그: 웹 자동화, 코딩 에이전트
  - 검색어: 에고 라이트, 에이전트 브라우저, 브라우저 자동화, 어사이드, 로그인 상태 공유
  - 링크: [GitHub](https://github.com/citrolabs/ego-lite) · [공식 사이트](https://lite.ego.app) · [문서](https://lite.ego.app/document/) · [Aside 공식 사이트](https://aside.com) · [Aside 문서](https://docs.aside.com)
- [APM Studio와 DOT Studio — 에이전트 패키지를 편집하고 내보내기](docs/dot-studio.md) · 공개 2026-03-12 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: APM Studio는 에이전트 패키지를 가져와 로컬에서 시험하고 여러 코딩 도구의 설정으로 내보내는 화면 도구입니다. 같은 저장소의 이전 이름은 DOT Studio입니다.
  - 태그: 하네스 설계, MCP, 프롬프트 설계
  - 검색어: 퍼포머, Codex 연동
  - 링크: [GitHub (현재 이름 APM Studio)](https://github.com/apm-studio/apm-studio) · [DOT Studio 문서](https://dance-of-tal-web.vercel.app/docs/studio) · [Dance of Tal 사이트](https://dance-of-tal-web.vercel.app/)
- [DeepSeek Harness (dsh) — 모든 부품이 플러그인인 DeepSeek의 오픈소스 에이전트 하네스](docs/deepseek-harness.md) · 공개 2026-08-13 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: DeepSeek가 MIT로 공개한 에이전트 하네스. 모델 연결, 도구, 세션 기록, 에이전트 루프까지 전부 플러그인이라 설정만으로 갈아 끼울 수 있다. 데스크톱 앱(macOS·Windows)과 `npx @deepseek-ai/dsh web`으로 쓰며, 아직 개발자 미리보기 단계다.
  - 태그: 하네스 설계, 코딩 에이전트, MCP
  - 검색어: 딥시크 하네스, 딥시크
  - 링크: [GitHub](https://github.com/deepseek-ai/deepseek-harness) · [공식 사이트](https://www.deepseek.com/en/harness/) · [개발자 문서](https://deepseek-harness.github.io/deepseek-harness/) · [Cordis (바탕 프레임워크)](https://github.com/cordiverse/cordis) · [Cordis 논문](https://arxiv.org/abs/2608.25512) · [커뮤니티 플러그인 (GitHub 토픽)](https://github.com/topics/dsh-plugin)
- [deepseek-bot — DeepSeek Harness에 기억과 메신저 연결을 얹는 플러그인](docs/deepseek-bot.md) · 공개 2026-10-06 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: DeepSeek가 공개한 에이전트 하네스(DeepSeek Harness, dsh) 위에 대화 간 기억과 Slack·Discord·Telegram 연결만 가볍게 얹은 개인 제작 오픈소스 플러그인. 터미널에서 `dsh`만 치면 기억하는 상시 에이전트가 된다. macOS 전용, MIT.
  - 태그: 에이전트 메모리, 하네스 설계
  - 검색어: 딥시크봇, 메신저 게이트웨이
  - 링크: [GitHub](https://github.com/rlaope/deepseek-bot) · [설치 문서](https://github.com/rlaope/deepseek-bot/blob/master/docs/setup.md) · [DeepSeek Harness 저장소](https://github.com/deepseek-ai/deepseek-harness) · [DeepSeek Harness 공식 페이지](https://deepseek.com/harness)
- [dzhng/deep-research — 500줄 안쪽으로 만든 가장 단순한 딥 리서치 에이전트](docs/deep-research.md) · 공개 2025-02-04 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 질문 하나를 받아 검색, 읽기, 다음 질문 만들기를 되풀이한 뒤 마크다운 보고서를 써 주는 오픈소스 딥 리서치 에이전트. 탐색의 넓이와 깊이를 숫자로 정한다. 구조를 배우거나 내 것으로 고쳐 쓰기 좋게 500줄 안쪽을 목표로 한다. MIT 라이선스.
  - 태그: 웹 조사
  - 검색어: 심층 조사, 보고서 자동 작성, 오픈소스 에이전트, 재귀 탐색
  - 링크: [GitHub](https://github.com/dzhng/deep-research) · [Python 구현(커뮤니티)](https://github.com/Finance-LLMs/deep-research-python)
- [Craft Anything — 웹사이트·앱·게임이 어떻게 만들어졌는지 살펴보고 AI로 내 버전을 다시 만드는 도구](docs/craft-anything.md) · 공개 2026-10-31 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 대상(웹사이트, 앱, 게임)을 지정하고 원하는 것을 말하면, 원본을 조사하고 코딩 에이전트가 새 프로젝트를 만든 뒤 원본과 비교해 다듬는 오픈소스 도구. 순수 Rust 엔진에 도구 320개가 있고, 데스크톱 앱·CLI·MCP 서버로 쓴다. 기본은 원본 내부를 읽지 않는 클린룸 방식. 초기 알파.
  - 태그: 웹사이트 재현, 코딩 에이전트, 게임 제작
  - 검색어: 클론, 리버스 엔지니어링, 웹사이트 복제, 게임 복제
  - 링크: [GitHub](https://github.com/storytold/craft-anything) · [공식 사이트](https://getartcraft.com/apps/craft-anything) · [내려받기 (릴리스)](https://github.com/storytold/craft-anything/releases) · [한국어 README](https://github.com/storytold/craft-anything/blob/main/README.ko.md) · [현재 상태 문서](https://github.com/storytold/craft-anything/blob/main/docs/STATUS.md)

## 연구·논문 (3)

- [Ontology-RAG — 색인 때 LLM을 부르지 않고 문서 사이 연결을 찾는 연구](docs/ontology-rag.md) · 공개 2026-12-03 · 확인 2026-12-12 · 보관 2026-12-08
  - 요약: 문서와 주체 사이의 관계를 온톨로지로 묶어 여러 문서에 걸친 질문에 답하는 RAG 연구다. 저자는 색인 단계의 LLM 호출 없이 동작하는 두 검색 방식을 제안하고, 논문에서 자체 벤치마크 결과를 보고한다.
  - 태그: RAG, 지식 그래프, 벤치마크
  - 검색어: 멀티홉 검색, 검색 증강 생성, 출처 추적
  - 링크: [논문 (arXiv)](https://arxiv.org/abs/2612.05414) · [논문 HTML](https://arxiv.org/html/2612.05414)
- [State of AI Report 2026 — 연구·산업·정책·안전 연례 보고서](docs/state-of-ai-report-2026.md) · 공개 2026-10-08 · 확인 2026-12-12 · 보관 2026-12-02
  - 요약: Nathan Benaich와 Air Street Capital이 낸 244장 분량의 AI 연례 보고서다. 한 랩에서 측정한 모델 R&D 업무의 26%가 Claude 주도로 분류됐다는 수치는 인간 감독이 있는 내부 지표로, AI 연구 전반의 자동화율로 확대 해석할 수 없다.
  - 태그: AI 산업, 일의 변화
  - 검색어: AI 정책
  - 링크: [공식 보고서 및 탐색 페이지](https://www.stateof.ai/) · [원본 PDF](https://stateofai-pdfs.airstreet.workers.dev/State-of-AI-Report-2026.pdf) · [Anthropic R&D 데이터 설명](https://www.stateof.ai/2026-explore/data/research) · [연례 보고서 모음](https://press.airstreet.com/s/stateofai)
- [Retrieval as Reasoning (LLM-Wiki) — 문서를 위키로 엮어 에이전트가 돌아다니며 찾게 하는 검색 논문](docs/retrieval-as-reasoning-llm-wiki.md) · 공개 2026-05-25 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 문서를 조각내 임베딩으로 한 번 찾아오는 RAG 대신, 문서를 양방향 링크가 달린 위키 페이지로 미리 엮어 두고 에이전트가 검색·읽기·링크 따라가기 도구로 스스로 돌아다니며 근거를 모으게 하는 방법. 위키의 오류를 스스로 찾아 고치는 Error Book도 함께 제안한다. 텐센트 위챗 연구진의 arXiv 논문.
  - 태그: RAG, 지식 관리, 벤치마크
  - 검색어: 에이전트 검색, 멀티홉 질의응답
  - 링크: [논문 (arXiv)](https://arxiv.org/abs/2605.25480) · [논문 HTML 판](https://arxiv.org/html/2605.25480) · [논문 PDF](https://arxiv.org/pdf/2605.25480)

## 프롬프트·컨텍스트 (6)

- [포테토의 프롬프트 팁 — 대안을 넓히고 실제로 확인하기](docs/poteto-prompt-tips.md) · 공개 2026-11-29 · 확인 2026-12-12 · 보관 2026-12-01
  - 요약: Lauren Tan의 짧은 프롬프트 두 개를 살펴봅니다. 에이전트에게 대안을 넓게 찾게 한 뒤 테스트와 측정값으로 주장을 확인하는 방법입니다.
  - 태그: 프롬프트 설계, 코드 품질, 코딩 에이전트
  - 검색어: 경험적 검증
  - 링크: [포테토의 첫 게시물 (X 미러)](https://twiscan.com/en/x/poteto/2126754224843473374) · [포테토의 게시물 타임라인](https://potibo.dev/en/updates) · [X 프로필](https://x.com/poteto)
- [Swagger → SDK → 프런트엔드 한 번에 — Swagger를 AI의 컨텍스트이자 하네스로 쓰는 방법 (Nestia)](docs/swagger-sdk-ai-frontend.md) · 공개 2026-04-15 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 백엔드에 잘 쓴 Swagger 문서가 있으면 그것을 타입이 있는 SDK로 바꿔 AI에게 주라는 글. SDK가 맥락(타입·주석), 제약(컴파일 오류), 검증(서버 없는 목업)을 한꺼번에 제공해, 쇼핑몰 프런트엔드 전체를 프롬프트 하나로 만들었다고 주장한다.
  - 태그: 프런트엔드, API 연동, 컨텍스트 관리
  - 검색어: OpenAPI, 컨텍스트 엔지니어링
  - 링크: [원문(dev.to)](https://dev.to/samchon/nestia-well-designed-backend-fully-automated-frontend-development-45d9) · [데모 저장소(samchon/shopping)](https://github.com/samchon/shopping) · [프런트엔드용 프롬프트(CLAUDE.md)](https://github.com/samchon/shopping/blob/master/packages/frontend/CLAUDE.md) · [Nestia GitHub](https://github.com/samchon/nestia) · [Nestia Editor 문서](https://nestia.io/docs/swagger/editor)
- [Claude Fable 5.2 — 코드 관리를 맡기면 중복을 더 줄일까](docs/fable-5-2-code-ownership-prompt.md) · 공개 2026-11-09 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: Anthropic의 작은 코딩 과제 실험에서 Claude Fable 5.2에 장기 유지보수를 맡기자 중복을 공통 함수로 합친 비율이 높아졌습니다. 출력량과 요청 밖의 변경도 함께 늘었습니다.
  - 태그: 프롬프트 설계, 코드 품질, 코딩 에이전트
  - 검색어: 코드 소유권, 코드베이스 소유, 중복 코드 정리
  - 링크: [문서 (해당 대목)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#say-who-owns-the-code) · [문서 (Prompting Claude Fable 5.2 전체)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · [문서 (Claude Fable 5.2 모델 소개)](https://platform.claude.com/docs/en/models/fable-5-2/overview)
- [Awesome DESIGN.md — 유명 사이트의 디자인 시스템을 DESIGN.md로 모아 둔 저장소](docs/awesome-design-md.md) · 공개 2026-03-31 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: VoltAgent가 사이트별 색, 글꼴, 간격, 컴포넌트 규칙을 DESIGN.md로 정리했습니다. 예시에서 팀에 맞는 규칙을 고르고 실제 화면으로 검토하는 방법을 다룹니다.
  - 태그: 디자인 시스템, 프런트엔드
  - 검색어: 디자인 토큰, 바이브 디자인, UI 생성
  - 링크: [GitHub](https://github.com/VoltAgent/awesome-design-md) · [공식 사이트](https://getdesign.md/) · [DESIGN.md 형식 문서(Google Stitch)](https://stitch.withgoogle.com/docs/design-md/overview/)
- [추론 유지와 압축 — GPT-5.6 Sol의 ARC-AGI-3 공개 세트 실험](docs/arc-agi-3-retained-reasoning-compaction.md) · 공개 2026-07-29 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: OpenAI는 같은 GPT-5.6 Sol로 추론 유지와 압축 방식을 바꿨을 때 ARC-AGI-3 공개 세트 점수가 13.3%에서 38.3%로 올랐다고 보고했습니다. 차이는 25%포인트입니다.
  - 태그: 컨텍스트 관리, 벤치마크, 하네스 설계
  - 링크: [OpenAI 발표 글](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores/) · [압축(compaction) 문서](https://developers.openai.com/api/docs/guides/compaction) · [ARC-AGI-3 공개 게임](https://arcprize.org/tasks)
- [andrej-karpathy-skills — Karpathy의 관찰을 네 가지 원칙으로 옮긴 CLAUDE.md 한 장](docs/andrej-karpathy-skills.md) · 공개 2026-01-27 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: Andrej Karpathy가 지적한 LLM 코딩의 흔한 실수(멋대로 가정, 과한 설계, 상관없는 코드 건드리기)를 막으려고 네 가지 원칙을 CLAUDE.md 파일 하나에 적어 둔 저장소. 프로젝트에 파일을 넣거나 Claude Code 플러그인으로 설치한다. Cursor 규칙 파일도 들어 있다.
  - 태그: 코드 품질, 코딩 에이전트, 프롬프트 설계
  - 검색어: 카파시, 코딩 지침, 에이전트 규칙, 최소 수정, 과잉 설계 방지
  - 링크: [GitHub](https://github.com/multica-ai/andrej-karpathy-skills) · [CLAUDE.md 원문](https://github.com/multica-ai/andrej-karpathy-skills/blob/main/CLAUDE.md) · [Cursor 안내 문서](https://github.com/multica-ai/andrej-karpathy-skills/blob/main/CURSOR.md) · [바탕이 된 Karpathy의 X 글](https://x.com/karpathy/status/2015883857489522876)

## 활용 사례 (1)

- [웹앱 배포 가이드 — 서비스 선택부터 GitHub와 Vercel 연동 확인까지](docs/vibe-coding-deploy-options.md) · 공개 시기 미확인 · 확인 2026-12-12 · 보관 2026-11-11
  - 요약: 정적 사이트, 서버가 필요한 앱, 회원별 데이터를 저장하는 앱의 배포 조건을 비교합니다. GitHub에 올린 변경이 Vercel 운영 주소까지 반영됐는지 확인하는 방법도 다룹니다.
  - 태그: 배포·호스팅, 비용 비교
  - 검색어: 무료 요금제
  - 링크: [Vercel 요금](https://vercel.com/pricing) · [Railway 요금](https://railway.com/pricing) · [Render 요금](https://render.com/pricing) · [Vercel과 GitHub 연동](https://vercel.com/docs/git/vercel-for-github)
