---
title: Claude Fable 5.2 — 코드 관리 지시에 따른 중복 코드 감소 효과 비교
category: 프롬프트·컨텍스트
tags: [프롬프트 설계, 코드 품질, 코딩 에이전트]
keywords: [코드 소유권, 코드베이스 소유, 중복 코드 정리]
date: 2026-11-11
released: 2026-11-09
checked: 2026-12-12
summary: Anthropic의 작은 코딩 과제 실험에서 Claude Fable 5.2에 장기 유지보수를 맡기자 중복을 공통 함수로 합친 비율이 높아졌습니다. 출력량과 요청 밖의 변경도 함께 늘었습니다.
cover: img/fable-5-2-code-ownership-prompt/ownership.png
links:
  - 문서 (해당 대목) | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#say-who-owns-the-code
  - 문서 (Prompting Claude Fable 5.2 전체) | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2
  - 문서 (Claude Fable 5.2 모델 소개) | https://platform.claude.com/docs/en/models/fable-5-2/overview
---

## 한눈에 보기

Claude Fable 5.2에 기존 코드를 장기적으로 관리할 책임과 설계 재량을 주면 중복을 합치는 빈도가 높아졌다고 Anthropic은 설명합니다. 같은 실험에서 출력 토큰과 요청 밖의 변경도 늘었습니다. 공개일은 [모델 소개](https://platform.claude.com/docs/en/models/fable-5-2/overview)에 적힌 2026-11-09입니다. 문서의 이 절이 처음 올라온 날은 확인하지 못했습니다.

![Anthropic이 제시한 장기 유지보수와 설계 책임 문장](img/fable-5-2-code-ownership-prompt/ownership.png)

## 핵심 내용

### 같은 작은 코딩 과제에서 달라진 것

[Anthropic의 실험 설명](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#say-who-owns-the-code)에 따르면 소유권을 명시하지 않으면 기존 구조에 코드를 더하는 경향이 있었습니다. 설계 책임을 맡긴 조건에서는 같은 일을 하는 코드를 공통 함수로 모으는 경우가 늘었습니다.

| 관찰한 항목 | 소유권을 언급하지 않음 | 장기 유지보수와 설계 책임을 맡김 |
|---|---|---|
| 중복을 공통 함수로 합친 실행 비율 | 10% 미만 | 약 75% |
| 출력 토큰 | 기준 | 약 70~80% 증가 |

위 수치는 2026-12-12에 읽은 문서 기준입니다. 11월 11일 캡처에는 통합 비율이 약 절반, 출력량이 약 1.5배로 나옵니다. 두 자료가 같은 시험을 집계했는지 알 수 없어 시기별 성능 변화로 해석하기 어렵습니다.

## 써 보려면

두 화면에서 같은 날짜 변환 함수를 따로 관리한다면 다음처럼 요청할 수 있습니다.

> 이 코드의 장기 유지보수와 설계를 맡아 주세요. 두 화면에 중복된 날짜 변환 로직을 정리하고, 기존 표시 형식과 시간대 처리는 유지해 주세요. 변경 전후에 같은 입력으로 결과를 비교해 주세요.

빈 날짜, 월말, 자정 직전 값을 두 화면에 넣어 봅니다. 결과가 달라지면 함수 이름이 같아도 업무 규칙이 달랐을 수 있습니다.

## 눈여겨볼 점

저자는 테스트와 문서 추가 외에 기존 기능의 동작까지 바뀐 실행도 있었다고 밝힙니다. 변경 요약에서 빠질 수 있는 부분이므로 실제 차이와 실패한 테스트를 함께 확인하세요. 위 비율로 대규모 저장소의 성공률이나 전체 비용을 추정할 수는 없습니다.

## 출처

- [Anthropic, Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) — 소유권 지시 문구, 실험 범위, 출력량과 부작용.
- 처음 참고한 자료는 Threads 캡처입니다(2026-11-11).
- [Anthropic이 제시한 장기 유지보수와 설계 책임 문장](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#say-who-owns-the-code) — 이미지의 별도 이용 조건은 확인하지 못했습니다.
