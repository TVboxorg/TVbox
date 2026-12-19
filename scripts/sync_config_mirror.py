#!/usr/bin/env python3
"""把本仓库 dist 配置同步到官网自有域名目录（tvbox.org/cfg/）。

官网点播接口页展示的复制地址是自有域名，服务器 cron 定时跑本脚本：
从 GitHub raw 拉 official/tvbox/list 三份 JSON，校验合法且规模合理后
原子替换到目标目录；任一文件校验失败保留旧版，不覆盖。
只同步配置文本，不代理任何内容流。

用法: sync_config_mirror.py <目标目录>
"""
import json
import os
import sys
import tempfile
import urllib.request

BASE = "https://raw.githubusercontent.com/TVboxorg/TVbox/main/dist"
FILES = {
    # 文件名: 最低规模校验（防上游异常时把空配置推给用户）
    "official.json": lambda d: len(d.get("sites", [])) >= 20,
    "tvbox.json": lambda d: len(d.get("urls", [])) >= 5,
    "list.json": lambda d: len(d.get("items", [])) >= 5,
}


def fetch(name):
    req = urllib.request.Request(f"{BASE}/{name}", headers={"User-Agent": "tvbox-config-sync"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    dest = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(dest, exist_ok=True)
    ok = 0
    for name, check in FILES.items():
        try:
            raw = fetch(name)
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, dict) or not check(data):
                print(f"{name}: 校验未通过，保留旧版")
                continue
            fd, tmp = tempfile.mkstemp(dir=dest, suffix=".tmp")
            with os.fdopen(fd, "wb") as f:
                f.write(raw)
            os.chmod(tmp, 0o644)
            os.replace(tmp, os.path.join(dest, name))
            print(f"{name}: 已同步 {len(raw)} bytes")
            ok += 1
        except Exception as e:  # 拉取/解析失败一律保留旧版
            print(f"{name}: 同步失败保留旧版 ({e})")
    print(f"done {ok}/{len(FILES)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
