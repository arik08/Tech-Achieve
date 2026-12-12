---
title: OpenAI Agents API의 Memory와 History — 다음 세션에서 메모와 대화 찾기
category: 개발 도구
tags: [에이전트 메모리, 컨텍스트 관리, API 연동]
keywords: [세션 기억, 에이전트 API, MCP와 에이전트]
date: 2026-12-08
checked: 2026-12-12
summary: Agents API에 Memory와 History 저장소를 연결하면 에이전트가 이전 세션의 메모를 읽고 대화를 검색할 수 있다. Memory는 수정 가능한 텍스트 노트, History는 세션의 대화 기록을 맡는다.
cover: img/openai-agents-memory-history/memory-history.png
origin: https://developers.openai.com/api/docs/guides/agents-api/sessions/memory-and-history
links:
  - Memory와 History 가이드 | https://developers.openai.com/api/docs/guides/agents-api/sessions/memory-and-history
  - 세션 안내 | https://developers.openai.com/api/docs/guides/agents-api/sessions
  - 에이전트 설정 | https://developers.openai.com/api/docs/guides/agents-api/configuration
---

## 한눈에 보기

OpenAI Agents API에는 세션을 넘어 메모와 대화를 이어 보는 `memory`와 `history` 도구가 있습니다. 공식 문서는 Memory를 수정할 수 있는 텍스트 노트, History를 연결된 세션의 대화 기록으로 구분합니다.

캡처는 2026-12-06 자료입니다. 공식 가이드는 2026-12-12에 다시 확인했습니다. 정확한 공개일은 가이드에서 확인하지 못했습니다.

![OpenAI Agents API 공식 Memory and history 안내 이미지](img/openai-agents-memory-history/memory-history.png)

공유된 캡처에서 공식 안내 그림만 잘랐습니다. (2026-12-06)

## 핵심 내용

### Memory는 노트, History는 대화 기록입니다

| 도구 | 저장하는 내용 | 에이전트가 할 수 있는 일 |
|---|---|---|
| `memory` | 경로·revision이 있는 수정 가능한 텍스트 노트 | 검색, 읽기, 생성, 갱신 |
| `history` | 해당 store에 연결된 세션의 대화 | 과거 대화 검색, 원문 메시지 읽기 |

앱은 각 저장소를 만들고 ID를 에이전트나 세션에 연결합니다. 두 도구를 함께 쓸 수도 있고 하나만 고를 수도 있습니다. 예를 들어 이전 Memory 저장소는 이어 쓰면서 History는 새로 만들 수 있습니다.

### 세션마다 저장소를 이어 붙입니다

공식 가이드는 저장소를 만든 뒤 ID를 `agent.tools`에 지정하는 흐름을 안내합니다. 세션을 만들 때 도구 설정을 바꾸면 저장된 에이전트의 도구 목록을 통째로 덮어쓰므로, 유지할 도구를 모두 다시 적어야 합니다.

### 선호를 고쳐도 지난 발언은 남아야 할 때

지난주에 “보고서는 PDF로 주세요”라고 했다가 오늘 “이제부터는 표로 주세요”라고 요청했다고 합시다. 다음 보고서를 만들 때는 수정한 선호를 읽습니다. 반면 지난주에 어떤 형식을 요청했는지 물으면 당시 대화를 찾아 인용합니다. 메모리를 고친 뒤 두 질문을 따로 해 보면 이전 기록까지 덮어썼는지 알 수 있습니다.

## 써 보려면

공식 가이드의 REST API 흐름은 history·memory store 생성, `agent.tools`에 `store_id`와 함께 도구 연결, 이후 session에서 store를 재사용하는 순서다. API 요청 예시는 `OpenAI-Beta: agents=v1` 헤더를 사용한다. 세션에서 도구 목록을 덮어쓸 때에는 유지하려는 도구를 모두 다시 전달해야 한다.

```json
{
  "tools": [
    { "type": "history", "store_id": "..." },
    { "type": "memory", "store_id": "..." }
  ]
}
```

## 눈여겨볼 점

- Memory와 History는 구분된 store다. 대화 전체를 자동으로 개인화 메모리로 요약해 주는 단일 기능으로 이해하면 안 된다.
- 세션 설정을 교체하면 기존 에이전트 도구 구성에 영향을 줄 수 있다. 저장소 ID의 프로젝트 범위와 보존 정책은 API 참조를 확인한다.
- 사용 전 현재 API 베타 상태, 지역·조직 사용 가능 여부, 데이터 보존 조건과 가격을 공식 문서에서 확인한다.
- 기존 Responses API의 `conversation`이나 `previous_response_id` 상태 관리와는 다른 기능군이다.

## 출처

- [Reuse memory and history across sessions](https://developers.openai.com/api/docs/guides/agents-api/sessions/memory-and-history) — 도구 정의, store 생성·재사용, 대화 조회.
- [Run and continue sessions](https://developers.openai.com/api/docs/guides/agents-api/sessions) — 세션 동작과 기록.
- [Configuring Agents](https://developers.openai.com/api/docs/guides/agents-api/configuration) — 에이전트 설정과 저장소 연결.
- [OpenAI의 메모리와 기록 안내](https://developers.openai.com/api/docs/guides/agents-api/sessions/memory-and-history) — 이미지의 별도 이용 조건은 확인하지 못했습니다.
