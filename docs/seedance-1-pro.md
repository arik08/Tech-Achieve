---
title: Seedance 1.0 Pro — ByteDance의 다중 샷 영상 생성 모델
category: 모델
tags: [Seedance, Seedance 1.0 Pro, ByteDance, BytePlus, 영상 생성, 텍스트 투 비디오, 이미지 투 비디오, 멀티샷]
date: 2026-12-08
released: 2025-05-28
checked: 2026-12-06
summary: ByteDance Seed의 영상 생성 모델로 텍스트 또는 입력 이미지를 바탕으로 여러 컷이 이어지는 영상을 생성한다. 모델 소개 게시물의 튜토리얼 주장은 별도이며, 여기서는 BytePlus 공식 모델 자료에서 확인되는 범위만 정리한다.
origin: https://docs.byteplus.com/en/docs/ModelArk/Model-Release-Announcements-2025
links:
  - BytePlus 모델 출시 안내 | https://docs.byteplus.com/en/docs/ModelArk/Model-Release-Announcements-2025
  - BytePlus 모델 개요 | https://docs.byteplus.com/en/docs/ModelArk/seedance_1_pro
  - ByteDance Seed 공식 블로그 | https://seed.bytedance.com/en/blog/sound-and-vision-all-in-one-take-the-official-release-of-seedance-1-5-pro
---

## 한눈에 보기

Seedance 1.0 Pro는 ByteDance Seed가 만든 영상 생성 모델이다. BytePlus ModelArk의 출시 목록은 `bytedance-seedance-1-0-pro` 모델과 2025-05-28 버전 표기를 기록하며, 멀티샷 서사 생성 기능을 강조한다.

캡처는 2026-12-06 자료다. 캡처 속 게시물은 프롬프트와 첫 프레임 설정을 다루지만, 여러 장짜리 글의 전체 지침을 확인할 수 없어 그 내용을 공식 설명으로 옮기지 않았다. 모델 정보는 2026-12-08 공식 자료를 확인했다.

## 핵심 내용

- 공식 출시 안내의 모델 ID는 `bytedance-seedance-1-0-pro`이며 `250528` 버전으로 표기된다.
- BytePlus 모델 자료는 텍스트 투 비디오와 이미지 투 비디오를 지원 기능으로 안내하고, 여러 샷을 연결한 장면 구성을 특징으로 설명한다.
- 영상 생성 결과는 사용한 프롬프트·입력 이미지·서비스 설정에 영향을 받는다. 공개 캡처의 꽃 영상은 기능 시연 사례로 볼 수 있지만 결과 품질이나 특정 프롬프트의 재현을 보장하지 않는다.
- ByteDance Seed는 후속 1.5 Pro 발표에서 1.0과 비교해 개선 방향을 설명한다. 1.0과 후속 모델의 음성·참조 이미지 기능을 혼동하지 않는다.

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
