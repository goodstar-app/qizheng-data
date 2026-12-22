# Transformed luminaries (huayao) 化曜

`data/huayao.json` · `schema/huayao.schema.json`

## File 文件

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `$schema` | string | ✓ | Relative path of the JSON Schema of this file<br>本文件的 JSON Schema 的相对路径 |
| `id` | "huayao" | ✓ | File identifier<br>文件代号 |
| `title` | string | ✓ | Chinese title<br>中文名 |
| `titleEn` | string | ✓ | English title<br>英文名 |
| `version` | string | ✓ | Version of the data package<br>数据包版本号 |
| `generated` | string | ✓ | Date the data was last changed<br>数据最后一次修改的日期 |
| `license` | string | ✓ | Licence<br>许可 |
| `attribution` | string | ✓ | Attribution line<br>署名写法 |
| `rows` | object[] | ✓ | Transformations by year stem<br>十干化曜与十神化曜，按年干 |
| `tables` | object[] | ✓ | Other transformations taken from tables<br>其余按表取的化曜 |
| `xiong` | object[] | ✓ | The four inauspicious ones among the year-stem transformations<br>十干化曜里为凶的四种 |
| `rules` | object[] | ✓ | Items computed by rule<br>按起法算的几项 |

## rows

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `name` | string | ✓ | Standard Chinese name<br>中文标准名 |
| `index` | "yearStem" / "yearBranch" / "monthBranch" / "lifeBranch" / "sixtyCycle" / "yearStemLifeBranch" / "monthBranchHourBranch" | ✓ | What values is indexed by: yearStem, 10 entries from 甲 to 癸; yearBranch, monthBranch (solar-term month) and lifeBranch (branch of the life palace), 12 entries from 子 to 亥; sixtyCycle (year pillar), 60 entries from 甲子 to 癸亥; yearStemLifeBranch = stem index × 12 + life-palace branch index, 120 entries; monthBranchHourBranch = month branch index × 12 + hour branch index, 144 entries. Indices start at 0, branches at 子.<br>values 按什么取：yearStem 年干，甲至癸 10 项；yearBranch 年支、monthBranch 节气月的月支、lifeBranch 命宫地支，都是子至亥 12 项；sixtyCycle 年柱，甲子至癸亥 60 项；yearStemLifeBranch 年干序号 × 12 + 命宫地支序号，120 项；monthBranchHourBranch 月支序号 × 12 + 时支序号，144 项。序号从 0 起，地支从子起。 |
| `values` | string[] | ✓ | Star names<br>星名 |
| `sources` | source[] | ✓ | Citations, at least one<br>出处，至少一条 |
| `otherReadings` | source[] |  | Differing statements in the books, not the ones adopted here<br>书里的另一说，不是 values 或 method 采用的说法 |

## tables

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `id` | string | ✓ | Stable identifier<br>英文代号，分配后不改 |
| `name` | string | ✓ | Standard Chinese name<br>中文标准名 |
| `index` | "yearStem" / "yearBranch" / "monthBranch" / "lifeBranch" / "sixtyCycle" / "yearStemLifeBranch" / "monthBranchHourBranch" | ✓ | What values is indexed by: yearStem, 10 entries from 甲 to 癸; yearBranch, monthBranch (solar-term month) and lifeBranch (branch of the life palace), 12 entries from 子 to 亥; sixtyCycle (year pillar), 60 entries from 甲子 to 癸亥; yearStemLifeBranch = stem index × 12 + life-palace branch index, 120 entries; monthBranchHourBranch = month branch index × 12 + hour branch index, 144 entries. Indices start at 0, branches at 子.<br>values 按什么取：yearStem 年干，甲至癸 10 项；yearBranch 年支、monthBranch 节气月的月支、lifeBranch 命宫地支，都是子至亥 12 项；sixtyCycle 年柱，甲子至癸亥 60 项；yearStemLifeBranch 年干序号 × 12 + 命宫地支序号，120 项；monthBranchHourBranch 月支序号 × 12 + 时支序号，144 项。序号从 0 起，地支从子起。 |
| `values` | string[] | ✓ | Star names<br>星名 |
| `sources` | source[] | ✓ | Citations, at least one<br>出处，至少一条 |
| `otherReadings` | source[] |  | Differing statements in the books, not the ones adopted here<br>书里的另一说，不是 values 或 method 采用的说法 |

## xiong

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `id` | string | ✓ | Stable identifier<br>英文代号，分配后不改 |
| `name` | string | ✓ | Standard Chinese name<br>中文标准名 |
| `values` | string[] | ✓ | Names of transformations<br>化曜名 |
| `sources` | source[] | ✓ | Citations, at least one<br>出处，至少一条 |

## rules

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `id` | string | ✓ | Stable identifier<br>英文代号，分配后不改 |
| `name` | string | ✓ | Standard Chinese name<br>中文标准名 |
| `values` | 见说明 |  | Values; the shape differs by file<br>取值，各份文件写明形状 |
| `method` | string | ✓ | How the item is computed or used<br>起法或用法 |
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
