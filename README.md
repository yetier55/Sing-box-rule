# Sing-box-rule

sing-box 可直接使用的规则集（rule-set），收录 Gemini / Google AI 相关域名。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| [`gemini.json`](gemini.json) | sing-box rule-set 源格式（`version: 1`），Gemini 相关域名，共 20 条 |
| [`gemini.list`](gemini.list) | 上游 Clash 格式原文，仅作对照，sing-box 不能直接加载 |

## 规则来源

上游为 [cjsl99/ACL4SSR](https://github.com/cjsl99/ACL4SSR) 的 `Clash/gemini.list`：

```text
https://raw.githubusercontent.com/cjsl99/ACL4SSR/refs/heads/main/Clash/gemini.list
```

原始为 Clash 规则列表，本仓库将其转换为 sing-box 的 [rule-set 源格式](https://sing-box.sagernet.org/configuration/rule-set/source-format/)。
转换映射关系：

| Clash | sing-box |
| --- | --- |
| `DOMAIN-SUFFIX,x` | `domain_suffix: ["x"]` |
| `DOMAIN,x` | `domain: ["x"]` |
| `DOMAIN-KEYWORD,x` | `domain_keyword: ["x"]` |

Clash 列表语义是「任一规则命中即匹配」，sing-box 单条规则内 `domain || domain_suffix || domain_keyword` 同样是「或」关系，因此 20 条按类型归并为 3 条 rule 对象后语义不变。

## 使用方式

### 远程订阅（推荐）

sing-box 可直接读取源格式 JSON，无需预编译：

```json
{
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "gemini",
        "format": "source",
        "url": "https://raw.githubusercontent.com/yetier55/Sing-box-rule/main/gemini.json",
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

`update_interval` 需要 `experimental.cache_file.enabled` 才会缓存远程规则集。

### 本地文件

把 `gemini.json` 下载到本地，改成：

```json
{
  "type": "local",
  "tag": "gemini",
  "format": "source",
  "path": "/path/to/gemini.json"
}
```

### 编译为二进制规则集

规则集较大时可以预编译，加载更快、体积更小：

```bash
sing-box rule-set compile gemini.json   # 生成 gemini.srs
```

然后把 rule-set 的 `format` 改为 `binary`，`path` 指向 `.srs` 文件。

## 注意

- 本规则集只含域名规则，不含 IP 段；如遇裸 IP 或 DNS over IP 场景，需自行补充 `ip_cidr`。
- `version: 1` 兼容 sing-box 1.8 及以上所有版本。规则仅使用 domain 类字段，无需更高版本号（2 起为 `domain_suffix` 的二进制内存优化，4/5 对应 1.13/1.14 新增字段）。
- 上游列表更新后需手动同步本仓库，本仓库不自动跟随。

## 许可

规则内容版权归上游 [cjsl99/ACL4SSR](https://github.com/cjsl99/ACL4SSR) 所有，本仓库仅做格式转换，供个人配置使用。
