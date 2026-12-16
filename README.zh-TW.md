# TVbox — TVBox 介面彙總

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** [简体中文](README.md) | [English](README.en.md) | **繁體中文** | [日本語](README.ja.md) | [한국어](README.ko.md)

> 官網：**[tvbox.org](https://www.tvbox.org/)**  
> 本倉庫由 [TVboxorg](https://github.com/TVboxorg) 維護，收集、整理並每 6 小時探測 TVBox 介面位址的可用性。

## 三個開源專案

| 專案 | 是什麼 | 入口 |
| --- | --- | --- |
| **TVbox**（本倉庫） | 介面彙總與可用性探測 | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | 198 款開源電視應用目錄，官方+百度/夸克雙網盤下載 | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | 合規免費直播源目錄，每日健康監測 | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

官網 [tvbox.org](https://www.tvbox.org/) 是三者的入口；安裝排錯、教學與交流去[社群](https://www.tvbox.org/forum.php)，軟體下載去[應用目錄](https://app.tvbox.org/)。

## 訂閱位址（可直接填入 TVBox）

| 用途 | 位址 | 填哪裡 |
| --- | --- | --- |
| **單倉聚合（推薦直用）** | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json` | 「設定位址 / 介面」 |
| 多倉清單 | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/tvbox.json` | 「多倉 / 倉庫」 |
| 完整清單（含狀態） | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/list.json` | 僅查看 |
| 可讀狀態表 | [`dist/status.md`](./dist/status.md) | 僅查看 |

`official.json` 會拉取探測可用的公開線路，跨源拼合 `sites`（標準 CMS 源直接合併；CSP 源盡量帶上原線路 `jar`），生成一份可貼進 TVBox 的設定。raw 較慢時可用鏡像 `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json`。

## 倉庫內容

| 路徑 | 說明 |
| --- | --- |
| [`sources.yaml`](./sources.yaml) | 人工維護的介面源（權威資料） |
| [`dist/`](./dist/) | 探測結果與生成的訂閱檔案（CI 每 6 小時更新） |
| [`scripts/probe.py`](./scripts/probe.py) | 探測腳本 |
| [`scripts/build.py`](./scripts/build.py) | 生成 list / tvbox / status |
| [`scripts/merge.py`](./scripts/merge.py) | 跨線路拼 sites → official.json |

## 本地執行

```bash
python3 scripts/probe.py
python3 scripts/build.py
python3 scripts/merge.py
```

## 說明與免責

- 本倉庫**只彙總第三方公開介面 URL**，並做連通性/格式探測，**不託管、不分發**具體影視或直播內容。
- 介面由第三方維護，可用性會變化；探測結果僅供參考。長期失效的源會被停用（`enabled: false`），不直接刪除。
- 請遵守當地法律法規與平台條款，合理使用。

## 貢獻

見 [CONTRIBUTING.md](./CONTRIBUTING.md)：編輯 `sources.yaml` 後提交 PR，或用 Issue 模板回報失效/建議新增。只收公開介面，不收破解與付費共享帳號類。

## License

程式碼與文件以 [MIT](./LICENSE) 發布；第三方介面版權歸原作者所有。
