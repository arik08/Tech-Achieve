---
title: pixelcore — 코딩 에이전트가 조명과 레이어를 코드로 만드는 픽셀 아트
category: 스킬·플러그인·MCP
tags: [게임 제작, 그래픽 디자인]
keywords: [Agent Skill, 2D 게임, Claude Code, 이미지 생성]
date: 2026-12-08
released: 2026-12-04
checked: 2026-12-12
summary: 코딩 에이전트가 범용 도형·재질·레이어·빛·움직임을 조합해 픽셀 아트 장면과 애니메이션을 만드는 스킬과 WebGL2 엔진이다. 저장소는 엔진 출력과 이미지 모델이 만든 예시를 구분해 공개한다.
cover: img/pixelcore/clocktower-engine-render.png
origin: https://github.com/xikhar/pixelcore
links:
  - GitHub 저장소 | https://github.com/xikhar/pixelcore
  - 설치 안내 | https://github.com/xikhar/pixelcore#install
  - 변경 내역 | https://github.com/xikhar/pixelcore/blob/main/CHANGELOG.md
---

## 한눈에 보기

pixelcore는 코딩 에이전트가 픽셀 아트 장면과 애니메이션을 만들게 하는 스킬입니다. 저장소는 장면을 레이어·형태·재질·빛·움직임으로 만들고, WebGL2 엔진으로 렌더링한다고 설명합니다.

저장소는 2026-12-04에 만들어졌습니다. 캡처는 2026-12-07 자료이며 README와 설치 안내는 2026-12-08 확인했습니다. 라이선스는 MIT입니다.

![pixelcore 엔진으로 렌더링한 시계탑 장면](img/pixelcore/clocktower-engine-render.png)

pixelcore 저장소의 “made with engine” 갤러리 이미지입니다.

## 핵심 내용

### 이미지를 찍어 붙이는 대신 장면을 구성합니다

pixelcore 엔진은 깊이가 다른 레이어, 재질이 있는 표면, 빛과 그림자, 움직임을 조합해 화면을 그립니다. 에이전트는 먼저 화면에 보일 요소를 계획하고, 첫 장면을 만든 뒤 프레임을 확인하며 고칩니다.

### 스틸 이미지부터 짧은 영상까지 만듭니다

저장소는 게임 화면, 포스터, UI, 캐릭터 시트, 반복 애니메이션과 짧은 영상을 예로 듭니다. 엔진은 외부 라이브러리 없이 WebGL2와 Web Audio를 사용합니다.

### 저장소의 엔진 출력과 이미지 모델 출력을 구분합니다

README 갤러리는 엔진으로 만든 그림과 이미지 모델이 엔진 출력을 참고해 만든 그림을 따로 표시합니다. 위 이미지는 엔진 출력 갤러리에서 가져왔습니다.

### 시계탑에서 카메라만 움직여 보기

장면을 가까운 가로등, 중간의 시계탑, 먼 하늘로 나눕니다. 카메라를 오른쪽으로 움직일 때 가로등이 가장 많이 왼쪽으로 밀리면 거리감이 생깁니다. 정지 화면에서는 가려졌던 시계탑 뒤쪽이 드러나므로, 루프 양 끝에서 배경이 비거나 픽셀이 흔들리는지도 볼 수 있습니다.

## 써 보려면

프로젝트 안에 설치하려면 `npx skills add xikhar/pixelcore`, 사용자 전역 설치는 `npx skills add xikhar/pixelcore -g`를 사용한다. Codex 등 지원되는 에이전트 환경은 스킬 폴더에 직접 설치하는 방식도 안내한다. 에이전트에게 해상도·주제·조명·움직임·최종 파일 형식을 자연어로 지정한다.

## 눈여겨볼 점

- “외부 생성 모델 없이 코드를 실행해 그린다”는 설명은 이 프로젝트의 자체 엔진 경로에 대한 것이다. 저장소 갤러리에는 엔진 출력과 이미지 모델이 보조 자료로 만든 이미지를 구별해 표시하므로 둘을 혼동하면 안 된다.
- 에이전트가 코드를 만들고 화면을 반복 렌더링하는 방식이므로 복잡한 장면은 시간과 수정이 필요하다. 픽셀 아트 결과물 하나를 즉시 생성하는 이미지 모델과 작업 방식이 다르다.
- 저장소가 초기 단계인 만큼 엔진·스킬 설치 방법과 프로젝트 호환성은 업데이트마다 달라질 수 있다.

## 출처

- [xikhar/pixelcore README](https://github.com/xikhar/pixelcore) — 엔진 설계, 작업 흐름, 산출물과 설치.
- [변경 내역](https://github.com/xikhar/pixelcore/blob/main/CHANGELOG.md) — 버전별 변경과 알려진 제한.
- [pixelcore 시계탑 렌더링](https://github.com/xikhar/pixelcore) — 프로젝트는 MIT 라이선스를 따릅니다. 이미지의 별도 이용 조건은 확인하지 못했습니다.
