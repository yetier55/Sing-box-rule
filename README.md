# Sing-box-rule

sing-box 可直接使用的规则集（rule-set）：AI 服务、中国大陆域名与 IP、私有网络、FakeIP 过滤、广告拦截（Adblockfilters 与秋风规则），Google / Gemini 相关域名与 IP，以及 WebRTC 相关域名。另收录 appshubcc/bett-rules 的 4 个全量地理数据库（sing-box `geoip.db` / `geosite.db`、`country.mmdb`、`GeoLite2-ASN.mmdb`）。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| [`ai.json`](ai.json) | AI 服务域名，共 247 条（45 个 `domain` + 202 个 `domain_suffix`） |
| [`ai.srs`](ai.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`cn.json`](cn.json) | 中国大陆域名，共 108479 条（402 个 `domain` + 108077 个 `domain_suffix`） |
| [`cn.srs`](cn.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`cnip.json`](cnip.json) | 中国大陆 IP 段，共 9553 条 `ip_cidr` |
| [`cnip.srs`](cnip.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`fakeip-filter.json`](fakeip-filter.json) | FakeIP 过滤域名，共 554 条（466 个 `domain` + 88 个 `domain_suffix`） |
| [`fakeip-filter.srs`](fakeip-filter.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`private.json`](private.json) | 私有 / 本地域名，共 140 条（14 个 `domain` + 126 个 `domain_suffix`） |
| [`private.srs`](private.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`privateip.json`](privateip.json) | 私有 / 保留 IP 段，共 28 条 `ip_cidr` |
| [`privateip.srs`](privateip.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`gemini.json`](gemini.json) | Gemini / Google AI 相关域名，共 64 条（32 个 `domain` + 32 个 `domain_suffix`） |
| [`gemini.srs`](gemini.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`ads.json`](ads.json) | 广告拦截域名，共 241657 条（241657 个 `domain_suffix`） |
| [`ads.srs`](ads.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`awavenue-ads.json`](awavenue-ads.json) | 秋风广告域名，共 1042 条（1011 个 `domain` + 4 个 `domain_keyword` + 14 个 `domain_suffix` + 13 个 `ip_cidr` + 0 个 `domain_regex`） |
| [`awavenue-ads.srs`](awavenue-ads.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`google.json`](google.json) | Google 域名，共 988 条（125 个 `domain` + 861 个 `domain_suffix` + 2 个 `domain_regex`） |
| [`google.srs`](google.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`googleip.json`](googleip.json) | Google IP 段，共 6733 条 `ip_cidr` |
| [`googleip.srs`](googleip.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`fcm.json`](fcm.json) | Google FCM 推送域名，共 12 条（12 个 `domain`） |
| [`fcm.srs`](fcm.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`webrtc.json`](webrtc.json) | WebRTC 相关域名，共 216 条 `domain_suffix` |
| [`webrtc.srs`](webrtc.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`geoip.db`](geoip.db) | sing-box 全量 GeoIP 数据库（含各国/地区代码及 `geoip:private`），来自 appshubcc/bett-rules |
| [`geosite.db`](geosite.db) | sing-box 全量 GeoSite 数据库，来自 appshubcc/bett-rules |
| [`country.mmdb`](country.mmdb) | MaxMind 全量国家/地区 IP 数据库（MMDB），来自 appshubcc/bett-rules |
| [`GeoLite2-ASN.mmdb`](GeoLite2-ASN.mmdb) | 全量 ASN 数据库（全球自治系统号及组织名称，MMDB），来自 appshubcc/bett-rules |
| [`.github/workflows/build.yml`](.github/workflows/build.yml) | CI：校验 JSON，把根目录下每个 `*.json` 编译成同名 `.srs` |
| [`.github/workflows/sync-upstream-rule-sets.yml`](.github/workflows/sync-upstream-rule-sets.yml) | CI：每天检查上游，12 套规则集与 4 个 bett-rules 地理数据库有更新时自动同步（规则集同时重新编译） |

## 规则来源

### DustinWin/ruleset_geodata（直接收录，未做转换）

`ai`、`cn`、`cnip`、`fakeip-filter`、`private`、`privateip` 六套规则集来自上游 release：

```text
https://github.com/DustinWin/ruleset_geodata/releases/tag/sing-box-ruleset
https://github.com/DustinWin/ruleset_geodata/releases/download/sing-box-ruleset/<name>.json
```

上游发布的就是 sing-box [rule-set 源格式](https://sing-box.sagernet.org/configuration/rule-set/source-format/)（`version: 5`），本仓库原样收录，未改写字段、未合并规则。

### 217heidai/adblockfilters（直接收录，未做转换）

`ads` 来自上游已编译好的 sing-box 源格式规则集（`version: 3`）：

```text
https://raw.githubusercontent.com/217heidai/adblockfilters/main/rules/adblocksingbox.json
```

### TG-Twilight/AWAvenue-Ads-Rule（直接收录，未做转换）

`awavenue-ads`（[秋风广告规则](https://github.com/TG-Twilight/AWAvenue-Ads-Rule)）来自上游的 sing-box 源格式规则集（`version: 3`），原样收录，未改写字段：

```text
https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/Filters/AWAvenue-Ads-Rule-Singbox.json
```

### MetaCubeX/meta-rules-dat（直接收录，未做转换）

`googleip`、`fcm`、`google`、`gemini` 来自上游 `sing` 分支的 sing-box 源格式规则集（`version: 2`），原样收录，未改写字段：

```text
https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geoip/google.json        → googleip
https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/googlefcm.json   → fcm
https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/google.json      → google
https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/google-gemini.json → gemini
```

### xiao4350/sing-box（直接收录，未做转换）

`webrtc` 来自上游的 sing-box 源格式规则集（`version: 3`），原样收录，未改写字段。本仓库仅静态收录，不纳入每日自动同步：

```text
https://raw.githubusercontent.com/xiao4350/sing-box/main/webrtc.json
```

### appshubcc/bett-rules（数据库原样收录）

`geoip.db`、`geosite.db`、`country.mmdb`、`GeoLite2-ASN.mmdb` 四个全量地理数据库直接收录自上游 `latest` release，未做转换，并附带上游 `.sha256sum` 在同步时校验完整性：

```text
https://github.com/appshubcc/bett-rules/releases/download/latest/geoip.db
https://github.com/appshubcc/bett-rules/releases/download/latest/geosite.db
https://github.com/appshubcc/bett-rules/releases/download/latest/country.mmdb
https://github.com/appshubcc/bett-rules/releases/download/latest/GeoLite2-ASN.mmdb
```

- `geoip.db` / `geosite.db`：sing-box 地理数据库格式（供使用 `.db` 地理库的旧版 sing-box 配置使用；新版 sing-box 1.8+ 推荐用上方 `.srs` 规则集）。
- `country.mmdb` / `GeoLite2-ASN.mmdb`：MaxMind MMDB 格式，供支持 MMDB 的客户端或工具加载。

## 使用方式

### 二进制规则集（推荐）

体积最小、解析最快，由本仓库 CI 自动生成并随对应 `.json` 的每次改动更新：

```json
{
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "ai",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/ai.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "cn",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/cn.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "cnip",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/cnip.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "fakeip-filter",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/fakeip-filter.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "private",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/private.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "privateip",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/privateip.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "gemini",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/gemini.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "ads",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/ads.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "awavenue-ads",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/awavenue-ads.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "google",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/google.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "googleip",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/googleip.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "fcm",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/fcm.srs",
        "update_interval": "1d"
      },
      {
        "type": "remote",
        "tag": "webrtc",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/webrtc.srs",
        "update_interval": "1d"
      }
    ],
    "rules": [
      {
        "rule_set": ["ai", "gemini", "google", "googleip", "fcm"],
        "outbound": "proxy"
      },
      {
        "rule_set": ["cn", "cnip", "private", "privateip"],
        "outbound": "direct"
      }
    ]
  }
}
```

`fakeip-filter` 通常用在 `dns.rules` 中，放在 FakeIP 规则之前，命中的域名改用真实 DNS 解析（例如 `"server": "local"`），不分配 FakeIP 地址。

`ads` 与 `awavenue-ads` 用于广告拦截，在 `rules` 最前面加 `{"rule_set": ["ads", "awavenue-ads"], "action": "reject"}` 即可（sing-box 1.11 及以上；旧版本用 `"outbound": "block"`）。`fcm` 为 Google FCM 推送域名，需要推送直连或走代理时单独引用，避免被 `ads` 误拦可按需调整顺序。

#### 简写（sing-box 1.14.0 及以上）

`tag` 支持数组，配合 `url` / `path` 中的 `{tag}` 占位符，一个块即可订阅全部 13 套规则集，与上面逐个写出的 13 个块等价：

```json
{
  "type": "remote",
  "format": "binary",
  "tag": [
    "cn", "cnip", "private", "privateip", "ai", "gemini", "fakeip-filter", "google", "googleip", "fcm", "ads", "awavenue-ads", "webrtc"
  ],
  "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/{tag}.srs",
  "path": "./rules/{tag}.srs",
  "update_interval": "1d"
}
```

按需删减 `tag` 数组里的名字即可。`path` 可省略，省略时依赖 `experimental.cache_file.enabled` 缓存；保留则会把文件保存到工作目录下的 `rules/`。

### 源格式订阅

不依赖 `.srs` 产物时可直接加载 JSON，把上面对应 `remote` 块的 `format` 改为 `source`：

```json
{
  "type": "remote",
  "tag": "cn",
  "format": "source",
  "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/cn.json",
  "update_interval": "1d"
}
```

`update_interval` 需要 `experimental.cache_file.enabled` 才会缓存远程规则集。

### 本地文件

下载后把上述 `remote` 块换成：

```json
{
  "type": "local",
  "tag": "cn",
  "format": "binary",
  "path": "/path/to/cn.srs"
}
```

本地加载 `cn.json` 时把 `format` 改为 `source`。

### 本地手动编译

```bash
sing-box rule-set compile --output cn.srs cn.json
```

### 地理数据库直链

需要 `.db` / `.mmdb` 文件时可直接引用以下地址（已纳入每日自动同步）：

```text
https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/geoip.db
https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/geosite.db
https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/country.mmdb
https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/GeoLite2-ASN.mmdb
```

## 自动构建

`.github/workflows/build.yml` 在每次推送（`**.srs` 除外）时：

1. 校验仓库内所有 `.json` 的语法；
2. 从 [SagerNet/sing-box](https://github.com/SagerNet/sing-box) 最新 release 下载 `linux-amd64` 内核（用 release 重定向解析版本号，不依赖 API 限额）；
3. 对根目录下每个 `*.json` 执行 `sing-box rule-set compile`，产出同名 `.srs`；
4. 产物有变化时由 bot 提交回 `main`。

`paths-ignore` 与 `if: github.actor != 'github-actions[bot]'` 双重保险，避免机器人提交自身触发下一轮。

### 每日同步上游

`.github/workflows/sync-upstream-rule-sets.yml` 每天 UTC 05:00（北京时间 13:00）运行，处理全部 12 套规则集：

1. 按各自上游地址下载 `.json`（DustinWin release 六套走统一 release 地址，`ads`、`awavenue-ads`、`google`、`googleip`、`fcm`、`gemini` 走 workflow 里 `EXTRA_URLS` 映射的独立地址），与仓库内文件逐字节比对；
2. 有变化的文件覆盖后先做 JSON 语法校验，再用最新 sing-box 编译成 `.srs`；
3. 把 `.json` 与 `.srs` 放在同一个提交里推送（提交信息带 `[skip ci]`，不再触发 `build.yml` 重复编译）。

下载失败、JSON 非法或编译失败都会让任务失败且不提交，仓库保持在可用状态。同步成功时，表格里的条数也会按新文件由 [`.github/scripts/update_readme.py`](.github/scripts/update_readme.py) 自动刷新。也可以在 Actions 页面手动 `Run workflow` 立即检查一次。`webrtc` 为静态收录，不在上述每日同步范围内。

同一 workflow 中的 `sync-geo-databases` job 会在规则集同步后串行运行：从 appshubcc/bett-rules 的 `latest` release 下载上述 4 个 `.db` / `.mmdb` 及对应 `.sha256sum`，先执行 `sha256sum -c` 校验完整性，再与仓库文件逐字节比对，仅在有变化时覆盖并推送（提交带 `[skip ci]`）。下载失败或校验不通过时不提交，仓库保持原状。

## 注意

- `ai`、`cn`、`cnip`、`fakeip-filter`、`private`、`privateip` 使用上游的 `version: 5`，需要 **sing-box 1.14.0 及以上**；`ads`、`awavenue-ads`、`webrtc` 为 `version: 3`，需要 **sing-box 1.11.0 及以上**；`googleip`、`fcm`、`google`、`gemini` 为 `version: 2`，需要 **sing-box 1.10.0 及以上**。
- DustinWin、217heidai、TG-Twilight 与 MetaCubeX 来源的 12 套规则集，以及 appshubcc/bett-rules 的 4 个地理数据库均由每日同步任务跟随上游，上游更新后无需手动替换；`webrtc` 仅静态收录，不参与自动同步。
- `cn.json` 约 2.5 MB、`cnip.json` 约 250 KB，源格式适合本地自行编译；日常订阅建议用体积更小的 `.srs`。
- 仓库规则集只保存 sing-box 源格式（`.json`）与 CI 产物（`.srs`），另收录 4 个地理数据库（`.db` / `.mmdb`）；Clash 原文一律不上传，来源写在 README 中。

## 许可

规则内容版权归各上游所有：[DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata)、[217heidai/adblockfilters](https://github.com/217heidai/adblockfilters)、[TG-Twilight/AWAvenue-Ads-Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule)、[MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)、[xiao4350/sing-box](https://github.com/xiao4350/sing-box)、[appshubcc/bett-rules](https://github.com/appshubcc/bett-rules)。本仓库仅做格式收录，供个人配置使用。