---
title: 코드로 영상 만들기 — 프롬프트부터 뮤직비디오 소스까지 GitHub 저장소 8곳
category: 활용 사례
tags: [영상 제작, 도구 모음, 코딩 에이전트]
keywords: [GPT-6.3, Claude Opus 5.5, Claude Code, 모션 그래픽, MG, 카라오케, 뮤직비디오, p5.js, FFmpeg, 애니메이션]
date: 2026-12-13
released: 2026-09-22
checked: 2026-12-13
summary: 영상에 쓴 프롬프트를 찾고, 10초짜리 모션 그래픽의 코드를 열어 보고, 같은 노래를 가사와 손그림으로 각각 연출한 두 프로젝트를 비교합니다.
cover: img/code-video-repos/styles.webp
links:
  - awesome-opus5-5-videos | https://github.com/yihui-dev/awesome-opus5-5-videos
  - lemo-opuscar | https://github.com/lemomo-ai/lemo-opuscar
  - pdoom-video | https://github.com/mexicat/pdoom-video
  - PDoomVideo | https://github.com/JohnHeibel/PDoomVideo
  - mg-styles-15 | https://github.com/Vincentwei1021/mg-styles-15
  - ClaudeAnimationBase | https://github.com/JohnHeibel/ClaudeAnimationBase
  - awesome-claude-5-5-videos | https://github.com/athemeroy/awesome-claude-5-5-videos
  - opus-video-prompts | https://github.com/joeseesun/opus-video-prompts
---

## 한눈에 보기

처음 한 편을 만들어 보려면 **mg-styles-15**에서 마음에 드는 10초 영상을 고른다. 완성본과 프롬프트, 소스가 함께 있어 ‘글자를 박자에 맞춰 띄워 달라’는 주문이 실제로 어떤 코드가 되는지 찾아보기 좋다.

여기서 코딩 에이전트가 만드는 것은 시간에 따라 화면을 그리는 프로그램이다. 예를 들어 초당 60프레임으로 10초를 만들려면 프레임 600장을 그려 영상으로 묶는다. 자막이 반 박자 늦으면 코드에서 등장 시점을 고쳐 다시 렌더링할 수 있다.

![선화, 등각 투상, 픽셀 아트 등 15개 모션 디자인 예시](img/code-video-repos/styles.webp)

Vincentwei1021의 mg-styles-15 공식 표지에서 첫 프레임을 축소했다. 프로젝트 제작물은 MIT로 공개됐고 외부 소재에는 각자의 이용 조건이 적용된다.

공개일은 여덟 저장소 중 GitHub에 가장 먼저 만들어진 JohnHeibel/PDoomVideo의 생성일(UTC)을 기준으로 삼았다. 아래 수치는 2026-12-13에 확인했다.

## 프롬프트를 찾는 세 가지 방법

| 저장소 | 어떤 자료를 찾을 때 좋은가 |
|---|---|
| [awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | 영상과 재현 결과를 나란히 보고 싶을 때. README는 프롬프트 703개와 브라우저에서 볼 수 있는 재현작 418개를 소개한다. 제작자가 프롬프트를 공개하지 않은 항목에는 원 게시물이 연결된다. |
| [awesome-claude-5-5-videos](https://github.com/athemeroy/awesome-claude-5-5-videos) | 제작자가 무슨 도구를 썼는지 출처까지 따라가고 싶을 때. 모델별로 분류한 목록에서 Opus 5.5 사례는 311건이다. 사례 수와 공개 프롬프트 수는 다르다. |
| [opus-video-prompts](https://github.com/joeseesun/opus-video-prompts) | 중국어로 정리된 사례에서 지시문을 바로 읽고 싶을 때. 공개 사례 54건 중 전문을 실은 프롬프트는 18개다. |

## 원하는 화면을 만드는 세 가지 출발점

| 저장소 | 먼저 열어 볼 곳 |
|---|---|
| [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | 스타일마다 10초 완성본과 프롬프트, 코드가 있다. 첫 예제인 `demos/01-flat-vector`에서 도형의 움직임을 살펴본다. |
| [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 갤러리에서 99가지 연출 중 하나를 고르고 해당 폴더의 `STYLE.md`와 `DEMO.md`를 비교한다. 일부 스타일은 별도 이미지 생성 도구가 필요하다. |
| [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | 손그림 캐릭터의 눈과 입, 자세를 바꾸는 p5.js 예제다. `src/clawd.js`의 `EMO`에 표정 31종이 정의돼 있다. `studio.html?loop=emotions`에서 표정 변화를 확인할 수 있다. |

## 같은 노래를 글자와 손그림으로 연출한 두 프로젝트

두 팀은 같은 곡 **I’m Upping My P(doom)**을 다르게 연출했다. 한 소절을 골라 화면에서 무엇이 박자에 맞춰 바뀌는지 비교해 보자.

| 비교할 부분 | mexicat의 [pdoom-video](https://github.com/mexicat/pdoom-video) | JohnHeibel의 [PDoomVideo](https://github.com/JohnHeibel/PDoomVideo) |
|---|---|---|
| 화면의 중심 | 단어마다 강조가 바뀌는 카라오케 자막 | 손그림 캐릭터의 연기와 장면 전환 |
| 먼저 읽을 파일 | `data/lyrics.json`에서 단어 시점을 보고 `docs/TREATMENT.md`에서 연출 의도를 읽는다. | `STORYBOARD.md`에서 장면 순서를 보고 `src/`에서 동작을 찾는다. |
| 영상 출력 | 기본 1080p 60fps. 렌더링 명령에 `--scale 2`를 쓰면 4K 60fps로 출력한다. | `render.mjs`가 Chrome에서 프레임을 그리고 FFmpeg로 음악과 합친다. |

JohnHeibel은 이 뮤직비디오에서 캐릭터를 그리는 부분을 따로 정리해 ClaudeAnimationBase를 만들었다. 표정만 실험하고 싶다면 작은 예제부터 시작하면 된다.

## 10초짜리 영상으로 시험해 보기

mg-styles-15의 첫 예제에는 Node.js 22.12 이상, Python 3.11 이상, Chrome, FFmpeg가 필요하다. Chrome을 자동으로 찾지 못하면 `MG_CHROME`에 실행 파일 경로를 지정한다.

```bash
git clone https://github.com/Vincentwei1021/mg-styles-15.git
cd mg-styles-15
npm install
python -m pip install -r requirements.txt
python demos/01-flat-vector/audio.py
node harness/render.mjs demos/01-flat-vector
```

README에 나온 출력 위치는 `demos/01-flat-vector/out/video.mp4`다. 음악과 효과음은 렌더링 전에 `audio.py`로 만든다. 원본을 한 번 확인한 뒤 코딩 에이전트에 다음처럼 요청해 볼 수 있다.

> 첫 예제를 새 폴더에 복사해 10초짜리 공정 소개 영상으로 바꿔 줘. 0~3초에는 원료가 모이고, 3~7초에는 압연기를 지나며 길어지고, 마지막 3초에는 코일로 감기게 해 줘. 코드를 작성하기 전에 장면별 구도를 보여 줘. 렌더링 후에는 2초, 5초, 9초 화면을 뽑아 한글 자막과 도형이 겹치는지 확인해 줘.

## 눈여겨볼 점

- 전달받은 글의 스타일 51개와 Opus 사례 301건은 현재 README 기준으로 각각 99개와 311건이다. GPT-6.3이 Opus 5.5의 결과를 뛰어넘는다는 주장은 이 자료만으로 확인할 수 없다. 여기서는 영상을 직접 렌더링하거나 모델별 품질을 비교하지 않았다.
- Lemo-Opuscar는 코드에 MIT, 문서에 CC BY-NC 4.0, 데모 영상에 CC BY 4.0을 적용한다. mexicat의 MIT 라이선스에서 음원과 가사는 제외된다. 다른 프로젝트의 코드나 음악을 가져올 때도 각각의 이용 조건을 확인한다.
- 그리기·3D·후처리 도구를 따로 고르려면 [AI 애니메이션용 GitHub 도구 15개](animation-toolbox-github.md)를 참고한다.

## 출처

- [awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos), [awesome-claude-5-5-videos](https://github.com/athemeroy/awesome-claude-5-5-videos), [opus-video-prompts](https://github.com/joeseesun/opus-video-prompts) — 사례 수, 원 게시물과 공개 프롬프트 구분
- [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar), [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) — 스타일 목록, 렌더링 방법과 이용 조건. [표지 원본](https://github.com/Vincentwei1021/mg-styles-15/blob/main/docs/readme/cover.webp)
- [pdoom-video](https://github.com/mexicat/pdoom-video), [PDoomVideo](https://github.com/JohnHeibel/PDoomVideo) — 가사 동기화, 스토리보드, 영상 출력 방식
- [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase)와 [표정 정의 코드](https://github.com/JohnHeibel/ClaudeAnimationBase/blob/main/src/clawd.js) — 캐릭터 예제와 표정 수
