# TVbox — TVBox 인터페이스 목록

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** [简体中文](README.md) | [English](README.en.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **한국어**

> 공식 사이트: **[tvbox.org](https://www.tvbox.org/)**  
> [TVboxorg](https://github.com/TVboxorg)가 관리하는 저장소로, TVBox 인터페이스 URL을 모아 6시간마다 가용성을 점검합니다.

## 세 가지 오픈소스 프로젝트

| 프로젝트 | 내용 | 링크 |
| --- | --- | --- |
| **TVbox** (이 저장소) | 인터페이스 목록과 가용성 점검 | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | 오픈소스 TV 앱 198종 디렉터리 (공식+미러 다운로드) | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | 권리 관계가 명확한 무료 라이브 소스 모음, 매일 상태 점검 | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

[tvbox.org](https://www.tvbox.org/)가 세 프로젝트의 입구입니다. 설치 도움과 튜토리얼은 [커뮤니티](https://www.tvbox.org/forum.php), 앱 다운로드는 [앱 디렉터리](https://app.tvbox.org/)를 이용하세요.

## 구독 URL (TVBox에 붙여넣기)

| 용도 | URL | 붙여넣을 곳 |
| --- | --- | --- |
| **통합 단일 설정 (권장)** | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json` | 설정 / 인터페이스 |
| 멀티 저장소 목록 | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/tvbox.json` | 멀티 저장소 |
| 전체 목록+상태 | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/list.json` | 보기 전용 |
| 상태 표 | [`dist/status.md`](./dist/status.md) | 보기 전용 |

`official.json`은 사용 가능한 공개 소스를 가져와 `sites`를 합칩니다(CMS 소스는 그대로 병합, CSP 소스는 원래 `jar`를 가능한 한 유지). raw가 느리면 미러 `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json`을 사용하세요.

## 저장소 구성

| 경로 | 설명 |
| --- | --- |
| [`sources.yaml`](./sources.yaml) | 수동 관리 소스 목록 (기준 데이터) |
| [`dist/`](./dist/) | 점검 결과와 생성 파일 (CI, 6시간마다) |
| [`scripts/probe.py`](./scripts/probe.py) | 점검 스크립트 |
| [`scripts/build.py`](./scripts/build.py) | list / tvbox / status 생성 |
| [`scripts/merge.py`](./scripts/merge.py) | sites를 official.json으로 병합 |

## 로컬 실행

```bash
python3 scripts/probe.py
python3 scripts/build.py
python3 scripts/merge.py
```

## 면책 조항

- 이 저장소는 **제3자의 공개 인터페이스 URL만 집계**하고 연결 상태와 형식을 점검합니다. 영상 콘텐츠를 **호스팅하거나 배포하지 않습니다**.
- 소스는 제3자가 관리하며 가용성은 변할 수 있습니다. 점검 결과는 참고용입니다. 오랫동안 죽은 소스는 삭제하지 않고 비활성화(`enabled: false`)합니다.
- 현지 법률과 플랫폼 약관을 지켜 주세요.

## 기여하기

[CONTRIBUTING.md](./CONTRIBUTING.md)를 참고하세요. `sources.yaml`을 수정해 PR을 보내거나, 이슈 템플릿으로 장애 신고·추가 제안을 할 수 있습니다. 공개 인터페이스만 받으며, 크랙이나 유료 계정 공유는 받지 않습니다.

## License

코드와 문서는 [MIT License](./LICENSE)입니다. 제3자 인터페이스의 저작권은 각 작성자에게 있습니다.
