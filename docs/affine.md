---
title: AFFiNE — 한 문서에서 회의록 작성과 화이트보드 작업
category: 개발 도구
tags: [지식 관리, 시각화, MCP]
keywords: [어파인, AFFiNE, 노션, Notion, Miro, 화이트보드, Edgeless, 마인드맵, 슬라이드, 로컬 우선]
date: 2026-12-12
released: 2022-08-12
checked: 2026-12-12
summary: 회의록을 쓰다가 같은 내용을 넓은 캔버스에 펼쳐 관계를 그릴 수 있습니다. 지원되는 워크스페이스에서는 AI가 MCP로 메모와 보드의 글을 찾습니다.
cover: img/affine/canvas.jpg
origin: https://github.com/toeverything/AFFiNE
links:
  - GitHub | https://github.com/toeverything/AFFiNE
  - 공식 사이트 | https://affine.pro
  - MCP 연결 안내 | https://affine.pro/mcp
---

## 한눈에 보기

AFFiNE은 문서 편집기와 화이트보드를 한 작업 공간에 담았습니다. 글을 읽을 때는 페이지로, 여러 메모를 나란히 놓고 관계를 살필 때는 크기 제한이 없는 캔버스(Edgeless)로 봅니다.

공개일은 개발사 Toeverything이 첫 라이브 데모를 공개한 2022년 8월 12일입니다.

## 핵심 내용

### 같은 회의 자료를 두 가지 방식으로 봅니다

예를 들어 설비 투자 회의에서 검토한 세 가지 대안을 페이지에 정리합니다. 캔버스로 바꾸면 대안별로 견적표와 메모를 나란히 놓고, 공통으로 해결해야 할 문제를 화살표로 연결할 수 있습니다. 다른 보드 앱에 회의록을 다시 옮길 필요가 없습니다.

AFFiNE AI는 글의 요지를 마인드맵으로 정리하거나 개요를 발표 슬라이드로 바꾸는 기능도 제공합니다. 회의에서 확정한 내용과 AI가 요약하며 생략한 조건은 원문과 대조하세요.

### MCP로 찾을 수 있는 범위는 어디까지일까요?

공식 MCP 안내에 따르면 지원되는 클라우드 또는 자체 호스팅 워크스페이스에 AI 클라이언트를 연결할 수 있습니다. 클라이언트는 메모와 보드 안의 텍스트를 검색하고 문서를 읽습니다. 도형의 배치나 화살표의 의미까지 검색되는지는 확인되지 않았습니다. 중요한 결정은 문장으로도 남겨 두세요.

## 쓰는 법

1. 로컬 워크스페이스에 문서를 열고 페이지와 Edgeless 보기를 전환해 보세요.
2. 외부 AI에서 자료를 찾아야 한다면 해당 워크스페이스가 MCP 연결을 지원하는지 확인합니다.
3. 워크스페이스에서 발급한 주소와 인증 정보를 클라이언트에 등록합니다. 연결이 더 필요하지 않으면 인증 정보를 폐기할 수 있습니다.

## 알아둘 점

로컬에 저장한 문서가 자동으로 외부 AI에 연결되지는 않습니다. 동기화, AI 기능, MCP는 각각 데이터가 어디로 이동하는지 확인해야 합니다. 커뮤니티 에디션은 무료로 직접 호스팅할 수 있으며 일부 서버·네이티브 코드에는 별도 라이선스가 적용됩니다.

## 출처

- [첫 공개 데모 발표](https://affine.pro/blog/the-affine-live-demo-is-here-with-15-reasons-from-the-team-why-you-should-try)에서 날짜를 확인했습니다.
- [공식 README](https://github.com/toeverything/AFFiNE)와 [라이선스 구분](https://github.com/toeverything/AFFiNE/blob/canary/LICENSE)에서 편집 기능과 배포 조건을 확인했습니다.
- [공식 MCP 안내](https://affine.pro/mcp)에 검색 대상과 인증 방식이 나옵니다.
- [커버 원본](https://github.com/toeverything/AFFiNE/blob/canary/blocksuite/docs-site/images/affine-demo.jpg)은 Toeverything의 BlockSuite 문서에 실린 AFFiNE 캔버스 화면입니다. 해당 경로에는 저장소의 MIT 조건이 적용되며 제3자 자료는 원래 조건을 따릅니다.
