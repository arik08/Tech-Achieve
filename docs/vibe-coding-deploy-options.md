---
title: 웹앱 배포 가이드 — 서비스 선택부터 GitHub와 Vercel 연동 확인까지
category: 활용 사례
tags: [배포·호스팅, 비용 비교]
keywords: [무료 요금제]
date: 2026-11-11
checked: 2026-12-12
summary: 정적 사이트, 서버가 필요한 앱, 회원별 데이터를 저장하는 앱의 배포 조건을 비교합니다. GitHub에 올린 변경이 Vercel 운영 주소까지 반영됐는지 확인하는 방법도 다룹니다.
cover: img/vibe-coding-deploy-options/plans.png
links:
  - Vercel 요금 | https://vercel.com/pricing
  - Railway 요금 | https://railway.com/pricing
  - Render 요금 | https://render.com/pricing
  - Vercel과 GitHub 연동 | https://vercel.com/docs/git/vercel-for-github
---

## 한눈에 보기

앱을 배포할 때 먼저 확인할 것은 사용자가 접속한 뒤 서버에서 어떤 코드가 실행되는지입니다. 브라우저가 HTML과 이미지 파일만 읽는 자료실, 요청마다 API를 실행하는 앱, 긴 작업을 처리하는 서버는 서로 다른 실행 환경이 필요합니다.

![Vercel의 요금제 비교 화면](img/vibe-coding-deploy-options/plans.png)

## 핵심 내용

| 내가 만든 것 | 먼저 살펴볼 서비스 | 배포 전에 확인할 점 |
|---|---|---|
| 빌드 결과가 HTML·CSS·JS인 사이트 | [Cloudflare Pages](https://developers.cloudflare.com/pages/framework-guides/deploy-anything/), [Netlify](https://docs.netlify.com/deploy/create-deploys/), [Vercel](https://vercel.com/docs/deployments/environments) | 결과 폴더에 첫 화면과 이미지가 들어 있는지 확인합니다. |
| 서버 프로세스가 HTTP 요청을 받는 앱 | [Render Web Services](https://render.com/docs/web-services) | 서버 시작 명령, 포트와 상태 확인 경로를 지정합니다. |
| 회원별 데이터와 파일을 보관하는 앱 | [Supabase](https://supabase.com/docs) | 인증과 데이터베이스 접근 규칙을 정하고 서로 다른 계정으로 시험합니다. |

화면은 정적 호스팅에 두고 저장 기능만 별도 서비스에 맡길 수도 있습니다. 이때 브라우저로 내려가는 파일에는 관리자 키를 넣지 않습니다.

### GitHub에 올린 변경은 언제 본 주소에 보일까

[Vercel의 GitHub 연동](https://vercel.com/docs/git/vercel-for-github)을 예로 들면 연결한 저장소와 운영 브랜치가 기준입니다. 일반 작업 브랜치에서 만든 미리보기와 운영 주소가 가리키는 배포는 다를 수 있습니다.

1. 저장소 안에서 빌드를 시작할 위치와 결과 폴더를 정합니다.
2. 작업 브랜치의 미리보기에서 새 페이지를 직접 열고 새로 고침합니다. 이미지 경로의 대소문자도 확인합니다.
3. 운영 브랜치에 반영한 뒤 배포 기록의 커밋과 GitHub 커밋을 대조합니다.
4. [운영 주소](https://vercel.com/docs/deployments/environments)에서 바뀐 문구와 이미지가 함께 뜨는지 확인합니다. 로컬 개발 서버만 제공하던 저장·삭제 기능은 따로 점검합니다.

## 써 보려면

이 자료실은 Python으로 Markdown을 읽어 `data.js`를 만듭니다. 생성한 파일을 함께 올리면 브라우저는 서버에서 Python을 실행하지 않아도 자료를 검색할 수 있습니다. 반면 내 컴퓨터의 문서를 휴지통으로 옮기는 기능은 로컬 서버가 맡습니다.

## 눈여겨볼 점

요금을 비교할 때는 월 기본료 외에 전송량, 실행 시간, 저장 용량과 무료 플랜의 이용 범위를 함께 확인합니다. 이미지가 많은 자료실이라면 방문 한 번에 실제로 받은 이미지 크기부터 재는 편이 좋습니다. 위 요금표는 2026-12-12에 본 화면입니다.

## 출처

- [Vercel 환경 구분](https://vercel.com/docs/deployments/environments)과 [Git 연동](https://vercel.com/docs/git/vercel-for-github) — 미리보기와 운영 배포의 차이.
- [Vercel](https://vercel.com/pricing), [Netlify](https://www.netlify.com/pricing/), [Railway](https://railway.com/pricing), [Render](https://render.com/pricing) — 서비스별 요금 및 한도.
- 처음 참고한 자료는 Threads 캡처입니다(2026-04-16).
- [Vercel의 요금제 비교 화면](https://vercel.com/pricing) — 이미지의 별도 이용 조건은 확인하지 못했습니다.
