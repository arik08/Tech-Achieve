---
title: Game-Anything — 배울 내용을 플레이할 수 있는 게임으로 만들기
category: 에이전트·하네스
tags: [게임 제작, 학습 도구, 코딩 에이전트]
keywords: [게임 기반 학습, 에이전트 학습]
date: 2026-12-08
released: 2026-12-06
checked: 2026-12-12
summary: 배우고 싶은 개념을 설명하면 코딩 에이전트가 그 규칙을 넣은 브라우저 게임을 만든다. 사람은 직접 플레이하며 익히고, AI 에이전트는 같은 게임 환경에서 별도로 연습할 수 있다.
cover: img/game-anything/cover-wall.webp
origin: https://github.com/HKUDS/Game-Anything
links:
  - GitHub 저장소 | https://github.com/HKUDS/Game-Anything
  - 공식 GameHub | https://agx.cool
  - 빠른 시작 | https://github.com/HKUDS/Game-Anything#quick-start
  - 라이선스 | https://github.com/HKUDS/Game-Anything/blob/main/LICENSE
---

## 한눈에 보기

HKUDS의 Game-Anything은 배우고 싶은 내용을 플레이할 수 있는 브라우저 게임으로 만드는 코딩 에이전트 도구입니다. 정렬 방법, 음악 이론, 법정 증거 판별처럼 주제에 맞는 규칙을 게임에 넣고, 선택에 따라 결과가 달라지게 합니다.

저장소는 2026-12-06 첫 공개를 기록합니다. 캡처는 2026-12-07 자료이며, 변경 사항은 2026-12-08 확인했습니다. 라이선스는 MIT입니다.

![Game-Anything으로 만든 게임 예시 모음](img/game-anything/cover-wall.webp)

Game-Anything 공식 저장소의 게임 이미지 모음입니다.

## 핵심 내용

### 배울 개념을 게임 규칙으로 옮깁니다

학습 주제를 정하면 코딩 에이전트가 규칙과 화면을 만들고, 사용자는 직접 플레이하며 적용해 봅니다. 선택에 따라 결과를 확인하고, 다시 플레이하거나 에이전트에게 게임을 고쳐 달라고 할 수 있습니다.

저장소는 실행 여부와 게임 규칙 등을 확인하는 `ga verify` 도구도 제공합니다. 게임은 사람이 학습하는 용도로 쓸 수도 있고, 별도의 API로 AI 에이전트가 같은 규칙 안에서 연습하게 할 수도 있습니다. 두 사용 방식은 구분됩니다.

### 분수 게임은 무엇을 검증해야 할까

목표를 “같은 크기의 분수를 알아본다”로 정하고, 1/2과 같은 값인 2/4 발판을 밟으면 통과하는 게임을 만들어 봅니다. 먼저 일시정지와 재시작을 시험합니다. 그다음 정답 발판의 위치를 바꿔도 2/4가 통과되고 1/4는 실패하는지 확인합니다. 조작 검사만 통과하면 분수 판정 오류가 남을 수 있습니다.

## 써 보려면

공식 저장소는 Node.js 20.10 이상에서 설치와 실행을 안내한다. 가장 짧은 시작 경로는 저장소를 내려받아 의존성을 설치하고 CLI 도움말을 확인하는 것이다.

```bash
git clone https://github.com/HKUDS/Game-Anything.git game-anything
cd game-anything
npm install
node harness/cli/ga.mjs --help
```

이후 `ga init`으로 템플릿에서 게임을 만들고 `ga serve`로 미리 보며, `ga verify`로 점검한다. 2026-12-07 기준 첫 커뮤니티 기여와 Windows 템플릿 빌드 지원이 저장소 변경 내역에 기록됐다.

## 눈여겨볼 점

- 저장소가 갓 공개된 프로젝트이므로 설치 도구, 지원 에이전트, 템플릿과 검증 범위가 빠르게 변할 수 있다.
- 교육 효과는 게임이 다루는 지식과 규칙의 정확성에 달려 있다. 프로젝트는 `design/knowledge.json`에 근거를 기록하고 검증하도록 안내하지만, 실제 교육 결과는 교사나 학습자가 따로 확인해야 한다.
- `ga verify`는 프로젝트의 정해진 점검 항목을 자동 확인하는 도구이며, 모든 기기와 학습 목표에 대한 교육적 적합성을 증명하지 않는다.

## 출처

- [HKUDS/Game-Anything README](https://github.com/HKUDS/Game-Anything) — 작동 흐름, 도구, 예제와 지원 환경.
- [게임 생성 빠른 시작](https://github.com/HKUDS/Game-Anything#quick-start) — 설치 및 첫 게임 실행.
- [GameHub](https://agx.cool) — 공개 게임 탐색 및 플레이 안내.
- [Game-Anything 게임 모음](https://github.com/HKUDS/Game-Anything) — 프로젝트는 MIT 라이선스를 따릅니다. 이미지의 별도 이용 조건은 확인하지 못했습니다.
