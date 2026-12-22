# Helping and harming stars (yong, en, chou, nan) 用恩仇难

`data/life-helpers.json` · `schema/life-helpers.schema.json`

## File 文件

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `$schema` | string | ✓ | Relative path of the JSON Schema of this file<br>本文件的 JSON Schema 的相对路径 |
| `id` | "life-helpers" | ✓ | File identifier<br>文件代号 |
| `title` | string | ✓ | Chinese title<br>中文名 |
| `titleEn` | string | ✓ | English title<br>英文名 |
| `version` | string | ✓ | Version of the data package<br>数据包版本号 |
| `generated` | string | ✓ | Date the data was last changed<br>数据最后一次修改的日期 |
| `license` | string | ✓ | Licence<br>许可 |
| `attribution` | string | ✓ | Attribution line<br>署名写法 |
| `relations` | object[] | ✓ | Definitions of the relations<br>关系的定义 |
| `rows` | object[] | ✓ | Relations of each star, one entry per star and relation<br>本星的恩、难等，一星一关系一项 |

## relations

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `id` | string |  | Stable identifier<br>英文代号，分配后不改 |
| `name` | string | ✓ | Standard Chinese name<br>中文标准名 |
| `sources` | source[] | ✓ | Citations, at least one<br>出处，至少一条 |
| `otherReadings` | source[] |  | Differing statements in the books, not the ones adopted here<br>书里的另一说，不是 values 或 method 采用的说法 |

## rows

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `name` | string | ✓ | Standard Chinese name<br>中文标准名 |
| `star` | string | ✓ | The star the relation is counted from: 日 Sun, 月 Moon, 木 Jupiter, 火 Mars, 土 Saturn, 金 Venus, 水 Mercury<br>本星：日、月、木、火、土、金、水 |
| `values` | string[] | ✓ | Star names<br>星名 |
| `sources` | source[] | ✓ | Citations, at least one<br>出处，至少一条 |
| `otherReadings` | source[] |  | Differing statements in the books, not the ones adopted here<br>书里的另一说，不是 values 或 method 采用的说法 |

## source

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `book` | "张果星宗" / "星学大成" / "元史" / "明史" | ✓ | Book<br>书名 |
| `edition` | "四库全书" / "古今图书集成" / "百衲本" | ✓ | Edition followed: the Wenyuange Siku Quanshu copy for Xingxue Dacheng and Ming Shi, the Gujin Tushu Jicheng copy for Zhang Guo Xingzong, the Baina facsimile of the Hongwu printing for Yuan Shi<br>所据本子：星学大成、明史用文渊阁四库全书本，张果星宗用古今图书集成·博物汇编·艺术典·星命部所收本，元史用百衲本（影印明洪武刊本） |
| `juan` | string | ✓ | Juan (volume) number in that edition<br>所据本子的卷，四库全书本如「卷一」，古今图书集成本如「第五百六十八卷」 |
| `title` | string | ✓ | Title of the section or figure in that edition<br>所据本子的篇名或图名 |
| `kind` | "text" / "figure" | ✓ | text: a passage quoted from the book; figure: a table or diagram whose cells are written out in text<br>text：原文摘句；figure：书中图表，text 是把图表的内容逐格写成的文字 |
| `url` | string | ✓ | Page of that edition on Chinese Wikisource, or the scan on Wikimedia Commons for figures and for Yuan Shi<br>所据本子在维基文库的网页；图表不在网页上的与元史，给 Wikimedia Commons 的扫描页 |
| `text` | string | ✓ | Original text as printed in that edition, without punctuation; 〈〉 marks small-character notes<br>原文，照所据本子的字，不加标点；〈〉里是双行小字 |
| `note` | string |  | Textual variants and remarks<br>异文与说明 |
