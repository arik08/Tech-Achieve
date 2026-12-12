---
title: OpenUI — AI 답변을 표와 차트, 조작할 수 있는 화면으로 보여 준다
category: 개발 도구
tags: [프런트엔드, 시각화, 디자인 시스템]
keywords: [오픈유아이, Thesys, 생성형 UI, Generative UI, A2UI, SwiftUI, OpenUI Lang, React]
date: 2026-12-12
released: 2026-03-03
checked: 2026-12-12
summary: 모델이 앱에 등록된 차트와 버튼을 골라 답변을 구성합니다. 답변이 도착하는 동안 준비된 부분부터 화면에 표시합니다.
cover: img/openui/hotels.png
origin: https://github.com/thesysdev/openui
links:
  - GitHub | https://github.com/thesysdev/openui
  - 플레이그라운드 | https://www.openui.com/playground
---

## 한눈에 보기

“파리에서 현대적인 호텔을 찾아줘”라는 질문에 호텔 이름을 나열할 수도 있고 사진과 가격, 예약 버튼을 한 카드에 묶어 보여 줄 수도 있습니다. Thesys의 OpenUI는 앱 개발자가 이런 화면 요소를 미리 정해 두면 모델이 질문에 맞춰 조합하도록 돕습니다.

공개 시점은 기존 저장소가 OpenUI로 전환된 2026년 3월 3일 커밋을 기준으로 삼았습니다.

## 핵심 내용

### 모델이 화면 구성을 쓰고 앱이 그립니다

예를 들어 월별 손익을 묻는 화면에 금액 카드, 추이 차트, 상세 표를 등록합니다. 모델은 어떤 요소에 어떤 값을 넣을지 OpenUI Lang이라는 짧은 문법으로 씁니다. 앱은 응답을 한 줄씩 읽으면서 필요한 값이 갖춰진 요소부터 그립니다.

사용자가 차트 아래에서 특정 사업부를 고르면 앱이 조건에 맞는 데이터를 다시 조회하도록 연결할 수 있습니다. 조회 권한과 영업이익 계산은 기존 업무 시스템에서 처리하는 편이 좋습니다.

### 토큰을 얼마나 줄였는지는 비교 형식에 따라 달라집니다

개발팀은 표·차트·입력 폼 등 7개 예제를 GPT-5.2로 생성하고 GPT-5용 `tiktoken` 인코더로 출력 토큰을 셌습니다. 아래는 팀이 공개한 합계입니다.

| 출력 형식 | 토큰 수 |
|---|---:|
| OpenUI Lang | 4,800 |
| YAML | 9,122 |
| Thesys C1 JSON | 9,948 |
| Vercel JSON-Render | 10,180 |

이 조건에서 OpenUI Lang은 Vercel JSON-Render보다 52.8% 적었습니다. 비교표에 Google A2UI는 없어 A2UI 대비 절반이라는 설명은 이 결과로 확인할 수 없습니다. 전체 대화 비용도 이 비율로 줄어든다고 볼 수 없습니다.

## 쓰는 법

공식 플레이그라운드에서 같은 데이터를 표와 차트로 각각 요청해 보세요. React에서는 `npm install @openuidev/react-lang @openuidev/react-ui`로 시작합니다. iOS와 macOS에서는 Swift Package Manager로 OpenUI를 추가하고 SwiftUI 컴포넌트를 등록합니다.

## 출처

- [OpenUI 전환 커밋](https://github.com/thesysdev/openui/commit/3dd7669b8e6a86b627ded9a30447bc601b81af11)과 [공식 README](https://github.com/thesysdev/openui)에서 프로젝트 이력과 지원 환경을 확인했습니다.
- [공식 벤치마크](https://github.com/thesysdev/openui/tree/main/benchmarks)에서 입력 예제, 생성 조건과 토큰 집계표를 확인했습니다.
- [커버 원본](https://github.com/thesysdev/openui/blob/main/docs/public/homepage/hero-web.png)은 Thesys가 호텔 검색 결과를 글과 카드로 비교한 예시입니다. 저장소 라이선스는 MIT입니다.
