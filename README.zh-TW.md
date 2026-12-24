# TVbox — TVBox 介面彙總

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** [简体中文](README.zh-CN.md) | [English](README.md) | **繁體中文** | [日本語](README.ja.md) | [한국어](README.ko.md)

> 官網：**[tvbox.org](https://www.tvbox.org/)**
> 本倉庫由 [TVboxorg](https://github.com/TVboxorg) 維護，收集整理 TVBox 介面位址並每 6 小時探測可用性，你填進去的設定由最近一輪探測還活著的源拼成。

## 快速上手（電視上約一分鐘）

用遙控器敲長位址太痛苦，所以每份設定都有短位址：

1. 打開 TVBox 應用，進**設定 → 設定位址 / 介面**。
2. 輸入短位址 **`tvbox.org/go/1001`** 確認，它會跳轉到下面的單倉聚合設定。
3. 等站點清單載入出來，選一個站點就能看。

還沒有 TVBox 應用？去[應用目錄](https://app.tvbox.org/)下載（200 款開源電視應用，每款都有短位址和 QR Code）。用 Downloader 裝 APK 時，把應用詳情頁的短位址填進 Downloader 的位址框，不用敲完整下載連結。

## 訂閱位址（可直接填入 TVBox）

| 用途 | 位址 | 短位址 | 填哪裡 |
| --- | --- | --- | --- |
| **單倉聚合（推薦直用）** | `https://www.tvbox.org/cfg/official.json` | `tvbox.org/go/1001` | 「設定位址 / 介面」 |
| 上面的 jsDelivr 鏡像 | `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json` | `tvbox.org/go/1002` | 「設定位址 / 介面」 |
| 多倉清單 | `https://www.tvbox.org/cfg/tvbox.json` | `tvbox.org/go/1003` | 「多倉 / 倉庫」 |
| 完整清單（含狀態） | `https://www.tvbox.org/cfg/list.json` | `tvbox.org/go/1004` | 僅查看 |
| 可讀狀態表 | [`dist/status.md`](./dist/status.md) | — | 僅查看 |

`official.json` 會拉取探測可用的公開線路，跨源拼合 `sites`（標準 CMS 源直接合併；CSP 源盡量帶上原線路 `jar`），生成一份可貼進 TVBox 的設定。自有網域 `cfg/` 每 6 小時從本倉庫同步；GitHub raw `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json` 也能用。更多設定帶即時狀態和 QR Code：**[tvbox.org/tw/portal](https://www.tvbox.org/tw/portal/)**。

## 和直播源、節目單、應用組合使用

點播設定只是一塊，tvbox.org 全套這樣配：

| 需求 | 入口 | 短位址 |
| --- | --- | --- |
| 點播介面（本倉庫） | [tvbox.org/tw/portal](https://www.tvbox.org/tw/portal/) | `tvbox.org/go/1001` |
| 直播源（11 組，每日健康監測） | [yuan.tvbox.org](https://yuan.tvbox.org/) | `tvbox.org/go/2001`（中國）… `go/2011` |
| 節目單 EPG（央視+主要衛視） | [yuan.tvbox.org/epg.html](https://yuan.tvbox.org/epg.html) | `tvbox.org/go/2012` |
| 電視應用（200 款開源應用） | [app.tvbox.org](https://app.tvbox.org/) | 每款詳情頁有自己的短位址 |
| m3u / 設定工具箱（合併去重校驗，瀏覽器本地跑） | [tvbox.org/toolbox](https://www.tvbox.org/toolbox/) | — |
| 教學與社群 | [tvbox.org/forum.php](https://www.tvbox.org/forum.php) | — |

常用組合：點播設定填 `go/1001`，直播訂閱加一組 yuan 直播源，EPG 位址填 `tvbox.org/go/2012`，節目單就能顯示節目名。

## 三個開源專案

| 專案 | 是什麼 | 入口 |
| --- | --- | --- |
| **TVbox**（本倉庫） | 介面彙總與可用性探測 | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | 200 款開源電視應用目錄，官方+百度/夸克雙網盤下載 | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | 合規免費直播源目錄，每日健康監測 | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

## 填不進去這樣排查

- **設定載入失敗 / 解析失敗**：先確認電視能上網（電視瀏覽器隨便開個網頁）。再核對位址，一個字元錯就全錯，所以才有短位址。還不行就換 jsDelivr 鏡像 `tvbox.org/go/1002`，有些網路只通其中一個。
- **站點清單出來了，某個站點是空的**：那個源此刻掛了或太慢，換清單裡別的站點，聚合設定裡有很多。最新探測看 [`dist/status.md`](./dist/status.md)。
- **播放卡頓緩衝**：先換站點或降一檔畫質，再查 Wi-Fi 訊號，能插網路線就插網路線。卡頓多半是源或網路，不是設定的問題。
- **昨天能看今天不行**：第三方源來來去去很正常。重新載入設定（聚合檔案每 6 小時按探測存活的源重建），或在 `go/1001` 與鏡像 `go/1002` 之間切換。
- **直播沒有節目名**：在播放器 EPG 設定裡填 `tvbox.org/go/2012`。覆蓋央視和主要衛視，其他頻道暫無節目單。
- **想檢查整理自己的 m3u/設定**：[工具箱](https://www.tvbox.org/toolbox/)能在瀏覽器本地合併去重 m3u、校驗 TVBox 設定 JSON，不上傳任何檔案。

## 常見問題

**收費嗎？** 不收。索引、探測、設定全免費開源（MIT），介面本身是第三方公開位址。

**多久更新一次？** 可用性探測每 6 小時一輪，`dist/` 和自有網域 `cfg/` 隨之刷新。長期失效的源在 `sources.yaml` 裡設 `enabled: false` 停用，不刪行，歷史可查。

**單倉還是多倉？** 先用單倉聚合 `go/1001`，一個位址很多站點。應用支援多倉、想整倉切換時再用多倉清單 `go/1003`。

**倉庫裡有影視內容嗎？** 沒有。只彙總公開介面 URL 並做連通性/格式探測，內容歸第三方源所有。

**發現失效源 / 有好的公開源推薦？** 用 Issue 模板（失效回報 / 新增建議），或改 `sources.yaml` 提 PR。只收公開介面，不收破解、付費帳號共享、盜版轉播。

**TVBox 應用本身去哪下？** [應用目錄](https://app.tvbox.org/)有開源播放器和電視應用，官方下載加百度/夸克鏡像，每款帶短位址方便電視上輸入。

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
- 介面由第三方維護，可用性會變化；探測結果僅供參考。
- 請遵守當地法律法規與平台條款，合理使用。

## 貢獻

見 [CONTRIBUTING.md](./CONTRIBUTING.md)：編輯 `sources.yaml` 後提交 PR，或用 Issue 模板回報失效/建議新增。

## License

程式碼與文件以 [MIT](./LICENSE) 發布；第三方介面版權歸原作者所有。
