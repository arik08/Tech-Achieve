---
title: Oracle Always Free VM — 개인 서버와 Mac mini 비교 읽기
category: 개발 도구
tags: [Oracle Cloud, OCI, Always Free, 무료 VM, Ampere A1, Mac mini, ARM, 셀프 호스팅]
date: 2026-12-02
checked: 2026-12-01
summary: Oracle Cloud의 상시 무료 컴퓨팅 자원과 개인용 Mac mini를 비교한 Threads 게시물의 맥락을 정리한다. 무료 쿼터는 매력적이지만 데이터센터 VM의 자원·가용성·운영 부담은 집에서 쓰는 컴퓨터와 다르다.
cover: img/oracle-always-free-vm/oci-ampere-a1.png
links:
  - Oracle Always Free 자원 | https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
  - Oracle Always Free compute 세부사항 | https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Compute.htm
  - OCI Ampere A1 인스턴스 화면 | https://docs.oracle.com/ja/learn/oci_graalvm_ampere_a1/index.html
  - Apple Mac mini 사양 | https://www.apple.com/mac-mini/specs/
---

## 한눈에 보기

2026-12-01 Threads 캡처는 고가의 Mac mini와 Oracle 무료 VM을 가격, CPU, 메모리, 저장 공간, 운영체제, 설치 장소로 비교했다. 이 표는 “항상 켜진 원격 Linux 서버를 먼저 써 보라”는 개인적 조언에 가깝다. 두 선택지는 성능과 역할이 달라 단순한 사양 대결로 읽으면 안 된다.

## 핵심 내용

Oracle 문서는 Always Free 대상 OCI Ampere A1 인스턴스에 계정 전체 2 OCPU와 메모리 최대 12GB를 할당할 수 있다고 설명한다. 문서 기준 부팅 볼륨의 최소 크기는 인스턴스당 47GB이며 계정은 Always Free 블록 저장공간 200GB를 제공한다. 다만 저장공간을 인스턴스 부팅 볼륨과 나눠 써야 하므로 “VM 한 대에 200GB”라고 곧장 이해하면 안 된다.

| 관점 | Oracle Always Free VM | 개인용 Mac mini |
|---|---|---|
| 자원 | 계정 쿼터 안에서 OCPU·메모리·블록 저장공간 배분 | 구매한 기기의 CPU·메모리·SSD를 로컬에서 사용 |
| 운영체제 | 선택 가능한 Linux 이미지 등 | macOS |
| 장소·접근 | 클라우드 리전의 원격 인스턴스 | 책상에 놓인 로컬 컴퓨터 |
| 운영 책임 | 네트워크, 보안 업데이트, 계정·쿼터 관리 | 기기·전원·네트워크 관리 |

Always Free 인스턴스는 활동이 낮은 상태가 7일 이어지면 Oracle이 회수할 수 있다고 명시되어 있다. 따라서 개인 프로젝트나 시험용 서버에는 유용할 수 있지만, 데이터가 보존되어야 하는 서비스의 유일한 서버나 고정 성능이 필요한 업무 환경으로 볼 수 없다.

## 써 보려면

작은 웹 서버나 에이전트 실험처럼 원격 Linux가 필요한지, macOS 애플리케이션과 로컬 개발 환경을 한 장비에서 써야 하는지부터 정한다. VM을 선택한다면 실제 사용할 리전의 Always Free 자원표, 인스턴스 생성 가능 여부, 저장공간 배분, 백업 계획을 생성 시점에 다시 확인한다.

## 눈여겨볼 점

- 캡처 속 원화 Mac mini 가격과 모델명은 지역·구성·판매 시점에 따라 달라지므로 본문에서 현재 가격으로 반복하지 않았다.
- Oracle Always Free는 조건과 쿼터가 붙는다. “0원 서버”를 고정된 성능·가용성·영구 보존을 보장하는 상품으로 오해하지 않는다.
- Oracle의 Always Free 안내는 한국 Chuncheon 리전에서 A1을 만들 수 없는 예외를 명시한다. 리전별 가용성을 확인한다.
- 무료 VM에도 운영체제 보안 업데이트, 방화벽, 공개 포트, 데이터 백업을 관리할 책임이 남는다.

## 출처

- [Oracle Always Free Resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm) — OCPU·메모리·저장공간과 유휴 인스턴스 회수 조건을 확인했다.
- [Apple Mac mini 기술 사양](https://www.apple.com/mac-mini/specs/) — 모델과 구성은 공식 사양에서 확인하도록 연결했다.
