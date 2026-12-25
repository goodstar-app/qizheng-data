# The forty charts of Zheng's Case Book 《郑氏星案》四十盘

`data/zheng-charts.json` · `schema/zheng-charts.schema.json`

## File 文件

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `$schema` | string | ✓ | Relative path of the JSON Schema of this file<br>本文件的 JSON Schema 的相对路径 |
| `id` | "zheng-charts" | ✓ | File identifier<br>文件代号 |
| `title` | string | ✓ | Chinese title<br>中文名 |
| `titleEn` | string | ✓ | English title<br>英文名 |
| `version` | string | ✓ | Version of the data package<br>数据包版本号 |
| `generated` | string | ✓ | Date the data was last changed<br>数据最后一次修改的日期 |
| `license` | string | ✓ | Licence<br>许可 |
| `attribution` | string | ✓ | Attribution line<br>署名写法 |
| `method` | string | ✓ | Conventions and how to use the numbers<br>用法与口径 |
| `methodEn` | string | ✓ | English version of method<br>method 的英文 |
| `charts` | object[] | ✓ | The forty charts<br>四十张盘 |

## charts

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `number` | integer | ✓ | Chart number in the order of the book<br>盘号，照书里的次序 |
| `juan` | string | ✓ | Juan of Gujin Tushu Jicheng<br>古今图书集成的卷 |
| `title` | string | ✓ | Title of the section<br>篇名 |
| `scanPage` | integer | ✓ | Page of the scan<br>所在书影的页 |
| `scanUrl` | string | ✓ | URL of the scan<br>书影网址 |
| `printed` | object | ✓ | What the book prints<br>书上印的 |
| `inferred` | object | ✓ | Inferred by GoodStar; not in the book<br>GoodStar 推定的，书上没有 |

## charts.printed

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `pillars` | string[] | ✓ | Four pillars: year, month, day, hour<br>四柱，年、月、日、时 |
| `sex` | "女" / null | ✓ | 女 (female) where the chart is headed 女命; null where the book does not say<br>图上印「女命」的写女；没有标的为 null |
| `lifePalace` | "子" / "丑" / "寅" / "卯" / "辰" / "巳" / "午" / "未" / "申" / "酉" / "戌" / "亥" | ✓ | Branch of the life palace<br>命宫 |
| `lifeMansion` | string | ✓ | Mansion of the life degree<br>命度在哪一宿 |
| `lifeDegree` | integer | ✓ | Degree of the life degree within that mansion<br>命度入宿的度数 |
| `stars` | object[] | ✓ | The eleven luminaries<br>十一曜 |
| `limits` | object[] | ✓ | Starting ages of the major limits after the life palace<br>出命宫以后各段大限的起岁 |

## charts.printed.stars

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `star` | string | ✓ | Star: 日 Sun, 月 Moon, 水 Mercury, 金 Venus, 火 Mars, 木 Jupiter, 土 Saturn, 炁 Ziqi, 孛 Yuebei, 罗 Luohou, 计 Jidu<br>星名 |
| `mansion` | string / null | ✓ | Mansion; null where none is printed or it cannot be read<br>宿；没有印或认不清的为 null |
| `degree` | integer / null | ✓ | Degree within the mansion, 0 where 初 is printed; null where none is printed or it cannot be read<br>入宿的度数，图上印「初」的为 0；没有印或认不清的为 null |
| `palace` | "子" / "丑" / "寅" / "卯" / "辰" / "巳" / "午" / "未" / "申" / "酉" / "戌" / "亥" / null | ✓ | Palace in which the star is printed<br>印在哪一宫 |
| `status` | "agreed" / "collated" / "noDegree" / "absent" / "degreeDiffers" / "mansionDiffers" / "singleReading" / "unread" | ✓ | agreed: both passes agree; collated: settled by collating the two editions; noDegree: the mansion is printed without a degree; absent: the star is printed in neither edition; degreeDiffers: same mansion, different degree; mansionDiffers: different mansion; singleReading: read in one pass only; unread: read in neither pass<br>agreed 两遍相同；collated 经两种版本对校；noDegree 只印宿名，没有印度数；absent 两种版本都没有印这颗星；degreeDiffers 宿同度不同；mansionDiffers 宿不同；singleReading 只有一遍读出；unread 两遍都没有读出 |
| `source` | "tushu" / "ming" / null | ✓ | Edition the value is taken from: tushu, Gujin Tushu Jicheng; ming, the Ming printing; null where there is no value<br>取值所据的版本：tushu 是《古今图书集成》，ming 是明刻本；没有取值的为 null |
| `ming` | string / null | ✓ | Reading of the Ming printing, given only for collated positions; an empty string where nothing is printed, a mansion alone where no degree is printed, null where illegible or not collated<br>明刻本所印，只有对校过的才写；空串是没有印，只有宿名的是没有印度数，认不清或没有对校的为 null |
| `emended` | string / null | ✓ | Corrected mansion and degree where the book is in error; null otherwise<br>原书印错的，校正后的宿与度；没有校正的为 null |
| `basis` | string / null | ✓ | Grounds for the correction, in Chinese<br>校正的依据 |
| `basisEn` | string / null | ✓ | Grounds for the correction, in English<br>校正依据的英文 |
| `doubtful` | boolean | ✓ | The print remains doubtful<br>字迹仍有疑问 |
| `readings` | (string / null)[] | ✓ | What the first and second pass read; null where a pass read nothing, ? where a character is unclear<br>第一遍、第二遍各读成什么；null 是那一遍没有读出，? 是认不清 |

## charts.printed.limits

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `house` | string | ✓ | House: 相貌 appearance, 福德 fortune, 官禄 office, 迁移 travel, 疾厄 illness, 夫妻 marriage, 奴仆 servants<br>人事宫 |
| `age` | integer / null | ✓ | Age (counted from 1 at birth) at which the limit enters this palace; null where it cannot be read<br>行到这一宫的岁数，虚岁；认不清的为 null |
| `status` | "agreed" / "differs" / "unclear" / "blank" | ✓ | agreed: both passes agree; differs: they disagree; unclear: at least one pass could not read it in full; blank: neither pass saw a number<br>agreed 两遍相同；differs 两遍不同；unclear 至少一遍认不全；blank 两遍都没有看到数字 |
| `doubtful` | boolean | ✓ | The two passes agree, but one of them marked the print as unclear<br>两遍读数相同，但有一遍记了字迹不清 |
| `readings` | (string / null)[] | ✓ | What the first and second pass read; null where a pass read nothing, ? where a character is unclear<br>第一遍、第二遍各读成什么；null 是那一遍没有读出，? 是认不清 |

## charts.inferred

| Field 字段 | Type 类型 | Required 必填 | Description 说明 |
|---|---|---|---|
| `calendar` | "julian" | ✓ | Calendar: Julian<br>历法：儒略历 |
| `date` | string | ✓ | Date, year-month-day<br>日期，年-月-日 |
| `hour` | number | ✓ | Local mean time in hours, the middle of the double hour; 0.5 for 子<br>地方平时，取时辰的正中；子时取零时半 |
| `jdUt` | number | ✓ | Julian Day in UT, taking longitude 120.65° E<br>UT 儒略日，经度取东经 120.65 度 |
| `note` | string |  | Why the inference is less certain<br>推定把握较低的缘故 |
| `noteEn` | string |  | English version of note<br>note 的英文 |
