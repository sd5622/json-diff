# json-diff

**两个 JSON 深比较，逐字段报差异。零依赖。**

对比配置文件的两个版本、API 响应的前后快照，输出 `$.server.port: 8080 -> 8081` 风格的路径级差异。

## 用法

```bash
python3 json_diff.py old.json new.json
```

## License

MIT
