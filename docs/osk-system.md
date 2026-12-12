---
title: osk-system — 대화에서 근거가 남는 기억을 만들고 다음 세션에서 찾기
category: 스킬·플러그인·MCP
tags: [에이전트 메모리, 지식 관리, MCP]
keywords: [장기 기억, 출처 추적]
date: 2026-12-08
released: 2026-05-25
checked: 2026-12-12
summary: 에이전트 대화에서 나중에도 쓸 내용을 골라 출처와 연결된 Markdown 노트로 저장하고, 다음 세션에서 MCP로 찾게 하는 로컬 기억 도구다. Obsidian은 선택 사항이며 노트는 사용자가 관리하는 vault에 남는다.
cover: img/osk-system/obsidian-note-local-graph.png
origin: https://github.com/lpaiu-cs/osk-system
links:
  - GitHub 저장소 | https://github.com/lpaiu-cs/osk-system
  - 설치 안내 | https://github.com/lpaiu-cs/osk-system/blob/main/docs/INSTALL-AGENT.md
  - 사용 시작하기 | https://github.com/lpaiu-cs/osk-system/blob/main/docs/GETTING-STARTED.md
  - 릴리스 | https://github.com/lpaiu-cs/osk-system/releases
---

## 한눈에 보기

osk-system은 코딩 에이전트와 나눈 대화에서 다음 작업에도 쓸 내용을 골라 로컬 Markdown 노트로 정리합니다. README에 따르면 대화 전문을 vault에 복사하지 않고, 필요한 대화 차수를 가리키는 근거를 노트와 함께 남깁니다.

저장소는 2026-05-25에 만들어졌습니다. 캡처는 2026-12-04 자료이고, README와 릴리스 안내는 2026-12-08 확인했습니다.

![osk-system의 Markdown 노트와 Obsidian 그래프 화면](img/osk-system/obsidian-note-local-graph.png)

## 핵심 내용

### 대화를 다시 쓸 수 있는 노트로 정리합니다

훅이 끝난 대화 차수를 추적하고, 에이전트가 다음에 참고할 결정을 노트로 남깁니다. 노트에는 근거가 된 대화 차수를 연결합니다. 이후 에이전트는 MCP로 노트를 검색하고 출처를 읽습니다.

### 기억을 세 공간으로 나눕니다

- **Scope:** 한 프로젝트나 활동에서 생긴 기억
- **Domain:** 여러 프로젝트에서 다시 쓸 지식
- **Person:** 사용자가 남긴 기록과 사용자에 관한 정보

Obsidian은 노트 사이의 연결을 살펴보는 선택 도구입니다. 기억 파일은 평범한 Markdown이라 다른 편집기에서도 읽고 고칠 수 있습니다.

### 바뀐 근거가 있는 노트를 다시 찾습니다

보호된 폴더에서 에이전트가 내용을 바꾸면 승인된 사본과 변경분을 비교할 수 있고, 사용자가 승인하거나 되돌릴 수 있습니다. 다만 이 기능은 실수 복구용이지, 파일에 쓸 수 있는 사람의 접근을 막는 보안 장치는 아닙니다.

README는 Codex, Claude Code, Kiro, Antigravity용 연결 방법을 안내합니다. MCP 서버만 연결하면 자동 기록과 검토까지 켜지는 것은 아닙니다. 호스트별 훅도 설정해야 합니다.

### 팀이 바뀌었을 때 넘길 노트

고객 문의를 처리하며 발견한 환불 예외를 적어 봅니다. 이번 고객과 약속한 기한은 해당 업무에, 반복해서 적용할 환불 조건은 분야별 지식에 둡니다. 담당자가 선호하는 답변 형식은 개인 노트에 남깁니다. 업무를 넘길 때는 기한과 근거 규정만 공유해도 후임자가 판단을 이어 갈 수 있습니다.

## 써 보려면

공식 안내는 새 vault를 만들고 최신 릴리스 태그를 선택하도록 권한다. 수동 설치에는 Python 3.11 이상과 Git이 필요하다. 설치 프로그램이 MCP 서버와 감지된 호스트 훅을 연결하고, `doctor` 명령으로 연결 상태를 점검한다.

```bash
git clone --branch v6.2.7 https://github.com/lpaiu-cs/osk-system.git my-osk-vault
cd my-osk-vault
git switch -c main
python _governance/_engine/scripts/setup.py --interactive
```

캡처 당시의 README 릴리스와 현재 릴리스가 다를 수 있으므로 설치할 때는 [최신 릴리스 목록](https://github.com/lpaiu-cs/osk-system/releases)을 확인한다. 저장소 라이선스는 MIT다.

## 눈여겨볼 점

- 노트 본문은 비밀 정보를 자동 제거하지 않는다고 프로젝트 문서가 밝힌다. 개인 vault를 공개 원격 저장소에 올리지 말고, 개인 기록과 전사 내용을 먼저 검토한다.
- 자동 기록은 호스트 어댑터와 훅이 제대로 연결된 경우에만 기대할 수 있다. MCP 연결만으로 캡처가 보장되지는 않는다.
- 보호 구역은 정직한 실수의 검토·복구를 돕는 기능이지, vault에 대한 임의 접근을 막는 보안 장치가 아니다.
- 공개 베타 프로젝트다. 캡처 이후 릴리스가 빠르게 바뀌므로 설치 전 호환성과 알려진 제한을 다시 확인한다.

## 출처

- [osk-system README](https://github.com/lpaiu-cs/osk-system) — 설계, 데이터 흐름, 지원 호스트, 한계와 라이선스.
- [설치 안내](https://github.com/lpaiu-cs/osk-system/blob/main/docs/INSTALL-AGENT.md) — 호스트 연결 및 설정 과정.
- [릴리스 목록](https://github.com/lpaiu-cs/osk-system/releases) — 버전별 변경 내용.
- [osk-system 노트와 로컬 그래프](https://github.com/lpaiu-cs/osk-system) — 프로젝트는 MIT 라이선스를 따릅니다. 이미지의 별도 이용 조건은 확인하지 못했습니다.
