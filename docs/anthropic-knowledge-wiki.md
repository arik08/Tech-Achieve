---
title: Anthropic Knowledge Wiki — 반복 질의를 위한 출처 추적 Markdown 지식 위키
category: 에이전트·하네스
tags: [Anthropic, Claude Managed Agents, Knowledge Wiki, LLM Wiki, 에이전트 메모리, 문서 검색, RAG, Markdown, 출처 추적]
date: 2026-12-08
released: 2026-08-03
checked: 2026-12-02
summary: 원문 문서를 매번 다시 검색하는 대신, Claude Managed Agents가 출처와 문서 간 충돌을 보존하는 Markdown 위키를 한 번 만들고 반복 질의에 사용하게 하는 공식 예제다. Anthropic의 측정에서는 작은 모델을 위키와 함께 쓸 때 대형 모델의 원문 검색과 비슷한 점수에 더 낮은 질문당 비용을 보였다.
origin: https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki
links:
  - 공식 예제 저장소 | https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki
  - 에이전트 메모리 구성 요소 | https://www.anthropic.com/research/components-of-agent-memory
  - Claude Managed Agents 문서 | https://platform.claude.com/docs/en/agent-sdk/managed-agents/overview
---

## 한눈에 보기

Anthropic의 Knowledge Wiki는 느리게 변하는 문서 묶음에 질문을 반복하는 에이전트를 위한 공식 quickstart다. 문서를 Markdown 위키로 정리하면서 사실마다 출처를 남기고, 문서끼리 충돌하는 내용은 억지로 하나로 합치지 않으며, 이미 바뀐 수치도 이전 값과 함께 보존한다.

저장소 README의 첫 파일 이력은 2026-08-03이다. 이 날짜는 quickstart 파일의 최초 이력을 기준으로 삼았으며 별도의 제품 출시일을 뜻하지 않는다. 캡처는 2026-12-02 자료이고, 공식 저장소와 설명은 2026-12-08 다시 확인했다.

## 핵심 내용

1. 추출기가 문서 묶음을 나눠 읽고 중요한 사실과 빈틈을 정리한다.
2. resolver가 추출 결과에서 남은 질문을 확인하고, analyzer와 organizer가 근거 및 위키 구조를 정리한다.
3. 질의 세션은 위키를 읽기 전용으로 열고, 사실마다 근거를 붙여 답한다.

공식 quickstart의 기준 실험에서 위키와 작은 모델을 쓴 답변은 원문을 직접 검색하는 큰 모델보다 평균 점수가 1점 낮은 범위였고, 질문당 비용은 약 1/15이었다. 위키 생성 평균 비용은 약 19달러로 제시되며, 기록된 기준 실행은 약 16달러였다. 해당 기준 계산에서는 큰 모델 원문 검색 대비 약 240개 질문 뒤 비용을 만회한다. 이는 제공된 데이터 묶음과 모델·가격을 사용한 예제 결과이지 모든 문서 집합의 보장값은 아니다.

Anthropic의 별도 메모리 연구는 위키가 초기에 빈약할 수 있고, 이후 반복 정리(dreaming)로 내용이 보강되며, 위키만 사용하는 것보다 검색 도구를 함께 둘 때 효과가 컸다고 설명한다. Knowledge Wiki quickstart는 그 연구 전체와 동일한 실험은 아니다.

## 써 보려면

예제 저장소를 내려받아 `managed-agents/knowledge-wiki`에서 Python 3.11 이상, `anthropic` SDK 2.0 이상, Jupyter와 Anthropic 자격 증명을 준비한다. 기본 예제는 공개 SEC 문서를 받아 실행한다. 자체 문서는 출처 표기가 된 텍스트 파일로 준비할 수 있고, 노트북에서 PDF·Word·Excel·PowerPoint·메일 변환도 다룬다. Office 파일은 신뢰할 수 있는 환경에서 텍스트로 변환하라고 README가 안내한다.

```bash
pip install -r requirements.txt
python3 fetch_data_room.py --tier=core
jupyter lab distill_documents_into_knowledge_wiki.ipynb
```

Claude Managed Agents는 문서에서 베타로 표시된다. 조직의 API 권한이 필요할 수 있고, 실행 시간과 비용은 모델·자료 크기·현재 가격에 따라 달라진다.

## 눈여겨볼 점

- 기준 비용·점수는 예제에서 기록한 특정 8개 공시 문서와 기본 모델 구성에서 나온 값이다. 사용자가 제공하는 데이터와 현재 요금으로 다시 계산해야 한다.
- 여러 에이전트가 공유 문서를 쓰는 과정에서 가장 바쁜 페이지의 기록 중 약 5%가 덮어써질 수 있다고 README가 밝힌다. 예제는 이 가능성과 문서 간 불일치를 숨기지 않는다.
- 이 구현은 Karpathy가 제안한 일반 LLM Wiki 아이디어나 검색 논문 *Retrieval as Reasoning*과는 별개의 Anthropic Managed Agents 예제다. 아이디어는 닮았지만 구현, 평가, 실행 환경을 혼동하면 안 된다.
- 확인한 저장소 라이선스는 상위 `claude-quickstarts` 저장소의 MIT 라이선스다. 실행에 쓰는 API는 별도 서비스 약관과 비용을 따른다.

## 출처

- [Anthropic Claude Quickstarts — Knowledge Wiki](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki) — 구현, 빠른 시작, 기준 비용과 한계.
- [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) — 위키 및 반복적인 기억 정리의 연구 설명.
- [Claude Managed Agents overview](https://platform.claude.com/docs/en/agent-sdk/managed-agents/overview) — 기반 플랫폼 문서.
