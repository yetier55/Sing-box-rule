# Sing-box-rule

sing-box 可直接使用的规则集（rule-set），收录 Gemini / Google AI 相关域名。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| [`gemini.json`](gemini.json) | sing-box rule-set 源格式（`version: 1`），Gemini 相关域名，共 20 条 |
| [`gemini.srs`](gemini.srs) | 由 GitHub Actions 自动编译的二进制规则集，加载更快 |
| [`.github/workflows/build.yml`](.github/workflows/build.yml) | CI：校验 JSON，把根目录下每个 `*.json` 编译成同名 `.srs` |

## 规则来源

上游为 [cjsl99/ACL4SSR](https://github.com/cjsl99/ACL4SSR) 的 `Clash/gemini.list`：

```text
https://raw.githubusercontent.com/cjsl99/ACL4SSR/refs/heads/main/Clash/gemini.list
```

上游是 Clash 规则列表。仓库只收录转换后的 sing-box 源格式，Clash 原文不入库，来源以本节链接为准。
本仓库将其转换为 sing-box 的 [rule-set 源格式](https://sing-box.sagernet.org/configuration/rule-set/source-format/)。

若上游本身已是 sing-box rule-set 源格式（`{"version": ..., "rules": [...]}`），则原样收录，不做转换。

Clash → sing-box 的转换映射关系：

| Clash | sing-box |
| --- | --- |
| `DOMAIN-SUFFIX,x` | `domain_suffix: ["x"]` |
| `DOMAIN,x` | `domain: ["x"]` |
| `DOMAIN-KEYWORD,x` | `domain_keyword: ["x"]` |

Clash 列表语义是「任一规则命中即匹配」，sing-box 单条规则内 `domain || domain_suffix || domain_keyword` 同样是「或」关系，因此 20 条按类型归并为 3 条 rule 对象后语义不变。

## 使用方式

### 二进制规则集（推荐）

体积最小、解析最快，由本仓库 CI 自动生成并随 `gemini.json` 的每次改动更新：

```json
{
  "route": {
    "rule_set": [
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
        "rule_set": "gemini",
        "outbound": "proxy"
      }
    ]
  }
}
```

### 源格式订阅

不依赖 `.srs` 产物时可直接加载 JSON：

```json
{
  "type": "remote",
  "tag": "gemini",
  "format": "source",
  "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/gemini.json",
  "update_interval": "1d"
}
```

`update_interval` 需要 `experimental.cache_file.enabled` 才会缓存远程规则集。

### 本地文件

下载后把上述 `remote` 块换成：

```json
{
  "type": "local",
  "tag": "gemini",
  "format": "binary",
  "path": "/path/to/gemini.srs"
}
```

本地加载 `gemini.json` 时把 `format` 改为 `source`。

### 本地手动编译

```bash
sing-box rule-set compile --output gemini.srs gemini.json
```

## 自动构建

`.github/workflows/build.yml` 在每次推送（`**.srs` 除外）时：

1. 校验仓库内所有 `.json` 的语法；
2. 从 [SagerNet/sing-box](https://github.com/SagerNet/sing-box) 最新 release 下载 `linux-amd64` 内核（用 release 重定向解析版本号，不依赖 API 限额）；
3. 对根目录下每个 `*.json` 执行 `sing-box rule-set compile`，产出同名 `.srs`；
4. 产物有变化时由 bot 提交回 `main`。

`paths-ignore` 与 `if: github.actor != 'github-actions[bot]'` 双重保险，避免机器人提交自身触发下一轮。

## 注意

- 本规则集只含域名规则，不含 IP 段；如遇裸 IP 或 DNS over IP 场景，需自行补充 `ip_cidr`。
- `version: 1` 兼容 sing-box 1.8 及以上所有版本。规则仅使用 domain 类字段，无需更高版本号（2 起为 `domain_suffix` 的二进制内存优化，4/5 对应 1.13/1.14 新增字段）。
- 上游列表更新后需手动同步 `gemini.json`，CI 只负责编译，不负责跟随上游。
- 仓库只保存 sing-box 源格式（`.json`）与 CI 产物（`.srs`）；Clash 原文一律不上传，来源写在 README 中。

## 许可

规则内容版权归上游 [cjsl99/ACL4SSR](https://github.com/cjsl99/ACL4SSR) 所有，本仓库仅做格式转换，供个人配置使用。
