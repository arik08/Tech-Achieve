---
title: AI 애니메이션용 GitHub 도구 15개 — 그리기부터 렌더링까지
category: 개발 도구
tags: [영상 제작, 도구 모음, 그래픽 디자인]
date: 2026-12-02
checked: 2026-12-12
summary: 손그림, 모션, 렌더링, 후처리, 3D 작업에 쓰는 GitHub 프로젝트 15개를 제작 단계별로 정리했습니다.
cover: img/animation-toolbox-github/anidoodle-lesson.jpg
links:
  - anidoodle | https://github.com/alexgreensh/anidoodle
  - papercraft | https://github.com/xikhar/papercraft
  - Excalidraw | https://github.com/excalidraw/excalidraw
  - mg-styles-15 | https://github.com/Vincentwei1021/mg-styles-15
  - Lottie Web | https://github.com/airbnb/lottie-web
  - rembg | https://github.com/danielgatis/rembg
  - Real-ESRGAN | https://github.com/xinntao/Real-ESRGAN
  - unslop | https://github.com/heydamir/unslop
  - Hallmark | https://github.com/Nutlope/hallmark
  - Open Design | https://github.com/nexu-io/open-design
  - ComfyUI | https://github.com/Comfy-Org/ComfyUI
  - Three.js | https://github.com/mrdoob/three.js
  - MCP for Blender | https://github.com/ahujasid/mcp-for-blender
  - HyperFrames | https://github.com/heygen-com/HyperFrames
  - Remotion | https://github.com/remotion-dev/remotion
---

## 한눈에 보기

2026-11-29 Threads 캡처가 소개한 목록을 저장소 15개로 정리했다. 아이디어를 장면과 움직임으로 옮기는 도구, 클립을 렌더링하는 도구, 이미지를 정리하는 도구, 3D 장면을 만드는 도구가 섞여 있다. 같은 종류의 대체재 15개가 아니라 서로 다른 단계에서 쓰는 도구들이다.

![anidoodle의 그리기 수업 예시](img/animation-toolbox-github/anidoodle-lesson.jpg)

## 핵심 내용

| 제작 단계 | 저장소 | 용도 |
|---|---|---|
| 그리기·장면 구상 | [anidoodle](https://github.com/alexgreensh/anidoodle) | 코드로 손그림 스타일의 일러스트와 루프 애니메이션을 만든다. |
| 그리기·장면 구상 | [papercraft](https://github.com/xikhar/papercraft) | 팝업 종이 공예처럼 접히고 펼쳐지는 장면을 만드는 에이전트 스킬이다. |
| 그리기·장면 구상 | [Excalidraw](https://github.com/excalidraw/excalidraw) | 손으로 그린 듯한 도식과 장면 계획을 만든다. |
| 스타일 탐색 | [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | 서로 다른 15가지 모션 디자인 예제와 프롬프트를 살펴본다. |
| 모션 재생 | [Lottie Web](https://github.com/airbnb/lottie-web) | After Effects 애니메이션을 웹 등에서 재생한다. |
| 영상 렌더링 | [Remotion](https://github.com/remotion-dev/remotion) | React 코드로 영상을 구성하고 렌더링한다. |
| 영상 렌더링 | [HyperFrames](https://github.com/heygen-com/HyperFrames) | HTML 기반 영상 구성과 MP4 렌더링을 지원한다. |
| 이미지 후처리 | [rembg](https://github.com/danielgatis/rembg) | 이미지 배경을 제거한다. |
| 이미지 후처리 | [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | 이미지와 영상 복원·업스케일링을 위한 모델과 코드를 제공한다. |
| 인터페이스 정리 | [unslop](https://github.com/heydamir/unslop), [Hallmark](https://github.com/Nutlope/hallmark) | AI가 만든 듯한 UI를 다듬는 스킬이다. 영상·그래픽 제작 도구와는 별도 범주다. |
| 디자인 작업실 | [Open Design](https://github.com/nexu-io/open-design) | 에이전트와 함께 프로토타입, 디자인, 모션 등을 만드는 오픈소스 작업 공간이다. |
| 이미지·영상 생성 | [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 노드 그래프 방식으로 생성형 이미지·영상 작업 흐름을 구성한다. |
| 3D | [Three.js](https://github.com/mrdoob/three.js) | 브라우저에서 3D 장면을 표시하는 JavaScript 라이브러리다. |
| 3D | [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) | MCP로 Blender를 에이전트와 연결해 장면을 조작한다. |

`그리기 → 움직이기 → 스타일 적용 → 정리 → 게시`는 게시물의 제작 흐름을 요약한 문구다. 실제 작업에서는 모든 단계가 필요하지 않다. 예를 들어 직접 만든 React 영상은 Remotion만으로 충분할 수 있고, 배경 제거가 필요한 촬영 영상에는 rembg를 추가할 수 있다.

### 같은 움직임도 납품 형식이 다르면

웹에서 버튼을 눌렀을 때만 재생할 아이콘이라면 Lottie에서 쓸 수 있는 효과인지 짧은 샘플로 확인합니다. 반면 날짜와 제목만 바뀌는 주간 영상이라면 Remotion에 두 값을 입력으로 넘기고 가장 긴 제목이 들어간 프레임부터 렌더링합니다. 앞쪽은 브라우저에서의 재생 방식이, 뒤쪽은 반복 제작과 출력 시간이 선택 기준입니다.

## 써 보려면

먼저 현재 막힌 단계를 고른다. 손그림 루프는 anidoodle, 종이 질감의 인터랙티브 장면은 papercraft, 코드 기반 영상은 Remotion, 3D 장면 조작은 MCP for Blender처럼 좁혀서 시작한다. 각 저장소의 요구 버전, 라이선스, 외부 모델·API 필요 여부는 설치 전에 확인한다.

## 눈여겨볼 점

- 캡처 글의 “AI 티가 나지 않는 애니메이션”은 작성자의 평가와 작업 목표이지, 저장소별로 검증된 성능 보장은 아니다.
- `unslop`과 `Hallmark`는 UI 스타일 개선 스킬로, 애니메이션 제작 핵심 도구와 구분해야 한다.
- 캡처에는 Blender MCP 저장소 주소가 잘려 있었고 옛 주소는 현재 프로젝트 경로로 이동했다. 최신 주소는 `ahujasid/mcp-for-blender`다.
- 2026-12-12에 기존 미러에 접근할 수 없어 아래 설명은 각 프로젝트의 README와 대조했습니다.

## 출처

- [Remotion](https://github.com/remotion-dev/remotion), [HyperFrames](https://github.com/heygen-com/HyperFrames), [Lottie](https://github.com/airbnb/lottie-web) — 영상 구성·렌더링과 재생 범위를 확인했다.
- [ComfyUI](https://github.com/Comfy-Org/ComfyUI), [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) — 노드 그래프 및 Blender 연결 설명을 확인했다.
- 나머지 도구는 위 표의 각 프로젝트 저장소 README를 확인했다.
- [anidoodle의 그리기 수업 예시](https://github.com/alexgreensh/anidoodle) — anidoodle은 Alex Greenshpun의 프로젝트이며 Apache-2.0 라이선스를 따릅니다. 그림의 별도 라이선스는 확인하지 못했습니다.
