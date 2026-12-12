---
title: canvas-design — 콘셉트에서 포스터를 설계하는 Anthropic 스킬
category: 스킬·플러그인·MCP
tags: [그래픽 디자인]
keywords: [캔버스 디자인, 디자인 철학]
date: 2026-12-02
released: 2025-10-16
checked: 2026-12-12
summary: Anthropic의 포스터 제작 스킬입니다. 야간 철도 전시를 예로 들어 색과 여백에 관한 규칙을 세우고 PNG·PDF로 옮기는 과정을 설명합니다.
cover: img/canvas-design/design-philosophy.png
links:
  - GitHub 저장소 | https://github.com/anthropics/skills
  - canvas-design 안내 | https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md
  - 라이선스 | https://github.com/anthropics/skills/blob/main/skills/canvas-design/LICENSE.txt
---

## 한눈에 보기

Anthropic의 `canvas-design`은 포스터나 정적인 그림을 PNG·PDF로 만드는 스킬입니다. 먼저 작품에서 반복할 시각 규칙을 글로 정하고, 그 규칙에 맞춰 화면을 구성합니다. [기존 경로의 첫 커밋](https://github.com/anthropics/skills/commit/83291af582d21f5418854fa628a76686203c2f7a)은 2025-10-16입니다.

![Anthropic의 canvas-design 작업 지침 중 시각 규칙을 정하는 단계](img/canvas-design/design-philosophy.png)

## 핵심 내용

### 포스터 한 장을 만드는 두 단계

[스킬 안내](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md)는 먼저 형태, 색, 여백, 글자의 관계를 설명하는 Markdown 문서를 쓰도록 합니다. 다음 단계에서는 그 문서를 바탕으로 실제 이미지를 만듭니다. 예를 들어 야간 철도 전시를 알리는 포스터라면 다음처럼 정할 수 있습니다.

| 정할 내용 | 화면에 옮기는 방법 |
|---|---|
| 심야에 드문드문 지나가는 열차 | 어두운 바탕에 가는 평행선을 띄엄띄엄 배치합니다. |
| 한 번의 환승 | 선이 만나는 지점 한 곳에만 노란색을 씁니다. |
| 관람객이 기억할 정보 | 전시명은 교차점 가까이에, 날짜와 장소는 아래쪽에 모읍니다. |

### 시안이 비슷해 보일 때

두 번째 시안을 요청할 때는 첫 문서에서 규칙 하나만 바꿔 봅니다. 교차점 대신 노선 사이의 빈 공간을 중심에 두면 같은 주제와 색을 유지하면서 구도 차이를 비교할 수 있습니다.

## 써 보려면

스킬을 사용할 수 있는 환경에서 주제, 꼭 들어갈 문구, 출력 크기와 형식을 지정합니다. 예를 들어 “야간 철도 전시를 알리는 A3 세로 포스터를 만들어 주세요. 시각 규칙을 먼저 Markdown으로 정리하고 인쇄용 PDF를 만들어 주세요”라고 요청합니다.

## 눈여겨볼 점

- 작은 미리보기에서 전시명이 먼저 읽히는지, 실제 크기에서 한글 글리프와 날짜가 온전한지 확인합니다.
- PNG는 결과를 공유하기 좋습니다. 문구를 나중에 편집해야 한다면 원본 제작 파일과 글꼴 사용 조건도 함께 확보하세요.

## 출처

- [Anthropic Skills](https://github.com/anthropics/skills) 및 [canvas-design 원문](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md) — 작업 순서와 출력 형식. 철도 전시는 설명을 위한 예시입니다.
- [스킬의 라이선스](https://github.com/anthropics/skills/blob/main/skills/canvas-design/LICENSE.txt) — Apache-2.0.
- [Anthropic의 canvas-design 작업 지침 중 시각 규칙을 정하는 단계](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md) — 프로젝트는 Apache-2.0 라이선스를 따릅니다. 이미지의 별도 이용 조건은 확인하지 못했습니다.
