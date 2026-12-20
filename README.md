# TVbox — TVBox Interface Index

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** [简体中文](README.zh-CN.md) | **English** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md)

> Website: **[tvbox.org](https://www.tvbox.org/)**  
> Maintained by [TVboxorg](https://github.com/TVboxorg). This repository collects TVBox interface URLs and probes their availability every 6 hours.

## Three open-source projects

| Project | What it is | Link |
| --- | --- | --- |
| **TVbox** (this repo) | Interface index with availability probing | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | Directory of 198 open-source TV apps with official and mirror downloads | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | Compliant free live-TV source directory with daily health checks | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

[tvbox.org](https://www.tvbox.org/) ties the three together; for setup help and tutorials visit the [community](https://www.tvbox.org/forum.php), and for app downloads the [app directory](https://app.tvbox.org/).

## Subscribe URLs (paste into TVBox)

| Purpose | URL | Where to paste |
| --- | --- | --- |
| **Merged single config (recommended)** | `https://www.tvbox.org/cfg/official.json` | Config / Interface |
| Multi-repo list | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/tvbox.json` | Multi-repo / Store |
| Full list + status | `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/list.json` | View only |
| Status table | [`dist/status.md`](./dist/status.md) | View only |

`official.json` fetches working public sources and merges their `sites` (CMS sources merge directly; CSP sources keep their original `jar` when possible) into one pasteable TVBox config. Mirrors: GitHub raw `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json` and jsDelivr `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json`.

## Repository layout

| Path | Description |
| --- | --- |
| [`sources.yaml`](./sources.yaml) | Manually maintained source list (source of truth) |
| [`dist/`](./dist/) | Probe results and generated subscribe files (CI, every 6 hours) |
| [`scripts/probe.py`](./scripts/probe.py) | Probe script |
| [`scripts/build.py`](./scripts/build.py) | Builds list / tvbox / status |
| [`scripts/merge.py`](./scripts/merge.py) | Merges sites into official.json |

## Run locally

```bash
python3 scripts/probe.py
python3 scripts/build.py
python3 scripts/merge.py
```

## Disclaimer

- This repository **only aggregates third-party public interface URLs** and probes connectivity/format. It does **not** host or distribute media content.
- Sources are maintained by third parties and availability changes; probe results are for reference only. Long-dead sources are disabled (`enabled: false`), not deleted.
- Please follow local laws and platform terms.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md): edit `sources.yaml` and open a PR, or use the issue templates to report a dead source or suggest a new one. Public interfaces only — no cracks or shared paid accounts.

## License

Code and docs are released under the [MIT License](./LICENSE); third-party interfaces remain copyrighted by their authors.
