---
title: Anthropic Knowledge Wiki — 문서를 위키로 만들어 반복 질문에 답하기
category: 에이전트·하네스
tags: [지식 관리, RAG, 벤치마크]
keywords: [문서 검색, 출처 추적]
date: 2026-12-08
released: 2026-08-03
checked: 2026-12-12
summary: 매번 원문을 다시 검색하지 않도록 Claude Managed Agents가 문서를 출처가 붙은 Markdown 위키로 정리하는 공식 예제다. Anthropic의 기준 실험에서는 작은 모델이 위키를 읽어 대형 모델의 원문 검색과 비슷한 점수를 내면서 질문당 비용을 낮췄다.
cover: img/anthropic-knowledge-wiki/benchmark.png
origin: https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki
links:
  - 공식 예제 저장소 | https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki
  - 에이전트 메모리 구성 요소 | https://www.anthropic.com/research/components-of-agent-memory
  - Claude Managed Agents 문서 | https://platform.claude.com/docs/en/agent-sdk/managed-agents/overview
---

## 한눈에 보기

Anthropic의 Knowledge Wiki는 같은 문서 묶음에 질문을 반복할 때 쓰는 공식 예제다. 먼저 문서를 출처가 붙은 Markdown 위키로 정리한 다음, 에이전트가 그 위키를 찾아 답한다.

저장소의 예제 파일 첫 이력은 2026-08-03이다. 캡처는 2026-12-02 자료이며, 공식 README와 설명은 2026-12-08 다시 확인했다.

![Anthropic Knowledge Wiki 기준 실험의 점수와 답변당 비용](img/anthropic-knowledge-wiki/benchmark.png)

캡처 이미지에서 그래프만 잘랐습니다. (2026-12-02)

## 핵심 내용

![문서를 위키로 정리한 뒤 질문에 답하는 두 단계](img/anthropic-knowledge-wiki/workflow.png)

### 목적: 원문을 매 질문마다 다시 뒤지지 않습니다

README는 에이전트가 문서 묶음을 Markdown 위키로 한 번 정리하고, 다음 질문부터는 위키를 찾아 답한다고 설명합니다. 문서마다 출처를 남기고, 서로 다른 문서의 내용이 충돌하면 한쪽을 지우지 않습니다. 이미 바뀐 수치도 이전 값과 함께 보존합니다.

### 만드는 순서와 질문하는 순서를 나눕니다

1. 추출기가 문서에서 사실과 근거를 모읍니다.
2. resolver가 남은 질문을 확인하고, analyzer와 organizer가 위키를 정리합니다.
3. 질문할 때 에이전트는 위키를 읽기 전용으로 열고, 필요한 내용을 찾아 근거를 붙여 답합니다.

### 비용과 점수는 이 실험에서 측정했습니다

Anthropic의 기준 실험은 작은 모델(Haiku 5.5)이 위키를 읽어 답한 결과와 큰 모델(Sonnet 5.5)이 원문을 직접 검색한 결과를 비교합니다.

- 위키 쪽 점수는 원문 검색보다 0.9점 낮았습니다.
- 답변당 비용은 약 1/15이었습니다.
- 위키 생성 평균 비용은 약 19달러이며, 이 기준으로는 약 240개 질문부터 생성 비용을 만회합니다. 기록된 한 번의 실행 비용은 약 16달러였습니다.

이 수치는 README가 기록한 코퍼스와 모델·요금을 쓴 결과입니다. 다른 문서 묶음에서도 같은 점수나 손익분기점이 나온다는 뜻은 아닙니다.

### 위키를 만드는 비용은 언제 회수할까

가령 위키를 만드는 데 12달러, 위키로 답할 때 질문당 0.02달러, 매번 원문을 읽을 때 0.08달러가 든다고 가정합니다. 질문 한 건에 0.06달러씩 아끼므로 200건에서 두 비용이 같아집니다. 이 숫자는 계산 예시입니다. 실제 비교에서는 답변 품질을 먼저 맞추고, 원문이 바뀔 때마다 드는 갱신 비용도 더해야 합니다.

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
- [Anthropic의 위키 평가 그래프와 처리 흐름](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki) · [위키 처리 흐름 원본](https://raw.githubusercontent.com/anthropics/claude-quickstarts/main/managed-agents/knowledge-wiki/assets/wiki_how_it_works.png) — 프로젝트는 MIT 라이선스를 따릅니다. 이미지의 별도 이용 조건은 확인하지 못했습니다.
