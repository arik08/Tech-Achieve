---
title: insane-search — Claude Code에서 공개 웹 자료를 찾아 읽기
category: 스킬·플러그인·MCP
tags: [웹 조사, 웹 자동화]
keywords: [웹 검색, 크롤링, 공개 자료 검증, Claude Code 플러그인, 트위터 X, 유튜브 자막]
date: 2026-11-11
released: 2026-04-07
checked: 2026-12-12
summary: Claude Code에서 공개 웹 자료를 읽는 플러그인입니다. 검색 결과와 원문을 구분하고 접근할 수 없는 자료를 다루는 방법을 살펴봅니다.
cover: img/insane-search/workflow.png
links:
  - GitHub | https://github.com/fivetaku/insane-search
  - 공식 사이트 | https://fivetaku.github.io/gptaku_plugins/insane-search/
  - 플러그인 마켓플레이스(gptaku_plugins) | https://github.com/fivetaku/gptaku_plugins
---

## 한눈에 보기

insane-search는 Claude Code에서 공개 웹 자료를 찾아 읽는 플러그인입니다. [저장소](https://github.com/fivetaku/insane-search)는 2026-04-07에 만들어졌고 MIT 라이선스를 사용합니다. 자료 조사에 쓸 때는 결과에 원문이 얼마나 포함됐는지 확인해야 합니다.

![insane-search 공식 README의 자료 수집 흐름도](img/insane-search/workflow.png)

## 핵심 내용

### 제목만 읽은 경우와 본문을 읽은 경우

제품의 환불 기한을 조사한다고 합시다. 검색 결과에는 “30일 이내”만 보이고 원문에는 “미개봉 상품에 한해”가 붙을 수 있습니다. 검색 결과와 요약 피드는 원문 후보를 좁힐 때 유용합니다. 실제 답변에는 조건이 보이는 원문 주소와 확인 날짜를 붙입니다.

| 읽은 결과 | 기록할 내용 |
|---|---|
| 원문과 수정 날짜가 보임 | 적용 대상과 예외까지 확인합니다. |
| 공개 피드에 요약만 보임 | 요약임을 표시하고 확인하지 못한 조건을 남깁니다. |
| 권한이 필요하거나 접근이 거부됨 | 해당 자료는 미확인으로 남기고 공개된 공식 문서를 찾습니다. |

## 써 보려면

“제품 공지와 공개 변경 기록에서 같은 기능이 언급된 대목을 찾아 주세요. 발표일과 실제 사용 가능일을 구분하고 각 날짜의 근거 링크를 달아 주세요.” 결과에 나온 주소를 열어 해당 문장이 원문에 있는지 확인합니다.

## 눈여겨볼 점

공개 글을 찾지 못했다는 사실만으로 해당 기능이 없다고 단정할 수 없습니다. 로그인이나 결제가 필요한 자료는 접근 권한과 서비스의 이용 조건을 따릅니다.

## 출처

- [fivetaku/insane-search README](https://github.com/fivetaku/insane-search) — 대상 도구와 공개 자료의 범위.
- [GitHub 저장소 정보](https://api.github.com/repos/fivetaku/insane-search) — 생성일과 라이선스.
- 처음 참고한 자료는 Threads 캡처입니다(2026-04-12).
- [insane-search 공식 README의 자료 수집 흐름도](https://github.com/fivetaku/insane-search) · [원본 파일](https://raw.githubusercontent.com/fivetaku/insane-search/main/assets/pipeline.png) — 프로젝트는 MIT 라이선스를 따릅니다. 이미지의 별도 이용 조건은 확인하지 못했습니다.
