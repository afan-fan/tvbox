#!/usr/bin/env python3
"""只读校验三个多仓入口与本仓的站点文件。兼容原有的 --dry-run 参数。"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "https://cdn.jsdelivr.net/gh/afan-fan/tvbox@main/sites/"
STATIONS = {
    "fty.json": ("玩偶", "荐片", "热播", "剧迷", "MDrive"),
    "qist.json": ("玩偶", "荐片", "热播影视", "配置中心"),
    "feimao.json": ("荐片", "config"),
}


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8-sig"))


def check():
    for entry, count in (("tvbox.json", 3), ("tvbox-lite.json", 2), ("tvbox-mini.json", 1)):
        urls = load(entry)["urls"]
        wanted = [PREFIX + filename for filename in list(STATIONS)[:count]]
        wanted.insert(1, "https://www.xn--sss604efuw.cc/tv")
        if [item["url"] for item in urls] != wanted or not all(item["name"] for item in urls):
            raise ValueError(f"{entry} 的仓库地址或顺序不匹配")

    for filename, keys in STATIONS.items():
        config = load(Path("sites") / filename)
        if not re.fullmatch(r"https://[^\s;]+;md5;[a-fA-F0-9]{32}", config["spider"]):
            raise ValueError(f"{filename} 的插件地址或校验字段缺失")
        sites = config["sites"]
        if tuple(site["key"] for site in sites) != keys:
            raise ValueError(f"{filename} 的站点或顺序不匹配")
        for site in sites:
            if site["type"] != 3 or not site["api"].startswith("csp_") or not site["name"]:
                raise ValueError(f"{filename} 站点缺少必要字段")
        if any(site.get("searchable") != 1 for site in sites[:-1]) or sites[-1]["searchable"]:
            raise ValueError(f"{filename} 搜索范围异常")
        if filename == "fty.json":
            orange = sites[3]
            if orange["api"] != "csp_JumiTvGuard" or "橘猫" not in orange["name"] or orange["quickSearch"] != 1:
                raise ValueError("橘猫站点或快速搜索参数错误")
            drive = sites[0]["ext"]["Cloud-drive"]
            if not drive or drive != sites[-1]["ext"]["Cloud-drive"] or not sites[2]["ext"]:
                raise ValueError("玩偶、云盘或热播参数缺失")
    print("三个多仓入口和三份子仓的结构已核对。未联网，未验证播放。")


if __name__ == "__main__":
    check()
