# Determinative stars of the 28 lunar mansions 二十八宿距星

`data/mansion-stars.json` · `schema/mansion-stars.schema.json`

## File 文件

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `$schema` | string | ✓ | Relative path of the JSON Schema of this file<br>本文件的 JSON Schema 的相对路径 |
| `id` | "mansion-stars" | ✓ | File identifier<br>文件代号 |
| `title` | string | ✓ | Chinese title<br>中文名 |
| `titleEn` | string | ✓ | English title<br>英文名 |
| `version` | string | ✓ | Version of the data package<br>数据包版本号 |
| `generated` | string | ✓ | Date the data was last changed<br>数据最后一次修改的日期 |
| `license` | string | ✓ | Licence<br>许可 |
| `attribution` | string | ✓ | Attribution line<br>署名写法 |
| `method` | string | ✓ | Conventions and how to use the numbers<br>用法与口径 |
| `methodEn` | string | ✓ | English version of method<br>method 的英文 |
| `sources` | object[] | ✓ | Source catalogue<br>星表出处 |
| `standard` | object[] | ✓ | Standard modern determinative stars, 28 entries starting from 娄<br>标准今距星，娄宿起 28 项 |
| `historical` | object[] | ✓ | Determinative stars of the Yuan-dynasty Shoushi calendar where they differ<br>另一说的距星 |

## sources

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `title` | string | ✓ | Title of the catalogue<br>星表名 |
| `author` | string |  | Author<br>作者 |
| `publisher` | string |  | Publisher<br>发布者 |
| `published` | string |  | Date published<br>发布日期 |
| `doi` | string | ✓ | DOI<br>DOI |
| `url` | string | ✓ | URL<br>网址 |
| `file` | string |  | File used<br>所用的文件 |
| `license` | string | ✓ | Licence<br>许可 |
| `attribution` | string | ✓ | Attribution line<br>署名写法 |
| `fetched` | string | ✓ | Date downloaded<br>下载日期 |

## standard

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the mansion<br>宿的英文代号 |
| `name` | string | ✓ | Name of the mansion<br>宿名 |
| `designation` | string | ✓ | Bayer or Flamsteed designation<br>拜耳或弗兰斯蒂德名 |
| `hip` | integer | ✓ | Hipparcos number<br>依巴谷星表编号 |
| `ra` | number | ✓ | Right ascension, degrees<br>赤经，度 |
| `dec` | number | ✓ | Declination, degrees<br>赤纬，度 |
| `pmRa` | number | ✓ | Proper motion in right ascension, mas/yr, including the cos(dec) factor<br>赤经自行，毫角秒每年，已乘赤纬余弦 |
| `pmDec` | number | ✓ | Proper motion in declination, mas/yr<br>赤纬自行，毫角秒每年 |

## historical

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the mansion<br>宿的英文代号 |
| `name` | string | ✓ | Name of the mansion<br>宿名 |
| `designation` | string | ✓ | Bayer or Flamsteed designation<br>拜耳或弗兰斯蒂德名 |
| `hip` | integer | ✓ | Hipparcos number<br>依巴谷星表编号 |
| `ra` | number | ✓ | Right ascension, degrees<br>赤经，度 |
| `dec` | number | ✓ | Declination, degrees<br>赤纬，度 |
| `pmRa` | number | ✓ | Proper motion in right ascension, mas/yr, including the cos(dec) factor<br>赤经自行，毫角秒每年，已乘赤纬余弦 |
| `pmDec` | number | ✓ | Proper motion in declination, mas/yr<br>赤纬自行，毫角秒每年 |
