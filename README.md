# json-diff

**两个 JSON 深比较，逐字段报差异。零依赖。**

对比配置文件的两个版本、API 响应的前后快照，输出 `$.server.port: 8080 -> 8081` 风格的路径级差异。

## 用法

```bash
python3 json_diff.py old.json new.json
```

## License

MIT

## Related

Part of a zero-dependency tool family by [@sd5622](https://github.com/sd5622): [oai-probe](https://github.com/sd5622/oai-probe) · [llm-quota](https://github.com/sd5622/llm-quota) · [star-report](https://github.com/sd5622/star-report) · [key-pool](https://github.com/sd5622/key-pool) · [header-scan](https://github.com/sd5622/header-scan) · [json-diff](https://github.com/sd5622/json-diff) · [md-link-check](https://github.com/sd5622/md-link-check) · [ua-parser](https://github.com/sd5622/ua-parser) · [jwt-tool](https://github.com/sd5622/jwt-tool) · [hash-tool](https://github.com/sd5622/hash-tool)
