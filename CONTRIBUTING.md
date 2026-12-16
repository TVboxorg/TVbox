# 贡献指南 / Contributing

官网：https://www.tvbox.org/ · 社区：https://www.tvbox.org/forum.php

## 这个仓库做什么

收集、整理 TVBox 公开接口 URL，并每 6 小时用 GitHub Actions 自动探测可用性，生成 `dist/` 下的订阅文件（`official.json` / `tvbox.json` / `list.json` / `status.md`）。本仓库不托管、不分发任何影视或直播内容。

## 新增 / 修改接口源

编辑 [`sources.yaml`](./sources.yaml)，每条源的字段：

```yaml
  - id: back-039          # 唯一 id，pref-* = 优选，back-* = 备用，编号递增不要复用
    name: 示例线路          # 显示名称
    group: back           # pref 或 back
    url: "https://example.com/config.json"
    desc: 一句话说明线路特点
    enabled: true         # false = 停用，不参与探测与订阅
```

提交规范：

1. 一次 PR 只做一类改动（新增、停用、修正地址分开提），标题写清源名与动作。
2. 新增源请先自己验证 URL 能返回 TVBox 配置格式（JSON，含 `sites` / `lives` / `spider` 等字段）。
3. 不要手动改 `dist/`，它由 CI 生成；合并后 Actions 会自动探测并刷新。
4. 长期失效的源请设 `enabled: false` 并在该行上方注释原因与日期，不要直接删行，方便日后恢复。

## 探测机制

- `.github/workflows/probe.yml` 每 6 小时运行（也可手动触发），依次执行 `scripts/probe.py` → `scripts/build.py` → `scripts/merge.py`。
- 探测判定：HTTP 2xx/3xx 且响应体像 TVBox 配置（JSON 含 sites/lives/spider/parses/wallpaper，或文本含接口地址）才算 UP。
- 本地复现：`python3 scripts/probe.py && python3 scripts/build.py && python3 scripts/merge.py`（纯标准库，无需装依赖）。

## 合规要求

- 只收**公开**接口 URL；不收破解版、解锁版、付费账号共享、需要登录凭证才能用的源。
- 不提交任何影视/直播内容本身，不提交盗版资源站的直链文件。
- 接口版权归原作者；如原作者要求下架，提 Issue 说明，我们会停用对应条目。
- 请遵守当地法律法规与平台条款。

## 报告问题

- 接口失效：用「接口失效报告」Issue 模板，写清源名与现象。
- 建议新增：用「新增接口建议」模板，并勾选合规确认。
- 官网/应用/直播源的问题请去对应仓库或社区：[tvbox-apps](https://github.com/TVboxorg/tvbox-apps)、[tvbox-yuan](https://github.com/TVboxorg/tvbox-yuan)、[tvbox.org 社区](https://www.tvbox.org/forum.php)。
