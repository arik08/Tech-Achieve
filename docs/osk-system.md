---
title: osk-system — 대화 근거를 연결해 다음 작업에서 쓰는 로컬 에이전트 기억
category: 스킬·플러그인·MCP
tags: [osk-system, 에이전트 메모리, 장기 기억, MCP, Obsidian, Markdown, Codex, Claude Code, 출처 추적, 지식 관리]
date: 2026-12-08
released: 2026-05-25
checked: 2026-12-04
summary: 에이전트 대화에서 재사용할 지식을 골라 출처 대화 차수와 연결된 Markdown 노드로 만들고, MCP로 다음 세션에서 다시 찾게 하는 개인용 기억 런타임이다. Obsidian은 선택 사항이며 저장소는 사용자가 통제하는 로컬 vault에 둔다.
origin: https://github.com/lpaiu-cs/osk-system
links:
  - GitHub 저장소 | https://github.com/lpaiu-cs/osk-system
  - 설치 안내 | https://github.com/lpaiu-cs/osk-system/blob/main/docs/INSTALL-AGENT.md
  - 사용 시작하기 | https://github.com/lpaiu-cs/osk-system/blob/main/docs/GETTING-STARTED.md
  - 릴리스 | https://github.com/lpaiu-cs/osk-system/releases
---

## 한눈에 보기

osk-system은 코딩 에이전트의 대화 기록 중 나중에도 쓸 지식을 골라 로컬 Markdown 노트로 정리하는 프로젝트다. 노트는 출처 대화 차수와 관계를 기록하고, 이후 MCP 검색으로 다시 불러온다. 대화 전문을 vault에 복사하는 방식은 아니라고 README가 설명한다.

저장소 생성일은 2026-05-25다. 캡처는 2026-12-04 자료이며 README와 릴리스 안내는 2026-12-08 확인했다.

## 핵심 내용

- **기록과 근거 연결:** 호스트 훅이 완료된 대화 차수와 해시를 기록하고, 에이전트가 지속 가치가 있는 지식을 출처와 연결해 노드로 정리한다.
- **세 범위:** 프로젝트나 활동 단위 Scope, 여러 문맥에서 쓰는 Domain, 사용자가 남긴 정보와 사용자 모델을 분리하는 Person 공간으로 나눈다.
- **다음 세션에서 회수:** 프로젝트의 공통 기억을 시작 시 읽고 필요한 노트와 출처를 MCP 도구로 찾아본다. Obsidian 그래프는 탐색용 선택 기능이다.
- **변경 통제:** 보호 구역의 변경은 승인된 스냅샷과 변경분으로 기록하고 복구할 수 있다. 저장소는 보안 경계가 아니며, 임의 쓰기 권한을 가진 공격자를 막아 준다고 주장하지 않는다.
- **지원 호스트:** README에서 Codex, Claude Code, Kiro, Antigravity 연결 안내를 제공한다. 연결만 했다고 자동 기록·정기 검토까지 동작하는 것은 아니며 해당 호스트 훅 설정이 필요하다.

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
