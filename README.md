# Sing-box-rule

sing-box 可直接使用的规则集（rule-set）：AI 服务、中国大陆域名与 IP、私有网络、FakeIP 过滤，以及 Gemini / Google AI 相关域名。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| [`ai.json`](ai.json) | AI 服务域名，共 229 条（34 个 `domain` + 4 个 `domain_keyword` + 191 个 `domain_suffix`） |
| [`ai.srs`](ai.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`cn.json`](cn.json) | 中国大陆域名，共 109682 条（6 个 `domain` + 109676 个 `domain_suffix`） |
| [`cn.srs`](cn.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`cnip.json`](cnip.json) | 中国大陆 IP 段，共 9534 条 `ip_cidr` |
| [`cnip.srs`](cnip.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`fakeip-filter.json`](fakeip-filter.json) | FakeIP 过滤域名，共 557 条（467 个 `domain` + 90 个 `domain_suffix`） |
| [`fakeip-filter.srs`](fakeip-filter.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`private.json`](private.json) | 私有 / 本地域名，共 141 条（18 个 `domain` + 123 个 `domain_suffix`） |
| [`private.srs`](private.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`privateip.json`](privateip.json) | 私有 / 保留 IP 段，共 28 条 `ip_cidr` |
| [`privateip.srs`](privateip.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`gemini.json`](gemini.json) | Gemini / Google AI 相关域名，共 20 条 |
| [`gemini.srs`](gemini.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`.github/workflows/build.yml`](.github/workflows/build.yml) | CI：校验 JSON，把根目录下每个 `*.json` 编译成同名 `.srs` |
| [`.github/workflows/sync-upstream-rule-sets.yml`](.github/workflows/sync-upstream-rule-sets.yml) | CI：每天检查上游，六个规则集有更新时自动同步并重新编译 |

## 规则来源

### DustinWin/ruleset_geodata（直接收录，未做转换）

`ai`、`cn`、`cnip`、`fakeip-filter`、`private`、`privateip` 六套规则集来自上游 release：

```text
https://github.com/DustinWin/ruleset_geodata/releases/tag/sing-box-ruleset
https://github.com/DustinWin/ruleset_geodata/releases/download/sing-box-ruleset/<name>.json
```

上游发布的就是 sing-box [rule-set 源格式](https://sing-box.sagernet.org/configuration/rule-set/source-format/)（`version: 5`），本仓库原样收录，未改写字段、未合并规则。

### cjsl99/ACL4SSR（Clash 转换）

`gemini` 的上游是 Clash 规则列表：

```text
https://raw.githubusercontent.com/cjsl99/ACL4SSR/refs/heads/main/Clash/gemini.list
```

仓库只收录转换后的 sing-box 源格式，Clash 原文不入库，来源以本节链接为准。

Clash → sing-box 的转换映射关系：

| Clash | sing-box |
| --- | --- |
| `DOMAIN-SUFFIX,x` | `domain_suffix: ["x"]` |
| `DOMAIN,x` | `domain: ["x"]` |
| `DOMAIN-KEYWORD,x` | `domain_keyword: ["x"]` |

Clash 列表语义是「任一规则命中即匹配」，sing-box 单条规则内 `domain || domain_suffix || domain_keyword` 同样是「或」关系，因此 20 条按类型归并为 3 条 rule 对象后语义不变。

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
      }
    ],
    "rules": [
      {
        "rule_set": ["ai", "gemini"],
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

## 自动构建

`.github/workflows/build.yml` 在每次推送（`**.srs` 除外）时：

1. 校验仓库内所有 `.json` 的语法；
2. 从 [SagerNet/sing-box](https://github.com/SagerNet/sing-box) 最新 release 下载 `linux-amd64` 内核（用 release 重定向解析版本号，不依赖 API 限额）；
3. 对根目录下每个 `*.json` 执行 `sing-box rule-set compile`，产出同名 `.srs`；
4. 产物有变化时由 bot 提交回 `main`。

`paths-ignore` 与 `if: github.actor != 'github-actions[bot]'` 双重保险，避免机器人提交自身触发下一轮。

### 每日同步上游

`.github/workflows/sync-upstream-rule-sets.yml` 每天 UTC 20:00（北京时间 04:00）运行，只处理 `ai`、`cn`、`cnip`、`fakeip-filter`、`private`、`privateip` 六套：

1. 从上游 release 下载六个 `.json`，与仓库内文件逐字节比对；
2. 有变化的文件覆盖后先做 JSON 语法校验，再用最新 sing-box 编译成 `.srs`；
3. 把 `.json` 与 `.srs` 放在同一个提交里推送（提交信息带 `[skip ci]`，不再触发 `build.yml` 重复编译）。

下载失败、JSON 非法或编译失败都会让任务失败且不提交，仓库保持在可用状态。同步成功时，表格里的条数也会按新文件由 [`.github/scripts/update_readme.py`](.github/scripts/update_readme.py) 自动刷新。也可以在 Actions 页面手动 `Run workflow` 立即检查一次。

## 注意

- `ai`、`cn`、`cnip`、`fakeip-filter`、`private`、`privateip` 使用上游的 `version: 5`，需要 **sing-box 1.14.0 及以上**；`gemini.json` 为 `version: 1`，兼容 sing-box 1.8 及以上。
- `ai`、`cn`、`cnip`、`fakeip-filter`、`private`、`privateip` 六套由每日同步任务跟随上游；`gemini` 不在同步范围，上游更新后仍需手动替换。
- `cn.json` 约 2.5 MB、`cnip.json` 约 250 KB，源格式适合本地自行编译；日常订阅建议用体积更小的 `.srs`。
- 仓库只保存 sing-box 源格式（`.json`）与 CI 产物（`.srs`）；Clash 原文一律不上传，来源写在 README 中。

## 许可

`gemini` 规则内容版权归上游 [cjsl99/ACL4SSR](https://github.com/cjsl99/ACL4SSR) 所有；其余规则内容版权归上游 [DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata) 所有。本仓库仅做格式收录与转换，供个人配置使用。