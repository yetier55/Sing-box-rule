#!/usr/bin/env python3
"""按仓库内规则集文件刷新 README 表格中的条数说明。"""

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
NAMES = ["ai", "cn", "cnip", "fakeip-filter", "private", "privateip", "ads", "awavenue-ads", "google", "googleip", "fcm", "gemini"]
LABELS = {
    "ai": "AI 服务域名",
    "cn": "中国大陆域名",
    "cnip": "中国大陆 IP 段",
    "fakeip-filter": "FakeIP 过滤域名",
    "private": "私有 / 本地域名",
    "privateip": "私有 / 保留 IP 段",
    "ads": "广告拦截域名",
    "awavenue-ads": "秋风广告域名",
    "google": "Google 域名",
    "googleip": "Google IP 段",
    "fcm": "Google FCM 推送域名",
    "gemini": "Gemini / Google AI 相关域名",
}
ORDER = ["domain", "domain_keyword", "domain_suffix", "ip_cidr"]


def describe(name: str) -> str:
    data = json.loads((ROOT / f"{name}.json").read_text(encoding="utf-8"))
    counts: dict[str, int] = {}
    for rule in data["rules"]:
        for key, value in rule.items():
            counts[key] = counts.get(key, 0) + (len(value) if isinstance(value, list) else 1)

    keys = [k for k in ORDER if k in counts] + sorted(k for k in counts if k not in ORDER)
    total = sum(counts[k] for k in keys)
    if keys == ["ip_cidr"]:
        detail = f"共 {total} 条 `ip_cidr`"
    else:
        parts = [f"{counts[k]} 个 `{k}`" for k in keys]
        detail = f"共 {total} 条（{' + '.join(parts)}）"
    return f"{LABELS[name]}，{detail}"


def main() -> None:
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    for name in NAMES:
        desc = describe(name)
        pattern = re.compile(
            rf"^(\| \[`{re.escape(name)}\.json`\]\([^)]*\) \| ).*?( \|)$",
            re.MULTILINE,
        )
        text, replaced = pattern.subn(lambda m: m.group(1) + desc + m.group(2), text)
        if replaced != 1:
            sys.exit(f"README 中 {name}.json 行匹配到 {replaced} 处，请检查表格格式")
    readme.write_text(text, encoding="utf-8", newline="\n")
    print("README 条数已更新")


if __name__ == "__main__":
    main()