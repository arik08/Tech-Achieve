---
title: OpenWorker — 내 PC에서 회의 자료를 읽고 후속 작업을 준비하는 AI 비서
category: 에이전트·하네스
tags: [앱 자동화, MCP, 하네스 설계]
keywords: [오픈워커, Andrew Ng, 앤드류 응, Ollama, Slack, Notion, 회의록, 로컬 에이전트]
date: 2026-12-12
released: 2026-07-22
checked: 2026-12-12
summary: 회의록과 일정을 대조해 다음 회의 안건과 담당자별 할 일을 정리합니다. 쓸 모델과 연결할 앱, 승인받을 작업을 직접 고릅니다.
cover: img/openworker/workflow.png
origin: https://github.com/andrewyng/openworker
links:
  - GitHub | https://github.com/andrewyng/openworker
  - 공식 사이트 | https://openworker.com
---

## 한눈에 보기

OpenWorker는 앤드류 응(Andrew Ng) 팀이 공개한 데스크톱 업무 에이전트입니다. 파일을 읽고 업무 앱에서 필요한 정보를 찾아 문서 초안을 만듭니다. 개발자는 같은 실행 엔진을 SDK로 자기 앱에 붙일 수도 있습니다.

공개일은 공식 저장소에서 확인한 가장 이른 GitHub 릴리스 v0.1.4 기준입니다.

## 핵심 내용

### 회의록에서 다음 회의 안건까지

예를 들어 지난주 회의록과 이번 주 진행 기록을 같은 폴더에 넣고 다음과 같이 요청할 수 있습니다.

> 두 파일을 대조해 끝난 일과 미결 사항을 나눠 주세요. 미결 사항마다 담당자와 근거 파일을 적고, 기한이 없으면 빈칸으로 두세요. 다음 회의 안건은 초안으로만 저장하세요.

공식 README는 GitHub·Slack·Notion 등을 포함해 25개 이상의 커넥터를 안내합니다. GitHub를 연결하면 회의록에 적힌 일이 실제로 닫힌 이슈인지 대조하는 식으로 범위를 넓힐 수 있습니다.

### PC에서 실행해도 모델에 따라 자료가 이동합니다

| 선택 | 자료를 처리하는 곳 |
|---|---|
| PC의 Ollama에 설치한 모델과 로컬 폴더 | 내 컴퓨터에서 파일을 읽고 추론합니다. |
| 외부 모델 API | 모델에 보낸 질문과 파일 발췌문을 제공사가 처리합니다. |
| Slack 등 외부 앱 연결 | 해당 서비스와 데이터를 주고받습니다. 로컬 모델을 써도 마찬가지입니다. |

## 쓰는 법

공식 사이트에서 Windows 또는 macOS 앱을 내려받습니다. 설정의 **Models & Keys**에서 모델을 고른 뒤 샘플 폴더 한 곳으로 시작합니다. 초안 작성과 메시지 발송의 권한을 나누고 발송 전에 승인을 받도록 설정합니다.

## 알아둘 점

소스 코드는 MIT 라이선스입니다. 외부 모델 이용료는 별도이며, 공식 설명에 따르면 일부 커넥터의 OAuth 인증 과정에는 중계 서비스가 관여합니다. 사내 자료를 쓸 때는 모델 주소와 앱 연결 목록을 함께 확인하세요.

## 출처

- [GitHub 릴리스](https://github.com/andrewyng/openworker/releases/tag/v0.1.4)에서 배포 시점을 확인했습니다.
- [OpenWorker README](https://github.com/andrewyng/openworker)에서 모델 선택, 커넥터 수, 승인과 인증 방식을 확인했습니다.
- [커버 원본](https://github.com/andrewyng/openworker/blob/main/docs/assets/how-it-works.png)은 OpenWorker 팀의 작업 흐름도입니다. 저장소 라이선스는 MIT입니다.
