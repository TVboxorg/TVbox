# TVbox — TVBox インターフェース索引

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** [简体中文](README.zh-CN.md) | [English](README.md) | [繁體中文](README.zh-TW.md) | **日本語** | [한국어](README.ko.md)

> 公式サイト：**[tvbox.org](https://www.tvbox.org/)**
> [TVboxorg](https://github.com/TVboxorg) が維持するリポジトリ。TVBox インターフェース URL を収集し、6 時間ごとに可用性を探測するので、貼り付ける設定は直近の探測で生きていたソースから組み立てられます。

## クイックスタート（テレビで約 1 分）

リモコンで長い URL を打つのは大変なので、各設定には短縮アドレスがあります：

1. TVBox アプリを開き、**設定 → 設定アドレス / インターフェース**へ。
2. 短縮アドレス **`tvbox.org/go/1001`** を入力して確定。下の統合設定へリダイレクトされます。
3. サイト一覧が読み込まれたら、サイトを選んで再生。

TVBox アプリがまだ無い場合は[アプリ目録](https://app.tvbox.org/)から（オープンソースのテレビアプリ 200 本、各アプリに短縮アドレスと QR コード付き）。Downloader で APK を入れる時は、詳細ページの短縮アドレスを Downloader の URL 欄に入力してください。

## 購読 URL（TVBox にそのまま貼り付け）

| 用途 | URL | 短縮アドレス | 貼り付け先 |
| --- | --- | --- | --- |
| **統合シングル設定（推奨）** | `https://www.tvbox.org/cfg/official.json` | `tvbox.org/go/1001` | 設定 / インターフェース |
| 上記の jsDelivr ミラー | `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json` | `tvbox.org/go/1002` | 設定 / インターフェース |
| マルチリポジトリ一覧 | `https://www.tvbox.org/cfg/tvbox.json` | `tvbox.org/go/1003` | マルチリポジトリ |
| 全一覧＋状態 | `https://www.tvbox.org/cfg/list.json` | `tvbox.org/go/1004` | 閲覧のみ |
| 状態表 | [`dist/status.md`](./dist/status.md) | — | 閲覧のみ |

`official.json` は探測で使えた公開ソースを取得し、`sites` を統合します（CMS ソースは直接統合、CSP ソースは元の `jar` を可能な限り保持）。自社ドメイン `cfg/` は 6 時間ごとに本リポジトリから同期。GitHub raw `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json` も使えます。状態バッジと QR コード付きの一覧：**[tvbox.org/portal](https://www.tvbox.org/portal/)**。

## ライブ・EPG・アプリと組み合わせる

| 必要なもの | 入口 | 短縮アドレス |
| --- | --- | --- |
| VOD 設定（本リポジトリ） | [tvbox.org/portal](https://www.tvbox.org/portal/) | `tvbox.org/go/1001` |
| ライブソース（11 グループ、毎日健全性チェック） | [yuan.tvbox.org](https://yuan.tvbox.org/) | `tvbox.org/go/2001`（中国）… `go/2011` |
| 番組表 EPG（CCTV＋主要衛星チャンネル） | [yuan.tvbox.org/epg.html](https://yuan.tvbox.org/epg.html) | `tvbox.org/go/2012` |
| テレビアプリ（オープンソース 200 本） | [app.tvbox.org](https://app.tvbox.org/) | 各詳細ページに短縮アドレス |
| m3u / 設定ツールボックス（ブラウザ内で統合・重複除去・検証） | [tvbox.org/toolbox](https://www.tvbox.org/toolbox/) | — |
| チュートリアルとコミュニティ | [tvbox.org/forum.php](https://www.tvbox.org/forum.php) | — |

典型的な組み合わせ：VOD 設定に `go/1001`、ライブ購読に yuan のグループを 1 つ、EPG アドレスに `tvbox.org/go/2012`。

## 3 つのオープンソースプロジェクト

| プロジェクト | 内容 | リンク |
| --- | --- | --- |
| **TVbox**（本リポジトリ） | インターフェース索引と可用性探測 | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | オープンソースのテレビアプリ 200 本の目録 | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | 合規な無料ライブソース目録、毎日健全性チェック | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

## トラブルシューティング

- **設定が読み込めない / 解析失敗**：まずテレビがオンラインか確認（テレビのブラウザで適当なページを開く）。次にアドレスを再確認——1 文字違うだけで壊れます。短縮アドレスがあるのはそのためです。それでも駄目なら jsDelivr ミラー `tvbox.org/go/1002` へ切り替え。ネットワークによっては片方しか届きません。
- **サイト一覧は出るが中身が空**：そのソースが今落ちているか遅いだけ。一覧の別サイトを選んでください。最新探測は [`dist/status.md`](./dist/status.md)。
- **再生が止まる・バッファリング**：別サイトや低画質を試し、Wi-Fi 信号を確認、有線 LAN が使えれば有線に。原因はたいていソースかネットワークで、設定ではありません。
- **昨日は見えたのに今日は駄目**：第三者ソースは出入りが激しいものです。設定を再読み込み（統合ファイルは 6 時間ごとに生きていたソースで再構築）するか、`go/1001` とミラー `go/1002` を切り替えてください。
- **ライブに番組名が出ない**：プレイヤーの EPG 設定に `tvbox.org/go/2012` を追加。対象は CCTV と主要衛星チャンネル、その他は未対応です。
- **自分の m3u/設定を整理したい**：[ツールボックス](https://www.tvbox.org/toolbox/)でブラウザ内統合・重複除去・JSON 検証ができます。アップロードはされません。

## FAQ

**無料ですか？** はい。索引・探測・設定は無料でオープンソース（MIT）。インターフェース自体は第三者の公開 URL です。

**更新頻度は？** 可用性探測は 6 時間ごと。`dist/` と自社ドメイン `cfg/` も連動して更新。長く落ちたソースは `sources.yaml` で `enabled: false` にして無効化し、削除はしません。

**シングル設定とマルチリポジトリ、どちら？** まず統合シングル設定 `go/1001`。アプリが倉庫切替に対応し、設定ごと切り替えたい時だけマルチ一覧 `go/1003` を。

**動画コンテンツはホストしていますか？** いいえ。公開インターフェース URL の集約と接続性/形式の探測のみです。

**死んだソースの報告 / 良い公開ソースの推薦は？** Issue テンプレート（失效報告 / 新規提案）か、`sources.yaml` を編集して PR を。公開インターフェースのみ——クラック、有料アカウント共有、海賊リ配信は不可。

**TVBox アプリ自体はどこで？** [アプリ目録](https://app.tvbox.org/)にオープンソースのプレイヤーとテレビアプリ、公式ダウンロード＋ミラー、各アプリ短縮アドレス付き。

## リポジトリ構成

| パス | 説明 |
| --- | --- |
| [`sources.yaml`](./sources.yaml) | 手動維持のソース一覧（正データ） |
| [`dist/`](./dist/) | 探測結果と生成された購読ファイル（CI、6 時間ごと） |
| [`scripts/probe.py`](./scripts/probe.py) | 探測スクリプト |
| [`scripts/build.py`](./scripts/build.py) | list / tvbox / status 生成 |
| [`scripts/merge.py`](./scripts/merge.py) | sites を統合して official.json 生成 |

## ローカル実行

```bash
python3 scripts/probe.py
python3 scripts/build.py
python3 scripts/merge.py
```

## 免責

- 本リポジトリは**第三者の公開インターフェース URL を集約**し接続性/形式を探測するのみで、メディアコンテンツを**ホストも配布もしません**。
- ソースは第三者が維持し、可用性は変わります。探測結果は参考用です。
- 現地の法律とプラットフォーム規約に従ってください。

## 貢献

[CONTRIBUTING.md](./CONTRIBUTING.md) を参照：`sources.yaml` を編集して PR、または Issue テンプレートで失效報告/新規提案。

## License

コードとドキュメントは [MIT License](./LICENSE)。第三者インターフェースの著作権は各作者に帰属します。
