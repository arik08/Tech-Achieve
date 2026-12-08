---
title: OpenAI Agents API Memory·History — 세션을 넘어 기억과 대화를 조회하는 도구
category: 개발 도구
tags: [OpenAI Agents API, Memory, History, 세션 기억, 대화 검색, 에이전트 API, 저장소, MCP와 에이전트]
date: 2026-12-08
checked: 2026-12-06
summary: Agents API에 별도 memory와 history 도구를 연결해 에이전트가 세션 간 메모를 쓰고 이전 대화를 검색하도록 하는 API 기능이다. memory는 수정 가능한 텍스트 노트, history는 연결된 세션의 대화 기록을 각각 다룬다.
origin: https://developers.openai.com/api/docs/guides/agents-api/sessions/memory-and-history
links:
  - Memory와 History 가이드 | https://developers.openai.com/api/docs/guides/agents-api/sessions/memory-and-history
  - 세션 안내 | https://developers.openai.com/api/docs/guides/agents-api/sessions
  - 에이전트 설정 | https://developers.openai.com/api/docs/guides/agents-api/configuration
---

## 한눈에 보기

Agents API의 `memory`와 `history`는 앱이 여러 세션에 걸쳐 에이전트 경험을 이어가도록 돕는 별도 도구다. `memory`에는 에이전트가 만든 메모를 경로와 revision이 있는 텍스트 노트로 저장한다. `history`는 연결된 세션의 대화를 검색하고 원문 메시지를 읽는다.

캡처는 2026-12-06 자료다. 공식 문서는 2026-12-08 기준 확인했으며, 화면 속 “새 기능” 표현만으로 정확한 출시일은 확정할 수 없어 공개일을 따로 적지 않았다.

## 핵심 내용

| 도구 | 저장 대상 | 에이전트가 할 수 있는 일 |
|---|---|---|
| `memory` | 경로·revision이 있는 수정 가능한 텍스트 노트 | 검색, 읽기, 생성, 갱신 |
| `history` | 해당 store에 연결된 세션의 대화 | 과거 대화 검색, 원문 메시지 읽기 |

앱은 두 저장소를 각각 만들고 ID를 에이전트나 세션에 연결한다. 한 도구만 쓸 수도 있고, memory는 재사용하면서 새 history store를 만들어 새 대화만 별도로 쌓을 수도 있다. 앱은 저장된 노트를 직접 관리하고, history store의 세션 목록과 도구가 가져온 결과도 조회할 수 있다.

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
