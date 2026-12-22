# Mansion widths and palace boundaries of the Shoushi calendar (1281) 授时历二十八宿宿度与十二宫过宫度数

`data/shoushi-mansions.json` · `schema/shoushi-mansions.schema.json`

## File 文件

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `$schema` | string | ✓ | Relative path of the JSON Schema of this file<br>本文件的 JSON Schema 的相对路径 |
| `id` | "shoushi-mansions" | ✓ | File identifier<br>文件代号 |
| `title` | string | ✓ | Chinese title<br>中文名 |
| `titleEn` | string | ✓ | English title<br>英文名 |
| `version` | string | ✓ | Version of the data package<br>数据包版本号 |
| `generated` | string | ✓ | Date the data was last changed<br>数据最后一次修改的日期 |
| `license` | string | ✓ | Licence<br>许可 |
| `attribution` | string | ✓ | Attribution line<br>署名写法 |
| `method` | string | ✓ | Conventions and how to use the numbers<br>用法与口径 |
| `methodEn` | string | ✓ | English version of method<br>method 的英文 |
| `circle` | number | ✓ | Full circle in ancient degrees (du)<br>周天，古度 |
| `epochJdUt` | number | ✓ | Epoch: the winter solstice opening Zhiyuan 18 (December 1280), Julian Day in UT<br>历元，至元辛巳天正冬至加时，UT 儒略日 |
| `solsticeInJi` | number | ✓ | Position of the winter solstice at the epoch, in du past the start of 箕 on the ecliptic scale<br>历元那一刻冬至点在黄道箕宿的古度 |
| `mansions` | object[] | ✓ | The 28 mansions, starting from 角<br>二十八宿，角宿起 |
| `palaces` | object[] | ✓ | Boundaries of the twelve palaces, starting from 戌, in the direction of increasing longitude<br>十二宫过宫度数，戌宫起，照黄经增大的方向 |
| `sources` | source[] | ✓ | Citations, at least one<br>出处，至少一条 |

## mansions

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the mansion<br>宿的英文代号 |
| `name` | string | ✓ | Name of the mansion<br>宿名 |
| `equatorial` | number | ✓ | Equatorial width in du<br>赤道宿度，古度 |
| `ecliptic` | number | ✓ | Ecliptic width in du<br>黄道宿度，古度 |

## palaces

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `branch` | "子" / "丑" / "寅" / "卯" / "辰" / "巳" / "午" / "未" / "申" / "酉" / "戌" / "亥" | ✓ | Branch of the palace<br>宫支 |
| `mansion` | string | ✓ | Mansion in which the palace begins<br>宫的起点在哪一宿 |
| `degree` | number | ✓ | Ecliptic du past the start of that mansion<br>入宿的黄道古度 |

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
