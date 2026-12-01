---
title: canvas-design — 콘셉트에서 포스터를 설계하는 Anthropic 스킬
category: 스킬·플러그인·MCP
tags: [canvas-design, 캔버스 디자인, 포스터, 이미지 생성, Anthropic, 디자인 철학, Claude]
date: 2026-12-02
checked: 2026-11-24
summary: Anthropic의 공개 스킬로, 먼저 시각 철학을 문장으로 정하고 형태·공간·색·구성을 통해 정적인 그림이나 포스터로 표현한다. 매번 비슷한 중앙 제목과 흐릿한 배경이 나오는 문제를 콘셉트 단계부터 줄이려는 접근이다.
cover: img/canvas-design/github-preview.png
links:
  - GitHub 저장소 | https://github.com/anthropics/skills
  - canvas-design 안내 | https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md
  - 라이선스 | https://github.com/anthropics/skills/blob/main/LICENSE.txt
---

## 한눈에 보기

`canvas-design`은 포스터, 예술 작품, 기타 정적 시각물을 만드는 데 쓰는 Anthropic의 Agent Skill이다. 공개된 안내는 결과를 PNG나 PDF로 만들고, 실제 이미지 생성에 앞서 작품이 따를 시각 철학을 Markdown으로 정하도록 한다. 이 안내 파일의 공개 시기는 첫 커밋 기록을 확인하지 못했다.

## 핵심 내용

일반적인 포스터 프롬프트는 텍스트, 배경, 배치를 한 번에 요청하기 쉽다. 이 스킬의 흐름은 먼저 작품의 중심 개념을 짧은 철학으로 정하고, 그 철학을 형태·공간·색·이미지·그래픽에 옮긴 다음 캔버스에서 표현하도록 유도한다. 정보 전달을 긴 문장에 맡기기보다 시각적 위계와 구성으로 전달하자는 방식이다.

따라서 매번 중앙에 큰 제목을 놓는 대신, 메시지에 맞춰 레이아웃·색상·이미지의 관계를 새로 정하게 할 수 있다. 다만 스킬 파일 자체가 반복적인 장인정신 표현과 텍스트 최소화를 강하게 요구하므로, 제품 포스터처럼 정보량이 많거나 읽기 쉬운 글이 중요한 작업에는 이를 그대로 따르지 말고 목적에 맞게 지침을 조정해야 한다.

## 써 보려면

Claude Code 등 Agent Skills를 지원하는 도구에 저장소의 `skills/canvas-design` 폴더를 설치한다. 사용자 요청으로 주제와 필요한 문구를 정하고, 그에 맞는 시각 철학을 만든 다음 PNG 또는 PDF 결과물을 생성한다. 세부 설치 방법은 저장소의 README와 스킬 파일을 확인한다.

## 눈여겨볼 점

- 이 스킬은 포스터 제작용 작업 지침이지, 디자인 파일 편집기나 일반 UI 컴포넌트 라이브러리가 아니다.
- 스킬에 포함된 예시·문구·미학 요구는 Anthropic의 방법론이다. 사용자가 준 브랜드 규칙, 접근성, 필수 문구가 우선한다.
- 2026-11-24 캡처의 게시물은 반복되는 AI 포스터의 문제와 콘셉트 선행 방식을 소개한다. GitHub의 기능 설명은 2026-12-02에 다시 확인했다.

## 출처

- [Anthropic Skills 저장소의 canvas-design 안내](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md) — 출력 형식과 철학을 먼저 정하는 절차를 확인했다.
- [저장소 변경 이력](https://github.com/anthropics/skills/commits/main/skills/canvas-design/SKILL.md) — 파일의 공개 이력을 확인했다.
- [라이선스](https://github.com/anthropics/skills/blob/main/LICENSE.txt) — 배포 조건은 사용 전에 원문을 확인한다.
