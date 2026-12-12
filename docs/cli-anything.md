---
title: CLI-Anything — 데스크톱 소프트웨어를 에이전트용 CLI로 연결
category: 에이전트·하네스
tags: [앱 자동화, CLI, 하네스 설계]
keywords: [AI 에이전트, 에이전트 네이티브]
date: 2026-12-02
released: 2026-03-08
checked: 2026-12-12
summary: HKUDS의 오픈소스 프로젝트로, 소프트웨어별 CLI 하네스를 만들고 CLI-Hub에서 발견·설치·사용하게 한다. 데스크톱 앱까지 명령으로 다루려는 접근이지만 대상 앱 설치와 소프트웨어별 검증은 여전히 필요하다.
cover: img/cli-anything/project-teaser.png
links:
  - GitHub 저장소 | https://github.com/HKUDS/CLI-Anything
  - CLI-Hub | https://clianything.cc/
  - 첫 공개 릴리스 | https://github.com/HKUDS/CLI-Anything/releases/tag/v0.2.0
---

## 한눈에 보기

CLI-Anything는 HKUDS가 공개한 소프트웨어별 CLI 생성·배포 프로젝트다. CLI-Hub는 에이전트가 사용할 도구를 찾아 설치하고 작업에 연결하는 목록 역할을 한다. [저장소 생성일](https://api.github.com/repos/HKUDS/CLI-Anything)은 2026-03-08이다. 릴리스 기록에는 2026-03-30 공개 버전 v0.2.0이 보인다.

![HKUDS의 CLI-Anything 소개 그림](img/cli-anything/project-teaser.png)

## 핵심 내용

프로젝트는 이미 공개된 하네스를 찾아 쓰는 경로와, 아직 없는 소프트웨어의 CLI 하네스를 생성하는 경로를 함께 제공한다. 생성기 설명은 소프트웨어를 조사하고, 명령 인터페이스를 구현하고, 테스트·검증·문서화하는 단계적 흐름을 제시한다. GIMP, Blender, LibreOffice 같은 GUI 앱도 하네스가 앱을 호출하는 방식으로 에이전트의 작업 대상이 될 수 있다.

2026-12-01 Threads 캡처는 “어떤 소프트웨어든 에이전트용으로 만든다”는 점을 요약했다. 저장소 README를 확인하면 실제 사용에는 Python 3.10 이상과 대상 소프트웨어 또는 소스 코드가 필요하고, 일부 CLI는 Blender·GIMP·LibreOffice처럼 원래 프로그램을 설치해야 한다. 따라서 운영체제 자체를 마법처럼 조작하는 도구라기보다, 프로그램마다 정해진 명령 인터페이스와 어댑터를 제공하는 하네스 생성·허브 프로젝트로 이해하는 편이 정확하다.

### 명령이 성공한 뒤 파일 열어 보기

문서 세 개를 PDF로 바꾸는 작업이라면 우선 한 개만 변환합니다. 종료 코드와 출력 경로를 확인한 뒤 PDF를 열어 표가 다음 페이지로 밀리지 않았는지, 한글 글꼴이 남았는지 봅니다. 이 한 파일을 다음 버전의 회귀 테스트에 쓰면 CLI가 계속 작동해도 앱의 출력이 달라지는 경우까지 잡을 수 있습니다.

## 써 보려면

1. [CLI-Hub](https://clianything.cc/) 또는 저장소에서 이미 지원하는 도구가 있는지 찾는다.
2. 새 하네스가 필요하면 호스트 프로그램과 Python 요구사항을 확인한다.
3. 안내된 에이전트 플러그인이나 스킬을 설치한 뒤, 대상 소프트웨어의 좁은 작업으로 명령을 시험한다.
4. 실제 변경 전후를 프로그램에서 확인한다. README가 안내하는 예제와 생성된 CLI의 동작은 같다고 가정하지 않는다.

## 눈여겨볼 점

- 프로젝트의 “모든 소프트웨어”는 지향점이다. 모든 앱·기능이 이미 완성되었거나 같은 수준으로 검증된다는 뜻은 아니다.
- 에이전트가 앱을 조작할 수 있게 되면 파일 변경·내보내기 등 영향도 생긴다. 작업 경로, 백업, 앱별 권한을 확인한다.
- 저장소 README는 일부 플랫폼 통합을 실험적·커뮤니티 지원으로 표시한다. 지원 상태는 해당 항목에서 확인한다.
- 조회 수, 별 수, 포크 수는 2026-12-01 캡처 시점의 표시값이며 현재 인기도로 사용하지 않는다.

## 출처

- [HKUDS/CLI-Anything README](https://github.com/HKUDS/CLI-Anything) — 생성기, CLI-Hub, 지원 에이전트 및 의존 프로그램을 확인했다.
- [v0.2.0 릴리스](https://github.com/HKUDS/CLI-Anything/releases/tag/v0.2.0) — 최초 공개 릴리스 날짜를 확인했다.
- [CLI-Hub](https://clianything.cc/) — 사용 가능한 도구를 찾는 공식 허브 링크다.
- [HKUDS의 CLI-Anything 소개 그림](https://github.com/HKUDS/CLI-Anything) — 프로젝트는 Apache-2.0 라이선스를 따릅니다. 이미지의 별도 이용 조건은 확인하지 못했습니다.
