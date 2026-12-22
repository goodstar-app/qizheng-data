# Delta T by year ΔT 逐年表

`data/delta-t.json` · `schema/delta-t.schema.json`

## File 文件

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `$schema` | string | ✓ | Relative path of the JSON Schema of this file<br>本文件的 JSON Schema 的相对路径 |
| `id` | "delta-t" | ✓ | File identifier<br>文件代号 |
| `title` | string | ✓ | Chinese title<br>中文名 |
| `titleEn` | string | ✓ | English title<br>英文名 |
| `version` | string | ✓ | Version of the data package<br>数据包版本号 |
| `generated` | string | ✓ | Date the data was last changed<br>数据最后一次修改的日期 |
| `license` | string | ✓ | Licence<br>许可 |
| `attribution` | string | ✓ | Attribution line<br>署名写法 |
| `firstYear` | integer | ✓ | Year of the first entry in values<br>values 第一项的年份 |
| `lastYear` | integer | ✓ | Year of the last entry in values<br>values 最后一项的年份 |
| `method` | string | ✓ | Conventions and how to use the numbers<br>用法与口径 |
| `methodEn` | string | ✓ | English version of method<br>method 的英文 |
| `sources` | object[] | ✓ | Sources by range of years<br>各段年份的来源 |
| `values` | number[] | ✓ | One entry per year from firstYear, in seconds<br>firstYear 起每年一项，单位秒 |

## sources

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `from` | integer | ✓ | First year<br>起年 |
| `to` | integer | ✓ | Last year, inclusive<br>止年，含 |
| `name` | string | ✓ | Source<br>来源 |
| `url` | string | ✓ | URL of the original file<br>原始文件网址 |
| `fetched` | string | ✓ | Date downloaded<br>下载日期 |
