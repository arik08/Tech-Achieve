---
title: Chrome DevTools MCP — 코딩 AI가 크롬에서 오류를 재현하고 원인을 찾는다
category: 스킬·플러그인·MCP
tags: [MCP, 웹 자동화, 코딩 에이전트]
keywords: [크롬 개발자 도구, Chrome DevTools MCP, Puppeteer, mock_network, 네트워크 모킹, 성능 추적]
date: 2026-12-12
released: 2025-09-16
checked: 2026-12-12
summary: 코딩 에이전트가 크롬에서 버튼을 누르고 콘솔과 네트워크 기록을 읽습니다. 결제 거절 응답을 미리 정해 두고 재시도 화면도 확인할 수 있습니다.
cover: img/chrome-devtools-mcp/timeline.png
origin: https://github.com/ChromeDevTools/chrome-devtools-mcp
links:
  - GitHub | https://github.com/ChromeDevTools/chrome-devtools-mcp
  - 도구 목록 | https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md
---

## 한눈에 보기

결제 버튼을 눌러도 화면이 그대로라면 요청이 아예 나가지 않았는지, 서버가 거절했는지, 응답을 받은 뒤 화면 갱신이 멈췄는지부터 구분해야 합니다. Chrome DevTools MCP는 코딩 에이전트가 이 세 단계를 같은 브라우저에서 확인하게 해 줍니다.

공개일은 GitHub의 첫 릴리스인 v0.1.0을 기준으로 삼았습니다.

## 핵심 내용

### 클릭 한 번을 요청과 화면 변화로 나눠 봅니다

1. 에이전트가 페이지 구조를 읽고 테스트용 결제 버튼을 누릅니다.
2. 네트워크 기록에서 결제 요청과 응답을 찾고 콘솔에 남은 예외를 확인합니다.
3. 화면을 다시 읽어 오류 안내가 떴는지, 버튼이 다시 활성화됐는지 확인합니다. 수정한 뒤에도 같은 절차로 비교할 수 있습니다.

### 거절 응답을 미리 정해 두면 실패 화면을 반복해서 볼 수 있습니다

서버에 테스트용 오류를 만들기 어려울 때는 `mock_network`로 지정한 요청의 응답 본문을 바꿉니다. 예를 들어 테스트 앱이 결제 거절로 해석하는 값을 돌려주고 주문이 완료로 표시되지 않는지 살핍니다. 이 검사는 프런트엔드의 오류 처리만 확인합니다. 결제 서버가 실제로 어떻게 처리했는지는 별도로 확인해야 합니다.

## 쓰는 법

Node.js LTS를 설치하고 MCP 클라이언트의 실행 명령을 `npx`, 인수를 `-y chrome-devtools-mcp@latest --categoryNetworkMocks`로 지정합니다. 마지막 옵션을 켜야 모의 응답 도구가 보입니다. 페이지를 열거나 새로고침하기 전에 규칙을 설정합니다.

## 알아둘 점

규칙은 다른 페이지로 이동해도 남습니다. 모의 응답이 켜진 동안에는 HTTP 캐시가 꺼지고 요청마다 도구가 개입합니다. 속도를 잴 때는 `remove_network_mock`으로 규칙을 지운 뒤 성능 기록을 새로 수집하세요.

## 출처

- [첫 릴리스](https://github.com/ChromeDevTools/chrome-devtools-mcp/releases/tag/chrome-devtools-mcp-v0.1.0)와 [설치 안내](https://github.com/ChromeDevTools/chrome-devtools-mcp)에서 공개일과 실행 환경을 확인했습니다. 서버 코드는 Apache-2.0입니다.
- [공식 도구 목록](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md#network-mocks)에 모의 응답의 범위와 캐시 제약이 나옵니다.
- [커버 원본](https://github.com/ChromeDevTools/devtools-frontend/blob/main/test/goldens/linux/timeline/timeline_with_network_selection.png)은 Chromium Authors의 DevTools 성능 패널 테스트 화면입니다. 네트워크 요청을 선택한 모습이며 저장소의 BSD 3-Clause 조건을 따릅니다.
