# TVbox — TVBox 接口汇总

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** **简体中文** | [English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md)

> 官网：**[tvbox.org](https://www.tvbox.org/)**
> 本仓库由 [TVboxorg](https://github.com/TVboxorg) 维护，收集整理 TVBox 接口地址并每 6 小时探测可用性，你填进去的配置由最近一轮探测还活着的源拼成。

## 快速上手（电视上约一分钟）

用遥控器敲长地址太痛苦，所以每份配置都有短地址：

1. 打开 TVBox 应用，进**设置 → 配置地址 / 接口**。
2. 输入短地址 **`tvbox.org/go/1001`** 确认，它会跳转到下面的单仓聚合配置。
3. 等站点列表加载出来，选一个站点就能看。

还没有 TVBox 应用？去[应用目录](https://app.tvbox.org/)下载（200 款开源电视应用，每款都有短地址和二维码）。用 Downloader 装 APK 时，把应用详情页的短地址填进 Downloader 的地址框，不用敲完整下载链接。

## 订阅地址（可直接填入 TVBox）

| 用途 | 地址 | 短地址 | 填哪里 |
| --- | --- | --- | --- |
| **单仓聚合（推荐直用）** | `https://www.tvbox.org/cfg/official.json` | `tvbox.org/go/1001` | 「配置地址 / 接口」 |
| 上面的 jsDelivr 镜像 | `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json` | `tvbox.org/go/1002` | 「配置地址 / 接口」 |
| 多仓列表 | `https://www.tvbox.org/cfg/tvbox.json` | `tvbox.org/go/1003` | 「多仓 / 仓库」 |
| 完整列表（含状态） | `https://www.tvbox.org/cfg/list.json` | `tvbox.org/go/1004` | 仅查看 |
| 可读状态表 | [`dist/status.md`](./dist/status.md) | — | 仅查看 |

`official.json` 会拉取探测可用的公开线路，跨源拼合 `sites`（标准 CMS 源直接合并；CSP 源尽量带上原线路 `jar`），生成一份可粘贴进 TVBox 的配置。自有域名 `cfg/` 每 6 小时从本仓库同步；GitHub raw `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json` 也能用。更多配置带实时状态和二维码：**[tvbox.org/portal](https://www.tvbox.org/portal/)**。

## 和直播源、节目单、应用组合使用

点播配置只是一块，tvbox.org 全套这样配：

| 需求 | 入口 | 短地址 |
| --- | --- | --- |
| 点播接口（本仓库） | [tvbox.org/portal](https://www.tvbox.org/portal/) | `tvbox.org/go/1001` |
| 直播源（11 组，每日健康监测） | [yuan.tvbox.org](https://yuan.tvbox.org/) | `tvbox.org/go/2001`（中国）… `go/2011` |
| 节目单 EPG（央视+主要卫视） | [yuan.tvbox.org/epg.html](https://yuan.tvbox.org/epg.html) | `tvbox.org/go/2012` |
| 电视应用（200 款开源应用） | [app.tvbox.org](https://app.tvbox.org/) | 每款详情页有自己的短地址 |
| m3u / 配置工具箱（合并去重校验，浏览器本地跑） | [tvbox.org/toolbox](https://www.tvbox.org/toolbox/) | — |
| 教程与社区 | [tvbox.org/forum.php](https://www.tvbox.org/forum.php) | — |

常用组合：点播配置填 `go/1001`，直播订阅加一组 yuan 直播源，EPG 地址填 `tvbox.org/go/2012`，节目单就能显示节目名。

## 三个开源项目

| 项目 | 是什么 | 入口 |
| --- | --- | --- |
| **TVbox**（本仓库） | 接口汇总与可用性探测 | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | 200 款开源电视应用目录，官方+百度/夸克双网盘下载 | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | 合规免费直播源目录，每日健康监测 | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

## 填不进去这样排查

- **配置加载失败 / 解析失败**：先确认电视能上网（电视浏览器随便开个网页）。再核对地址，一个字符错就全错，所以才有短地址。还不行就换 jsDelivr 镜像 `tvbox.org/go/1002`，有些网络只通其中一个。
- **站点列表出来了，某个站点是空的**：那个源此刻挂了或太慢，换列表里别的站点，聚合配置里有很多。最新探测看 [`dist/status.md`](./dist/status.md)。
- **播放卡顿缓冲**：先换站点或降一档清晰度，再查 Wi-Fi 信号，能插网线就插网线。卡顿多半是源或网络，不是配置的问题。
- **昨天能看今天不行**：第三方源来来去去很正常。重新加载配置（聚合文件每 6 小时按探测存活的源重建），或在 `go/1001` 与镜像 `go/1002` 之间切换。
- **直播没有节目名**：在播放器 EPG 设置里填 `tvbox.org/go/2012`。覆盖央视和主要卫视，其他频道暂无节目单。
- **想检查整理自己的 m3u/配置**：[工具箱](https://www.tvbox.org/toolbox/)能在浏览器本地合并去重 m3u、校验 TVBox 配置 JSON，不上传任何文件。

## 常见问题

**收费吗？** 不收。索引、探测、配置全免费开源（MIT），接口本身是第三方公开地址。

**多久更新一次？** 可用性探测每 6 小时一轮，`dist/` 和自有域名 `cfg/` 随之刷新。长期失效的源在 `sources.yaml` 里设 `enabled: false` 停用，不删行，历史可查。

**单仓还是多仓？** 先用单仓聚合 `go/1001`，一个地址很多站点。应用支持多仓、想整仓切换时再用多仓列表 `go/1003`。

**仓库里有影视内容吗？** 没有。只汇总公开接口 URL 并做连通性/格式探测，内容归第三方源所有。

**发现失效源 / 有好的公开源推荐？** 用 Issue 模板（失效报告 / 新增建议），或改 `sources.yaml` 提 PR。只收公开接口，不收破解、付费账号共享、盗版转播。

**TVBox 应用本身去哪下？** [应用目录](https://app.tvbox.org/)有开源播放器和电视应用，官方下载加百度/夸克镜像，每款带短地址方便电视上输入。

## 仓库内容

| 路径 | 说明 |
| --- | --- |
| [`sources.yaml`](./sources.yaml) | 人工维护的接口源（权威数据） |
| [`dist/`](./dist/) | 探测结果与生成的订阅文件（CI 每 6 小时更新） |
| [`scripts/probe.py`](./scripts/probe.py) | 探测脚本 |
| [`scripts/build.py`](./scripts/build.py) | 生成 list / tvbox / status |
| [`scripts/merge.py`](./scripts/merge.py) | 跨线路拼 sites → official.json |

## 本地运行

```bash
python3 scripts/probe.py
python3 scripts/build.py
python3 scripts/merge.py
```

## 说明与免责

- 本仓库**只汇总第三方公开接口 URL**，并做连通性/格式探测，**不托管、不分发**具体影视或直播内容。
- 接口由第三方维护，可用性会变化；探测结果仅供参考。
- 请遵守当地法律法规与平台条款，合理使用。

## 贡献

见 [CONTRIBUTING.md](./CONTRIBUTING.md)：编辑 `sources.yaml` 后提交 PR，或用 Issue 模板报告失效/建议新增。

## License

代码与文档以 [MIT](./LICENSE) 发布；第三方接口版权归原作者所有。
