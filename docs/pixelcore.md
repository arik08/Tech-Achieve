---
title: pixelcore — 코딩 에이전트가 조명과 레이어를 계산해 만드는 픽셀 아트
category: 스킬·플러그인·MCP
tags: [pixelcore, 픽셀 아트, Agent Skill, WebGL2, 2D 게임, 애니메이션, Codex, Claude Code, 이미지 생성]
date: 2026-12-08
released: 2026-12-04
checked: 2026-12-07
summary: 외부 이미지 생성 모델이나 미리 만든 스프라이트 시트에 의존하지 않고, 코딩 에이전트가 범용 도형·재질·레이어·빛·움직임을 조합해 픽셀 아트 장면과 애니메이션을 만드는 스킬과 WebGL2 엔진이다.
origin: https://github.com/xikhar/pixelcore
links:
  - GitHub 저장소 | https://github.com/xikhar/pixelcore
  - 설치 안내 | https://github.com/xikhar/pixelcore#install
  - 변경 내역 | https://github.com/xikhar/pixelcore/blob/main/CHANGELOG.md
---

## 한눈에 보기

pixelcore는 픽셀 아트 게임, 짧은 영상, 반복 루프, 캐릭터와 UI를 만들도록 코딩 에이전트에 제공하는 스킬이다. 저장소는 외부 이미지 모델이나 스프라이트 시트를 기본 생성 방식으로 삼지 않고, 장면을 깊이 레이어·도형·재질·빛·움직임의 조합으로 구성하는 자체 WebGL2 엔진을 포함한다.

GitHub 저장소 생성일은 2026-12-04다. 캡처는 2026-12-07 자료이며 README와 설치 안내는 2026-12-08 확인했다. 라이선스는 MIT다.

## 핵심 내용

- **범용 구성 요소:** 깊이·시차가 있는 레이어, 형태와 재질이 있는 표면, 그림자·반사·안개·광원 효과, 모션 연산자로 장면을 만든다.
- **에이전트 작업 흐름:** 요청을 화면 요소별 계획으로 바꾸고, 첫 블록아웃을 만든 뒤 프레임을 캡처해 검사하며 단계적으로 고친다.
- **다양한 산출물:** 게임 화면, 스틸 이미지, 포스터, UI, 캐릭터 시트, 짧은 영상과 반복 애니메이션을 안내한다.
- **엔진 구성:** 저장소는 의존성 없는 WebGL2 엔진을 제공하며 Web Audio 기능도 포함한다고 설명한다.

## 써 보려면

프로젝트 안에 설치하려면 `npx skills add xikhar/pixelcore`, 사용자 전역 설치는 `npx skills add xikhar/pixelcore -g`를 사용한다. Codex 등 지원되는 에이전트 환경은 스킬 폴더에 직접 설치하는 방식도 안내한다. 에이전트에게 해상도·주제·조명·움직임·최종 파일 형식을 자연어로 지정한다.

## 눈여겨볼 점

- “외부 생성 모델 없이 코드를 실행해 그린다”는 설명은 이 프로젝트의 자체 엔진 경로에 대한 것이다. 저장소 갤러리에는 엔진 출력과 이미지 모델이 보조 자료로 만든 이미지를 구별해 표시하므로 둘을 혼동하면 안 된다.
- 에이전트가 코드를 만들고 화면을 반복 렌더링하는 방식이므로 복잡한 장면은 시간과 수정이 필요하다. 픽셀 아트 결과물 하나를 즉시 생성하는 이미지 모델과 작업 방식이 다르다.
- 저장소가 초기 단계인 만큼 엔진·스킬 설치 방법과 프로젝트 호환성은 업데이트마다 달라질 수 있다.

## 출처

- [xikhar/pixelcore README](https://github.com/xikhar/pixelcore) — 엔진 설계, 작업 흐름, 산출물과 설치.
- [변경 내역](https://github.com/xikhar/pixelcore/blob/main/CHANGELOG.md) — 버전별 변경과 알려진 제한.
