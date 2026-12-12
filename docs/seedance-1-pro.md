---
title: Seedance 1.0 Pro — 텍스트나 이미지로 시작하는 ByteDance 영상 모델
category: 모델
tags: [영상 제작]
date: 2026-12-08
released: 2025-06-10
checked: 2026-12-12
summary: ByteDance Seed의 영상 생성 모델이다. 텍스트나 입력 이미지에서 영상을 만들고, 여러 장면을 연결하는 기능을 제공한다고 BytePlus가 안내한다.
cover: img/seedance-1-pro/seedance-frame.jpg
origin: https://docs.byteplus.com/en/docs/ModelArk/Model-Release-Announcements-2025
links:
  - BytePlus 모델 출시 안내 | https://docs.byteplus.com/en/docs/ModelArk/Model-Release-Announcements-2025
  - BytePlus 모델 개요 | https://docs.byteplus.com/en/docs/ModelArk/seedance_1_pro
  - ByteDance Seed 공식 블로그 | https://seed.bytedance.com/en/blog/sound-and-vision-all-in-one-take-the-official-release-of-seedance-1-5-pro
  - Seedance 1.0 기술 보고서 | https://arxiv.org/abs/2506.09113
---

## 한눈에 보기

Seedance 1.0 Pro는 ByteDance Seed의 영상 생성 모델입니다. BytePlus ModelArk는 텍스트나 이미지를 입력으로 받고 여러 장면을 잇는 기능을 안내합니다.

공개 시기는 [Seedance 1.0 기술 보고서](https://arxiv.org/abs/2506.09113)의 첫 제출일인 2025-06-10을 기준으로 적었습니다. [ByteDance의 발표](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available)는 다음 날 나왔습니다. Pro 버전 번호만으로 서비스가 시작된 날을 특정하기 어렵습니다.

![Seedance 1.0 Pro로 만든 영상 예시의 한 프레임](img/seedance-1-pro/seedance-frame.jpg)

공유된 캡처에서 영상 부분만 잘랐습니다. (2026-12-06)

## 핵심 내용

### 텍스트나 첫 프레임으로 시작합니다

공식 모델 자료는 텍스트 투 비디오와 이미지 투 비디오 입력을 안내합니다. 공유 캡처의 게시물은 글만 넣거나 첫 프레임에 설명을 더하는 두 시작 방법을 소개하지만, 나머지 튜토리얼 화면은 제공되지 않아 세부 설정은 확인하지 못했습니다.

### 여러 장면을 이어 붙입니다

BytePlus는 Seedance 1.0 Pro의 멀티샷 기능을 설명합니다. 캡처의 꽃밭 영상은 공유된 자료에서 가져온 예시 프레임이며, 품질이나 프롬프트 재현성을 보여 주는 독립 평가 결과는 아닙니다.

Seedance 1.0 Pro와 후속 1.5 Pro는 서로 다른 버전입니다. 음성 생성 등 후속 모델의 기능을 1.0 Pro 기능으로 옮겨 적지 않았습니다.

### 꽃이 피는 장면을 두 가지로 주문하기

구도가 자유로우면 “고정된 카메라 앞에서 꽃봉오리 하나가 천천히 열린다”처럼 주체와 움직임을 함께 적습니다. 첫 장면의 색과 배치를 이미 정했다면 그 사진을 넣고, 바뀌어야 할 부분인 꽃잎의 움직임만 지시해 봅니다. 두 영상에서 화분 위치와 배경이 끝까지 유지되는지 비교하면 입력 이미지가 어느 부분에 도움이 됐는지 알 수 있습니다.

## 써 보려면

사용 가능한 지역과 계정이 있다면 BytePlus ModelArk 카탈로그에서 모델 ID를 확인하고 API 또는 제품 UI로 접근한다. 호출 형식, 입력 영상 규격, 길이, 요금과 콘텐츠 제한은 실제로 선택한 제품·지역의 최신 API 참조를 확인해야 한다.

## 눈여겨볼 점

- 캡처 속 “두 가지 핵심 요소”와 프롬프트 절차는 전체 원문을 확인하지 못했으므로 검증된 사용법으로 기록하지 않았다.
- 1.0 Pro 모델 소개와 ByteDance가 공개한 후속 버전 자료는 분리해서 읽는다. 후속 버전의 오디오·기능을 1.0 Pro에 소급하지 않는다.
- 모델 ID와 가용성은 공급자 카탈로그에서 바뀔 수 있다. 실제 프로젝트에 쓰기 전 비용, 생성 제한, 이용 약관을 확인한다.

## 출처

- [BytePlus 2025 모델 출시 안내](https://docs.byteplus.com/en/docs/ModelArk/Model-Release-Announcements-2025) — Seedance 1.0 Pro 모델 ID와 버전 표기.
- [BytePlus Seedance 1.0 Pro 개요](https://docs.byteplus.com/en/docs/ModelArk/seedance_1_pro) — 제공 기능과 사용 안내.
- [Seedance 1.5 Pro 공식 발표](https://seed.bytedance.com/en/blog/sound-and-vision-all-in-one-take-the-official-release-of-seedance-1-5-pro) — 1.0과 후속 모델의 차이를 설명하는 공식 비교.
- 그림은 2026-12-06에 공유된 영상 캡처에서 발췌했습니다. 이미지의 별도 이용 조건은 확인하지 못했습니다.
