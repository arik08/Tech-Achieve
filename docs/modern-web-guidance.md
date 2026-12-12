---
title: Modern Web Guidance — 코딩 에이전트에게 최신 웹 표준 사용법을 넣어 주는 Google Chrome 팀의 스킬
category: 스킬·플러그인·MCP
tags: [프런트엔드, 코딩 에이전트, 컨텍스트 관리]
keywords: [웹 베스트 프랙티스, 에이전트 스킬, 브라우저 호환성, 레거시 코드 현대화]
date: 2026-11-15
released: 2026-01-27
checked: 2026-12-12
summary: 코딩 에이전트가 학습 데이터의 낡은 웹 코드 패턴 대신 최신 브라우저 기능(뷰 전환, 컨테이너 쿼리, 앵커 위치 지정, Popover 등)을 쓰도록, 기능별 안내문을 찾아 컨텍스트에 넣어 주는 스킬·CLI. Google Chrome 팀이 Edge·Firefox·MDN 팀과 함께 관리. Claude Code·Codex·Antigravity 등에 설치, Apache-2.0.
cover: img/modern-web-guidance/guidance.png
origin: https://github.com/GoogleChrome/modern-web-guidance-src
links:
  - GitHub (소스) | https://github.com/GoogleChrome/modern-web-guidance-src
  - GitHub (배포판 스킬) | https://github.com/GoogleChrome/modern-web-guidance
  - 공식 문서 | https://developer.chrome.com/docs/modern-web-guidance
  - 평가 대시보드 | https://googlechrome.github.io/modern-web-guidance-src/
  - npm | https://www.npmjs.com/package/modern-web-guidance
---

## 한눈에 보기

- 코딩 에이전트에게 **최신 웹 플랫폼 기능을 어떻게 써야 하는지** 알려 주는 스킬과 CLI입니다. 에이전트가 필요할 때 기능별 안내문(가이드)을 검색해 자기 컨텍스트에 불러옵니다.
- 저장소는 GoogleChrome 조직에 있습니다. README에는 Google Chrome, Microsoft Edge, Mozilla Firefox, MDN 팀이 웹 개발자 커뮤니티와 함께 관리한다고 적혀 있습니다.
- 공개 시기는 소스 저장소 생성일 2026-01-27을 기준으로 적었습니다. 저장소의 첫 커밋("proof-of-concept")은 2025-12-11이고, npm 패키지 첫 등록은 2026-04-30, 최신 버전은 **v1.0.0(2026-11-10)**입니다.
- 별 수(2026-11-15 조회): 소스 저장소 `modern-web-guidance-src` 6,025개(포크 402개), 실제로 설치하는 배포판 저장소 `modern-web-guidance` 15,152개(포크 550개). 받은 캡처에는 소스 저장소가 2,317개로 나옵니다.

![Chrome 개발자 문서의 Modern Web Guidance 소개 그림](img/modern-web-guidance/guidance.png)

## 핵심 내용

### 왜 만들었나

README의 설명은 이렇습니다. LLM 학습 데이터에는 오래된 웹 코드가 압도적으로 많습니다. 그래서 에이전트는 이제 브라우저 기능 하나로 되는 일도 무거운 JavaScript로 짜는 경우가 많습니다. 모델이 API 이름을 알더라도 실제 서비스 수준의 최신 사용 예는 부족합니다. Modern Web Guidance는 전문가가 다듬은 안내문을 필요할 때만 에이전트 컨텍스트에 넣어 이 빈틈을 메운다는 것입니다.

중점을 두는 것은 세 가지입니다.

- **최신 브라우저 API**: 모델이 자주 잘못 쓰는 API를 바르게 쓰게 합니다.
- **성능·접근성**: 브라우저가 최적화하고 접근성을 기본으로 갖춘 플랫폼 기능을 먼저 씁니다.
- **가벼운 대체 코드**: 무거운 폴리필이나 옛 라이브러리 대신 상황에 맞는 짧은 대체 코드(50줄 미만)나 조건부로 불러오는 폴리필을 씁니다.

### 다루는 범위

README 기준 **웹 기능 280개**를 다룹니다(CSS·레이아웃 147개, HTML·DOM 38개, JavaScript·API 95개, 2026-12-12 조회). 분야로 나누면 이렇습니다.

| 분야 | 예 |
|---|---|
| 사용자 경험 | 뷰 전환(View Transitions), 등장·퇴장 애니메이션, 패럴랙스 스크롤, `scrollbar-color` |
| CSS 레이아웃 | 컨테이너 쿼리, `subgrid`, `oklch` 같은 새 색 공간, 줄바꿈 조정 |
| 성능 | 즉시 미리 불러오기, INP 진단, `scheduler.yield`로 작업 나누기 |
| 폼·UI | 앵커 위치 지정(툴팁), Popover API, 대화상자, `:user-invalid` 검증 |
| 접근성 | 스크린 리더·키보드 조작, 콘텐츠 탐색 |
| 내장 AI | 브라우저 안의 번역·요약·언어 감지 API |

안내문에는 이런 내용도 들어 있습니다.

- 숨은 제약(예: `fetchLater()`의 64KB 한도, macOS 전용 스크롤바 동작)
- **Baseline** 프로젝트의 호환성 데이터. 브라우저 지원 상황에 맞춰 판단하게 합니다.
- 실험 단계 기능 잠금. Origin Trial API나 막 나온 단일 엔진 기능("volatile")은 검색에는 나오지만, 프로젝트의 `.mwgrc` 파일에서 허용해야 본문을 불러옵니다.

추가 스킬 팩으로 **Chrome 확장 프로그램용**(`chrome-extensions`: Manifest V3, 백그라운드 워커, Chrome 웹 스토어 등록)이 있습니다. 설치할 때 `--choose`로 고릅니다.

### 동작 방식

1. 웹 관련 작업이 들어오면 에이전트가 `modern-web-guidance` 스킬을 켭니다.
2. 에이전트가 `modern-web-guidance search "<질의>"`를 실행합니다. 내장된 임베딩 모델과 BM25 검색으로 **로컬에서** 맞는 가이드를 찾습니다. 네트워크 호출이나 API 키는 필요 없습니다.
3. `modern-web-guidance retrieve <가이드-id>`로 가이드를 받아 코드 패턴, 주의점, 대체 코드를 컨텍스트에 넣습니다.

스킬 자체의 설명은 약 205토큰으로 작고, 본문은 필요할 때만 불러옵니다. README는 모델이 이미 잘 아는 내용은 평가 결과를 보고 잘라 내 토큰을 아낀다고 설명합니다.

### 효과를 재는 방법

실제 웹앱 두 개(`daily-grind`, `devtools-times`)에 "이미지를 더 빨리 뜨게 해 줘"처럼 **API 이름을 말하지 않는 요청**을 주고, Playwright로 결과를 채점합니다. 채점기는 모범 답안에서 100% 통과, 수정 전 앱에서 100% 실패해야 쓸 수 있습니다. 같은 과제를 가이드 없이, 그리고 가이드를 붙여서 풀게 해 통과율을 비교합니다.

README에 실린 최근 결과(2026-11-08 실행분):

| 에이전트·모델 | 과제 / 검사 항목 | 가이드 없음 → 있음 |
|---|---|---|
| antigravity_cli (gemini-4-argon) | 214 / 1673 | 58% → 94% (+36%p) |
| codex_cli (gpt-6.1-sol) | 215 / 1795 | 54% → 82% (+28%p) |
| claude_code (opus-5-5) | 215 / 1801 | 57% → 88% (+31%p) |

에이전트별·가이드별 자세한 결과는 [평가 대시보드](https://googlechrome.github.io/modern-web-guidance-src/)에서 볼 수 있습니다.

### 좁은 사이드바에서 카드가 깨진다면

넓은 모니터에서도 사이드바에 넣은 카드는 좁습니다. 화면 너비에만 맞춰 제목과 그림을 나란히 놓으면 제목이 한두 글자씩 줄바꿈될 수 있습니다. 부모 영역에 `container-type: inline-size`를 지정하고 `@container`로 카드 배치를 바꿔 보세요. 같은 카드를 본문과 사이드바에 동시에 넣으면 두 너비에서 의도대로 전환되는지 바로 보입니다.

## 써 보려면

설치 마법사(권장):

```bash
npx modern-web-guidance@latest install
```

설치하지 않고 먼저 써 보기:

```bash
npx modern-web-guidance@latest search "animate a dialog modal backdrop"
npx modern-web-guidance@latest retrieve "animate-to-from-top-layer"
npx modern-web-guidance@latest legacy-scan .
```

마지막 명령(`legacy-scan`)은 프로젝트에서 현대화할 만한 옛 패턴을 찾아 줍니다.

Claude Code 플러그인으로 설치하기:

```text
/plugin marketplace add GoogleChrome/modern-web-guidance
/plugin install modern-web-guidance@googlechrome
```

이 밖에 `npx skills add GoogleChrome/modern-web-guidance`(Vercel Skills CLI), `gh skill install`, Google Antigravity, GitHub Copilot CLI, OpenAI Codex, Grok Build CLI, Kimi Code용 설치 명령이 README에 있습니다. 업데이트는 `npx modern-web-guidance@latest update`로 합니다.

- 라이선스: 코드는 Apache-2.0, `guides/` 아래 안내문은 CC-BY 4.0입니다. 일부 내용은 MDN과 W3C·WHATWG·IETF 명세에서 가져왔다고 밝힙니다.
- 실제로 설치하는 곳은 배포판 저장소 `GoogleChrome/modern-web-guidance`입니다. 캡처의 `-src` 저장소는 가이드 작성, 보정, 평가에 쓰는 원본입니다.

## 눈여겨볼 점

- **사용 정보 수집이 기본으로 켜져 있습니다.** 설치 수, 호출한 에이전트 이름, 불러온 가이드 ID, 에이전트가 만든 검색어를 Google이 익명으로 모읍니다. README는 사용자가 쓴 프롬프트 원문은 모으지 않는다고 합니다. 끄려면 셸 설정에 `export DISABLE_TELEMETRY=1`을 넣습니다.
- README에 따르면, Claude Code 기본 마켓플레이스(`claude-plugins-official`)로 설치한 경우는 Anthropic이 10월 12일부터 외부 플러그인 갱신을 멈춰 `v0.0.194`에 머뭅니다. 이 경우 `googlechrome` 마켓플레이스로 바꿔 설치하라고 안내합니다. 이 주장은 README와 거기 연결된 이슈로만 봤고, Anthropic 쪽 발표는 확인 못 함.
- 위 평가 수치는 프로젝트가 직접 만든 과제와 채점기로 잰 것입니다. 다른 곳에서 독립적으로 검증한 결과는 확인 못 함.
- 설치 명령이 `npx ...@latest`라서 실행할 때마다 최신 패키지를 받습니다. 내용이 최신으로 유지되는 대신, 버전을 고정하고 싶으면 따로 정해야 합니다.

## 출처

- [GoogleChrome/modern-web-guidance-src README](https://github.com/GoogleChrome/modern-web-guidance-src) — 목적, 관리 주체, 다루는 기능 수, 동작 방식, 설치·업데이트 방법, 평가 방식과 최근 결과, 스킬 팩, 사용 정보 수집, 라이선스 (2026-11-15 조회)
- 소스 저장소 git 이력 — 첫 커밋 2025-12-11, v1.0.0 태그 2026-11-10
- GitHub 검색 API — 두 저장소의 생성일(소스 2026-01-27, 배포판 2026-03-23), 별·포크 수, 라이선스 (2026-11-15 조회)
- [npm 레지스트리 modern-web-guidance](https://registry.npmjs.org/modern-web-guidance) — 첫 등록 2026-04-30, 당시 버전 1.0.0(2026-11-10), Apache-2.0
- [Chrome for Developers: Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance) — 소개 문구, 설치 방법, 대표 이미지
- [평가 대시보드](https://googlechrome.github.io/modern-web-guidance-src/) — 주소가 열리는 것만 확인
- 처음 참고한 자료는 Threads 캡처입니다(2026-11-15).
- 처음 참고한 유튜브 영상은 캡처 날짜 확인 못 함.
- [Chrome 개발자 문서의 Modern Web Guidance 소개 그림](https://developer.chrome.com/docs/modern-web-guidance) · [원본 파일](https://developer.chrome.com/static/docs/modern-web-guidance/image/dtfa-hero_1440.png) — 프로젝트는 Apache-2.0 라이선스를 따릅니다. 이미지의 별도 이용 조건은 확인하지 못했습니다.
