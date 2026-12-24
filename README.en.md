# TVbox — TVBox Interface Index

[![Stars](https://img.shields.io/github/stars/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/stargazers)
[![Forks](https://img.shields.io/github/forks/TVboxorg/TVbox?style=flat)](https://github.com/TVboxorg/TVbox/network/members)
[![License: MIT](https://img.shields.io/github/license/TVboxorg/TVbox)](./LICENSE)
[![Probe](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml/badge.svg)](https://github.com/TVboxorg/TVbox/actions/workflows/probe.yml)

**Languages:** [简体中文](README.zh-CN.md) | **English** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md)

> Website: **[tvbox.org](https://www.tvbox.org/)**
> Maintained by [TVboxorg](https://github.com/TVboxorg). This repository collects TVBox interface URLs and probes their availability every 6 hours, so the config you paste in is built from sources that were alive at the last probe.

## Quick start (on your TV, about a minute)

Typing a long URL with a TV remote is painful, so every config also has a short address:

1. Open your TVBox app, go to **Settings → Config / Interface address**.
2. Type the short address **`tvbox.org/go/1001`** and confirm. It redirects to the merged config below.
3. Wait for the sites list to load, then pick a site and play.

No TVBox app yet? Get one from the [app directory](https://app.tvbox.org/) (200 open-source TV apps, each with its own short address and QR code for the TV). To sideload an APK with the Downloader app, type the app's short address (shown on its detail page) into Downloader's URL box instead of the full download link.

## Subscribe URLs (paste into TVBox)

| Purpose | URL | Short address | Where to paste |
| --- | --- | --- | --- |
| **Merged single config (recommended)** | `https://www.tvbox.org/cfg/official.json` | `tvbox.org/go/1001` | Config / Interface |
| jsDelivr mirror of the above | `https://cdn.jsdelivr.net/gh/TVboxorg/TVbox@main/dist/official.json` | `tvbox.org/go/1002` | Config / Interface |
| Multi-repo list | `https://www.tvbox.org/cfg/tvbox.json` | `tvbox.org/go/1003` | Multi-repo / Store |
| Full list + status | `https://www.tvbox.org/cfg/list.json` | `tvbox.org/go/1004` | View only |
| Status table | [`dist/status.md`](./dist/status.md) | — | View only |

`official.json` fetches working public sources and merges their `sites` (CMS sources merge directly; CSP sources keep their original `jar` when possible) into one pasteable TVBox config. The own-domain `cfg/` copies sync from this repo every 6 hours; GitHub raw `https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist/official.json` works too. More configs, with live status badges and QR codes: **[tvbox.org/portal](https://www.tvbox.org/en/portal/)**.

## Use it together with live TV, EPG and apps

VOD config is only one piece. The full setup on tvbox.org:

| Need | Where | Short address |
| --- | --- | --- |
| VOD config (this repo) | [tvbox.org/en/portal](https://www.tvbox.org/en/portal/) | `tvbox.org/go/1001` |
| Live TV sources (11 groups, health-checked daily) | [yuan.tvbox.org](https://yuan.tvbox.org/en/) | `tvbox.org/go/2001` (China) … `go/2011` |
| Programme guide (EPG, CCTV + major satellite channels) | [yuan.tvbox.org/epg.html](https://yuan.tvbox.org/en/epg.html) | `tvbox.org/go/2012` |
| TV apps (200 open-source apps) | [app.tvbox.org](https://app.tvbox.org/en/) | per-app code on each detail page |
| m3u / config toolbox (merge, dedupe, validate — runs in your browser) | [tvbox.org/toolbox](https://www.tvbox.org/toolbox/) | — |
| Tutorials and community | [tvbox.org/forum.php](https://www.tvbox.org/forum.php) | — |

Typical combo: paste `go/1001` as the VOD config, add a live source from yuan as the live subscription, and set the EPG address to `tvbox.org/go/2012` so the guide shows programme names.

## Three open-source projects

| Project | What it is | Link |
| --- | --- | --- |
| **TVbox** (this repo) | Interface index with availability probing | [GitHub](https://github.com/TVboxorg/TVbox) |
| **tvbox-apps** | Directory of 200 open-source TV apps with official and mirror downloads | [app.tvbox.org](https://app.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-apps) |
| **tvbox-yuan** | Compliant free live-TV source directory with daily health checks | [yuan.tvbox.org](https://yuan.tvbox.org/) · [GitHub](https://github.com/TVboxorg/tvbox-yuan) |

## Troubleshooting

- **Config will not load / "failed to parse"**: check the TV is online first (open any web page in the TV browser). Then retype the address — one wrong character breaks it, which is why the short address exists. Still failing? Switch to the jsDelivr mirror (`tvbox.org/go/1002`); some networks reach one host but not the other.
- **Sites load but a site shows nothing**: that source is down or slow right now. Pick another site in the list; the merged config contains many. Check [`dist/status.md`](./dist/status.md) for the latest probe.
- **Playback buffers or stalls**: try a different site or a lower quality line first, then check Wi-Fi signal / use wired Ethernet if you can. Buffering is usually the source or the network, not the config.
- **Yesterday it worked, today it doesn't**: third-party sources come and go. Re-load the config (the merged file is rebuilt every 6 hours from sources that probed alive), or switch between `go/1001` and the mirror `go/1002`.
- **Live channels have no programme names**: add the EPG address `tvbox.org/go/2012` in your player's EPG settings. Coverage is CCTV plus major satellite channels; other channels show no guide yet.
- **Want to check or clean your own m3u/config**: the [toolbox](https://www.tvbox.org/toolbox/) merges and dedupes m3u playlists and validates TVBox config JSON locally in your browser — nothing is uploaded.

## FAQ

**Is this free?** Yes. The index, probing and configs are free and open source (MIT). The interfaces themselves are third-party public URLs.

**How often is it updated?** Availability probing runs every 6 hours; `dist/` and the own-domain `cfg/` copies refresh with it. Sources that stay down are disabled (`enabled: false` in `sources.yaml`), not deleted, so history stays visible.

**Single config or multi-repo?** Start with the merged single config (`go/1001`) — one address, many sites. Use the multi-repo list (`go/1003`) only if your app supports warehouses and you want to switch whole configs.

**Does this repo host any video?** No. It only aggregates public interface URLs and probes connectivity/format. Content belongs to the third-party sources.

**A source is dead / I know a good public source.** Use the issue templates (dead-source report / new-source suggestion) or edit `sources.yaml` and open a PR. Public interfaces only — no cracks, no shared paid accounts, no pirated re-streams.

**Where do I get the TVBox app itself?** The [app directory](https://app.tvbox.org/en/) lists open-source players and TV apps with official downloads plus Baidu/Quark mirrors, each with a short address for typing on the TV.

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
- Sources are maintained by third parties and availability changes; probe results are for reference only.
- Please follow local laws and platform terms.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md): edit `sources.yaml` and open a PR, or use the issue templates to report a dead source or suggest a new one.

## License

Code and docs are released under the [MIT License](./LICENSE); third-party interfaces remain copyrighted by their authors.
