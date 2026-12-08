---
title: Game-Anything — 배울 내용을 코딩 에이전트와 플레이 가능한 게임으로 만들기
category: 에이전트·하네스
tags: [Game-Anything, HKUDS, 게임 기반 학습, 교육, 브라우저 게임, 코딩 에이전트, 게임 생성, 에이전트 학습]
date: 2026-12-08
released: 2026-12-06
checked: 2026-12-07
summary: 배울 개념을 설명하면 코딩 에이전트가 그 규칙을 실제 플레이에 넣은 브라우저 게임을 만드는 공개 프로젝트다. 게임 플레이에서 적용·피드백·재시도를 반복하고, 별도 API를 통해 AI 에이전트도 같은 게임 환경에서 연습할 수 있게 한다.
origin: https://github.com/HKUDS/Game-Anything
links:
  - GitHub 저장소 | https://github.com/HKUDS/Game-Anything
  - 공식 GameHub | https://agx.cool
  - 빠른 시작 | https://github.com/HKUDS/Game-Anything#quick-start
  - 라이선스 | https://github.com/HKUDS/Game-Anything/blob/main/LICENSE
---

## 한눈에 보기

HKUDS의 Game-Anything은 학습 목표를 플레이 가능한 인터랙티브 게임으로 바꾸는 코딩 에이전트용 하네스와 스킬 모음이다. 정렬 알고리즘, 음악 이론, 법정 증거 판별 같은 개념을 게임 규칙과 선택 결과에 담아, 사용자가 해 보고 결과를 확인한 뒤 다시 시도하도록 설계했다.

저장소는 2026-12-06 첫 공개를 기록한다. 캡처는 2026-12-07 자료이며 저장소 변경 사항은 2026-12-08 확인했다. 라이선스는 MIT다.

## 핵심 내용

만드는 과정은 학습 주제 선택 → 게임 규칙을 정하는 설계 → 코딩 에이전트가 빌드 → 직접 플레이 → 피드백 반영의 반복이다. 저장소는 에이전트가 게임의 목적과 규칙을 이해했는지, 게임이 실행되는지 등을 점검하는 `ga verify` 같은 도구를 제공한다.

사용자는 브라우저에서 게임을 하고, 에이전트는 같은 규칙의 API를 통해 게임 플레이를 연습할 수 있다. 다만 이 두 사용 흐름은 구분된다. 사람이 배우는 게임 제작이 곧 모델 학습이나 강화학습 성능 향상을 자동 보장하지는 않는다.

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
