# TVbox — TVBox 接口汇总

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** **简体中文** | [English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md)

> 官网：**[tvbox.org](https://www.tvbox.org/)**  
> 本仓库由 [TVboxorg](https://github.com/TVboxorg) 维护，收集、整理并每 6 小时探测 TVBox 接口地址的可用性。

## 三个开源项目

| 项目 | 是什么 | 入口 |
| --- | --- | --- |
| **TVbox**（本仓库） | 接口汇总与可用性探测 | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | 198 款开源电视应用目录，官方+百度/夸克双网盘下载 | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | 合规免费直播源目录，每日健康监测 | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

官网 [tvbox.org](https://www.tvbox.org/) 是三者的入口；安装排错、教程与交流去[社区](https://www.tvbox.org/forum.php)，软件下载去[应用目录](https://app.tvbox.org/)。

## 订阅地址（可直接填入 TVBox）

| 用途 | 地址 | 填哪里 |
| --- | --- | --- |
| **单仓聚合（推荐直用）** | `https://www.tvbox.org/cfg/official.json` | 「配置地址 / 接口」 |
| 多仓列表 | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/tvbox.json` | 「多仓 / 仓库」 |
| 完整列表（含状态） | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/list.json` | 仅查看 |
| 可读状态表 | [`dist/status.md`](./dist/status.md) | 仅查看 |

`official.json` 会拉取探测可用的公开线路，跨源拼合 `sites`（标准 CMS 源直接合并；CSP 源尽量带上原线路 `jar`），生成一份可粘贴进 TVBox 的配置。镜像：GitHub raw `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json`、jsDelivr `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json`。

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
- 接口由第三方维护，可用性会变化；探测结果仅供参考。长期失效的源会被停用（`enabled: false`），不直接删除。
- 请遵守当地法律法规与平台条款，合理使用。

## 贡献

见 [CONTRIBUTING.md](./CONTRIBUTING.md)：编辑 `sources.yaml` 后提交 PR，或用 Issue 模板报告失效/建议新增。只收公开接口，不收破解与付费共享账号类。

## License

代码与文档以 [MIT](./LICENSE) 发布；第三方接口版权归原作者所有。
