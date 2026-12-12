---
title: Cohere Transcribe 2 — 한국어 등 14개 언어를 받아쓰는 오픈 웨이트 모델
category: 모델
tags: [음성 인식, 모델 추론, 벤치마크]
keywords: [음성 전사, 다국어]
date: 2026-12-08
released: 2026-12-07
checked: 2026-12-12
summary: Cohere의 2B·450M 음성 인식 모델이다. 한국어를 포함한 14개 언어를 지원하며, 자동 언어 감지·단어별 시각·원문형 또는 정리형 전사를 제공한다. 가중치는 Apache 2.0으로 공개됐다.
cover: img/cohere-transcribe-2/cover.png
origin: https://cohere.com/blog/transcribe-2
links:
  - Cohere 발표 | https://cohere.com/blog/transcribe-2
  - API 변경 기록 | https://docs.cohere.com/changelog/transcribe-2
  - API 문서 | https://docs.cohere.com/v2/docs/transcribe
  - 2B 모델 카드 | https://huggingface.co/CohereLabs/cohere-transcribe-2.0
  - Nano 모델 카드 | https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
  - 체험 데모 | https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
  - 기술 보고서 | https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07
---

## 한눈에 보기

Cohere Transcribe 2는 음성을 글로 바꾸는 ASR 모델입니다. 큰 모델 `cohere-transcribe-2.0`은 2B, 작은 `cohere-transcribe-2.0-nano`는 450M 파라미터입니다. 두 모델 모두 14개 언어를 지원하고, 가중치를 공개해 직접 실행하거나 Cohere API로 호출할 수 있습니다.

2026-12-07 Cohere가 두 모델을 발표했습니다. 가중치 라이선스는 Apache 2.0입니다.

![Cohere Transcribe 2 공식 이미지](img/cohere-transcribe-2/cover.png)

Cohere 공식 발표에 실린 Transcribe 2 대표 이미지.

## 핵심 내용

### 녹음한 말을 그대로 적거나 읽기 쉽게 정리합니다

`verbatim`은 말더듬, 반복, 추임새를 포함해 들리는 대로 옮깁니다. `clean`은 이런 군더더기를 덜어 읽기 쉽게 정리합니다. 발화 기록이나 인터뷰 원문에는 verbatim이, 회의록 초안이나 받아쓰기에는 clean이 더 알맞을 수 있습니다.

### 14개 언어를 자동으로 알아봅니다

영어·프랑스어·독일어·이탈리아어·스페인어·포르투갈어·그리스어·네덜란드어·폴란드어와 중국어(만다린)·일본어·한국어·베트남어·아랍어를 지원합니다. 요청에서 `language=auto`를 쓰면 음성의 언어를 자동 감지합니다.

### 단어마다 시작·끝 시각을 돌려줍니다

두 모델 모두 단어별 타임스탬프를 출력할 수 있습니다. 결과를 영상 자막이나 검색 가능한 녹취로 연결할 때 단어가 나온 위치를 찾을 수 있습니다. Cohere는 음성과 기준 대본의 단어 정렬(forced alignment) 용도로도 소개합니다.

### 크기와 실행 경로를 고릅니다

| 모델 | 크기 | 알맞은 용도 (Cohere 설명) |
|---|---:|---|
| Transcribe 2 | 2B | 정확도를 우선하는 녹취, 회의·통화·잡음이 섞인 음성 |
| Transcribe 2 Nano | 450M | 메모리나 처리량을 고려하는 기기·대량 처리 |

가중치는 Hugging Face에서 받아 Transformers 또는 vLLM으로 실행할 수 있습니다. Cohere API와 전용 Model Vault도 제공하며, Hugging Face Space에서 데모를 체험할 수 있습니다.

### 공개 벤치마크 수치는 Cohere가 발표한 평가입니다

Cohere는 공개 영어 데이터셋 7개의 평균 WER을 Transcribe 2 4.39%, Nano 5.22%로 보고했습니다. 단어 오류율(WER)은 낮을수록 좋습니다. Cohere가 선택한 데이터와 실행 조건에서 얻은 발표 당시 결과이며, 독립 기관의 종합 순위나 모든 음성 환경의 성능을 뜻하지 않습니다.

### 회의록에서 숫자가 바뀌는 순간

“열다섯 개, 아, 쉰 개로 바꿔 주세요”를 예로 들어 보겠습니다. 발언을 인용할 때는 정정 전후를 모두 남기는 편이 좋습니다. 발주 수량을 뽑을 때는 마지막 값인 50개와 그 말을 한 시각이 필요합니다. 같은 녹음을 두 모드로 전사해 정정 표현이 남았는지, 숫자와 단위가 맞는지, 해당 시각을 누르면 원음으로 돌아갈 수 있는지 확인해 보세요.

## 써 보려면

API는 `POST /v2/audio/transcriptions`에 음성 파일을 보내 사용합니다. Cohere 문서는 FLAC, MP3, MPEG, MPGA, OGG, WAV를 지원한다고 안내합니다.

```bash
curl https://api.cohere.com/v2/audio/transcriptions \
  -H "Authorization: Bearer $CO_API_KEY" \
  -F model=cohere-transcribe-2.0 \
  -F language=auto \
  -F response_format=verbose_json \
  -F 'timestamp_granularities[]=word' \
  -F file=@sample.wav
```

작은 모델을 쓰려면 모델 이름을 `cohere-transcribe-2.0-nano`로 바꿉니다. API는 시험용 무료·요청 제한 키를 제공하며, 실제 한도와 비용은 Cohere의 최신 요금 안내를 확인해야 합니다. 가중치로 직접 실행하는 경로에는 API 키 대신 호환 런타임과 충분한 하드웨어가 필요합니다. 구체적인 최소 사양은 확인한 모델 카드에 명시돼 있지 않습니다.

## 눈여겨볼 점

- Cohere의 높은 순위와 성능 비교는 Cohere가 선택하고 실행한 벤치마크에 기반합니다. 자체 데이터의 언어·마이크·잡음·화자 조건으로 다시 평가해야 합니다.
- Nano는 작지만 450M 모델입니다. 모든 휴대폰이나 노트북에서 별도 최적화 없이 빠르게 돈다고 보장하지 않습니다.
- `clean` 모드는 읽기 편하도록 반복이나 추임새를 없앨 수 있습니다. 법률·의료·조사 기록처럼 원 발화를 보존해야 하는 작업에서는 `verbatim` 결과와 원본 음성을 함께 보관합니다.
- 가중치는 Apache 2.0으로 공개됐지만, API·Model Vault 이용 조건과 요금은 별도입니다.

## 출처

- [Cohere: Introducing Transcribe 2](https://cohere.com/blog/transcribe-2) — 기능, 평가 결과, 실행 방식.
- [Cohere API 변경 기록](https://docs.cohere.com/changelog/transcribe-2) — 발표일, 모델 크기, 언어, 라이선스 및 API 예제.
- [Cohere Transcribe 문서](https://docs.cohere.com/v2/docs/transcribe) — 모델 비교, 입력 파일 형식과 API 안내.
- [CohereLabs 2B 모델 카드](https://huggingface.co/CohereLabs/cohere-transcribe-2.0), [Nano 모델 카드](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) — 구조, 언어, 가중치 라이선스.
- [Hugging Face 데모](https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0) — 브라우저에서 체험하는 공식 Space.
- [Cohere 공식 발표](https://cohere.com/blog/transcribe-2) — 이미지의 별도 이용 조건은 확인하지 못했습니다.
