# TVbox — TVBox 인터페이스 인덱스

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** [简体中文](README.zh-CN.md) | [English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **한국어**

> 공식 사이트: **[tvbox.org](https://www.tvbox.org/)**
> [TVboxorg](https://github.com/TVboxorg) 가 유지하는 저장소입니다. TVBox 인터페이스 URL을 수집하고 6시간마다 가용성을 탐지하므로, 붙여 넣는 설정은 최근 탐지에서 살아 있던 소스로 구성됩니다.

## 빠른 시작 (TV에서 약 1분)

리모컨으로 긴 URL을 입력하기는 힘드니, 모든 설정에는 짧은 주소가 있습니다:

1. TVBox 앱을 열고 **설정 → 설정 주소 / 인터페이스**로 이동.
2. 짧은 주소 **`tvbox.org/go/1001`** 을 입력하고 확인. 아래 통합 설정으로 리다이렉트됩니다.
3. 사이트 목록이 로드되면 사이트를 골라 재생.

TVBox 앱이 아직 없으면 [앱 디렉터리](https://app.tvbox.org/)에서 받으세요 (오픈소스 TV 앱 200개, 각 앱마다 짧은 주소와 QR 코드). Downloader로 APK를 설치할 때는 상세 페이지의 짧은 주소를 Downloader URL 칸에 입력하면 됩니다.

## 구독 URL (TVBox에 그대로 붙여넣기)

| 용도 | URL | 짧은 주소 | 붙여넣을 곳 |
| --- | --- | --- | --- |
| **통합 단일 설정 (추천)** | `https://www.tvbox.org/cfg/official.json` | `tvbox.org/go/1001` | 설정 / 인터페이스 |
| 위 설정의 jsDelivr 미러 | `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json` | `tvbox.org/go/1002` | 설정 / 인터페이스 |
| 멀티 저장소 목록 | `https://www.tvbox.org/cfg/tvbox.json` | `tvbox.org/go/1003` | 멀티 저장소 |
| 전체 목록 + 상태 | `https://www.tvbox.org/cfg/list.json` | `tvbox.org/go/1004` | 보기 전용 |
| 상태표 | [`dist/status.md`](./dist/status.md) | — | 보기 전용 |

`official.json`은 탐지에서 사용 가능했던 공개 소스를 가져와 `sites`를 통합합니다 (CMS 소스는 직접 통합, CSP 소스는 원래 `jar`를 가능한 한 유지). 자체 도메인 `cfg/`는 6시간마다 이 저장소에서 동기화됩니다. GitHub raw `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json` 도 됩니다. 상태 배지와 QR 코드가 있는 목록: **[tvbox.org/portal](https://www.tvbox.org/portal/)**.

## 라이브·EPG·앱과 함께 쓰기

| 필요한 것 | 입구 | 짧은 주소 |
| --- | --- | --- |
| VOD 설정 (이 저장소) | [tvbox.org/portal](https://www.tvbox.org/portal/) | `tvbox.org/go/1001` |
| 라이브 소스 (11개 그룹, 매일 상태 점검) | [yuan.tvbox.org](https://yuan.tvbox.org/) | `tvbox.org/go/2001` (중국) … `go/2011` |
| 프로그램 가이드 EPG (CCTV + 주요 위성 채널) | [yuan.tvbox.org/epg.html](https://yuan.tvbox.org/epg.html) | `tvbox.org/go/2012` |
| TV 앱 (오픈소스 200개) | [app.tvbox.org](https://app.tvbox.org/) | 각 상세 페이지에 짧은 주소 |
| m3u / 설정 툴박스 (브라우저에서 병합·중복 제거·검증) | [tvbox.org/toolbox](https://www.tvbox.org/toolbox/) | — |
| 튜토리얼과 커뮤니티 | [tvbox.org/forum.php](https://www.tvbox.org/forum.php) | — |

일반적인 조합: VOD 설정에 `go/1001`, 라이브 구독에 yuan 그룹 하나, EPG 주소에 `tvbox.org/go/2012`.

## 세 가지 오픈소스 프로젝트

| 프로젝트 | 내용 | 링크 |
| --- | --- | --- |
| **TVbox** (이 저장소) | 인터페이스 인덱스와 가용성 탐지 | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | 오픈소스 TV 앱 200개 디렉터리 | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | 합법 무료 라이브 소스 디렉터리, 매일 상태 점검 | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

## 문제 해결

- **설정이 로드되지 않음 / 파싱 실패**: 먼저 TV가 온라인인지 확인 (TV 브라우저로 아무 페이지나 열기). 다음 주소 재확인 — 한 글자만 틀려도 깨집니다. 짧은 주소가 있는 이유입니다. 그래도 안 되면 jsDelivr 미러 `tvbox.org/go/1002`로 교체. 네트워크에 따라 한쪽만 닿을 수 있습니다.
- **사이트 목록은 나오는데 내용이 비어 있음**: 그 소스가 지금 죽었거나 느린 것. 목록의 다른 사이트를 고르세요. 최신 탐지는 [`dist/status.md`](./dist/status.md).
- **재생 버퍼링**: 다른 사이트나 낮은 화질을 시도하고 Wi-Fi 신호 확인, 가능하면 유선 LAN. 원인은 대개 소스나 네트워크이지 설정이 아닙니다.
- **어제는 됐는데 오늘은 안 됨**: 제3자 소스는 오고 갑니다. 설정 다시 로드 (통합 파일은 6시간마다 살아 있던 소스로 재구성) 하거나 `go/1001`과 미러 `go/1002`를 오가세요.
- **라이브에 프로그램명이 안 나옴**: 플레이어 EPG 설정에 `tvbox.org/go/2012` 추가. CCTV와 주요 위성 채널 대상, 그 외는 아직 없습니다.
- **내 m3u/설정 정리**: [툴박스](https://www.tvbox.org/toolbox/)에서 브라우저 내 병합·중복 제거·JSON 검증 가능. 업로드되지 않습니다.

## FAQ

**무료인가요?** 네. 인덱스·탐지·설정은 무료 오픈소스 (MIT). 인터페이스 자체는 제3자 공개 URL입니다.

**업데이트 주기는?** 가용성 탐지 6시간마다. `dist/`와 자체 도메인 `cfg/`도 함께 갱신. 오래 죽은 소스는 `sources.yaml`에서 `enabled: false`로 비활성화하고 삭제하지 않습니다.

**단일 설정 vs 멀티 저장소?** 먼저 통합 단일 설정 `go/1001`. 앱이 저장소 전환을 지원하고 설정째 바꾸고 싶을 때만 멀티 목록 `go/1003`.

**동영상을 호스팅하나요?** 아니요. 공개 인터페이스 URL 집계와 연결성/형식 탐지만 합니다.

**죽은 소스 신고 / 좋은 공개 소스 추천은?** Issue 템플릿 (失效 신고 / 신규 제안) 또는 `sources.yaml` 수정 후 PR. 공개 인터페이스만 — 크랙, 유료 계정 공유, 불법 재송출 불가.

**TVBox 앱 자체는 어디서?** [앱 디렉터리](https://app.tvbox.org/)에 오픈소스 플레이어와 TV 앱, 공식 다운로드 + 미러, 각 앱 짧은 주소 포함.

## 저장소 구성

| 경로 | 설명 |
| --- | --- |
| [`sources.yaml`](./sources.yaml) | 수동 유지 소스 목록 (원본 데이터) |
| [`dist/`](./dist/) | 탐지 결과와 생성된 구독 파일 (CI, 6시간마다) |
| [`scripts/probe.py`](./scripts/probe.py) | 탐지 스크립트 |
| [`scripts/build.py`](./scripts/build.py) | list / tvbox / status 생성 |
| [`scripts/merge.py`](./scripts/merge.py) | sites 통합해 official.json 생성 |

## 로컬 실행

```bash
python3 scripts/probe.py
python3 scripts/build.py
python3 scripts/merge.py
```

## 면책

- 이 저장소는 **제3자 공개 인터페이스 URL을 집계**하고 연결성/형식을 탐지할 뿐, 미디어 콘텐츠를 **호스팅도 배포도 하지 않습니다**.
- 소스는 제3자가 유지하며 가용성은 변합니다. 탐지 결과는 참고용입니다.
- 현지 법률과 플랫폼 약관을 따르세요.

## 기여

[CONTRIBUTING.md](./CONTRIBUTING.md) 참고: `sources.yaml` 수정 후 PR, 또는 Issue 템플릿으로 신고/제안.

## License

코드와 문서는 [MIT License](./LICENSE). 제3자 인터페이스 저작권은 각 저자에게 있습니다.
