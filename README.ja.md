# TVbox — TVBox インターフェース一覧

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** [简体中文](README.md) | [English](README.en.md) | [繁體中文](README.zh-TW.md) | **日本語** | [한국어](README.ko.md)

> 公式サイト：**[tvbox.org](https://www.tvbox.org/)**  
> [TVboxorg](https://github.com/TVboxorg) がメンテナンスするリポジトリです。TVBox のインターフェース URL を集め、6 時間ごとに可用性をチェックします。

## 3 つのオープンソースプロジェクト

| プロジェクト | 内容 | リンク |
| --- | --- | --- |
| **TVbox**（本リポジトリ） | インターフェース一覧と可用性チェック | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | オープンソース TV アプリ 198 本のディレクトリ（公式＋ミラー配布） | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | 権利関係の明確な無料ライブ配信ソース集、毎日ヘルスチェック | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

[tvbox.org](https://www.tvbox.org/) が 3 つの入口です。設定の相談やチュートリアルは[コミュニティ](https://www.tvbox.org/forum.php)、アプリの入手は[アプリディレクトリ](https://app.tvbox.org/)へ。

## 購読 URL（TVBox に貼り付け）

| 用途 | URL | 貼り付け先 |
| --- | --- | --- |
| **統合シングル設定（推奨）** | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json` | 設定 / インターフェース |
| マルチリポジトリ一覧 | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/tvbox.json` | マルチリポジトリ |
| 全一覧＋状態 | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/list.json` | 閲覧のみ |
| 状態表 | [`dist/status.md`](./dist/status.md) | 閲覧のみ |

`official.json` は利用可能な公開ソースを取得し、`sites` を統合します（CMS ソースはそのまま統合、CSP ソースは元の `jar` を可能な限り保持）。raw が遅い場合はミラー `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json` をお試しください。

## リポジトリ構成

| パス | 説明 |
| --- | --- |
| [`sources.yaml`](./sources.yaml) | 手動メンテナンスのソース一覧（正データ） |
| [`dist/`](./dist/) | チェック結果と生成ファイル（CI、6 時間ごと） |
| [`scripts/probe.py`](./scripts/probe.py) | チェックスクリプト |
| [`scripts/build.py`](./scripts/build.py) | list / tvbox / status を生成 |
| [`scripts/merge.py`](./scripts/merge.py) | sites を official.json に統合 |

## ローカル実行

```bash
python3 scripts/probe.py
python3 scripts/build.py
python3 scripts/merge.py
```

## 免責事項

- 本リポジトリは**第三者の公開インターフェース URL を集約**し、接続性と形式をチェックするだけです。映像コンテンツの**ホスティングや配布は行いません**。
- ソースは第三者が管理しており、可用性は変わります。チェック結果は参考情報です。長期間使えないソースは削除せず無効化（`enabled: false`）します。
- 現地の法律と各プラットフォームの規約を守ってください。

## コントリビューション

[CONTRIBUTING.md](./CONTRIBUTING.md) を参照してください。`sources.yaml` を編集して PR を送るか、Issue テンプレートで障害報告・追加提案ができます。公開インターフェースのみ受け付け、クラックや有料アカウント共有は対象外です。

## License

コードとドキュメントは [MIT License](./LICENSE) です。第三者のインターフェースの著作権は各作者に帰属します。
