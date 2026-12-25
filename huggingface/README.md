---
pretty_name: 七政四余数表 Qizheng Siyu Data
license: cc-by-4.0
language:
  - zh
  - en
size_categories:
  - 1K<n<10K
tags:
  - tabular
  - astronomy
  - history-of-astronomy
  - chinese-astrology
  - lunar-mansions
  - classical-chinese
configs:
- config_name: shoushi-mansions
  data_files: csv/shoushi-mansions.csv
  default: true
- config_name: shoushi-palaces
  data_files: csv/shoushi-palaces.csv
- config_name: life-degree-ruler
  data_files: csv/life-degree-ruler.csv
- config_name: mansion-stars
  data_files: csv/mansion-stars.csv
- config_name: zheng-charts
  data_files: csv/zheng-charts.csv
- config_name: zheng-stars
  data_files: csv/zheng-stars.csv
- config_name: zheng-limits
  data_files: csv/zheng-limits.csv
- config_name: delta-t
  data_files: csv/delta-t.csv
---

# 七政四余数表 Qizheng Siyu Data

本数据集收录七政四余排盘所用的宿度、量天尺、起法与古籍数表，并附《郑氏星案》所载四十张元代星盘，各项均注明出处。版本 1.1.0，由 [GoodStar](https://goodstar.app) 整理。

Reference tables for Qizheng Siyu (七政四余), a Chinese horoscopic astrology: mansion widths, the graduated ruler for the life degree (量天尺), rules and tables from the classical texts, and transcriptions of forty Yuan-dynasty charts, each with its source. Version 1.1.0, compiled by [GoodStar](https://goodstar.app).

## 子集 Subsets

| 名称 | Title | 文件 File | 行数 Rows |
|---|---|---|---|
| 授时历二十八宿宿度 | Mansion widths of the Shoushi calendar | `csv/shoushi-mansions.csv` | 28 |
| 授时历十二宫过宫度数 | Palace boundaries of the Shoushi calendar | `csv/shoushi-palaces.csv` | 12 |
| 量天尺 | Graduated ruler for the life degree (liangtian chi) | `csv/life-degree-ruler.csv` | 28 |
| 二十八宿距星 | Determinative stars | `csv/mansion-stars.csv` | 30 |
| 《郑氏星案》四十盘：命宫、命度与推定的出生时刻 | Forty charts: life palace, life degree and inferred birth time | `csv/zheng-charts.csv` | 40 |
| 《郑氏星案》四十盘：各星的宿与度 | Forty charts: positions of the stars | `csv/zheng-stars.csv` | 440 |
| 《郑氏星案》四十盘：各段大限的起岁 | Forty charts: starting ages of the major limits | `csv/zheng-limits.csv` | 280 |
| ΔT 逐年表 | Delta T by year | `csv/delta-t.csv` | 4001 |

```python
from datasets import load_dataset

mansions = load_dataset("goodstar-app/qizheng-data", "shoushi-mansions", split="train")
```

附有原文出处的数据为 JSON 格式，存于 `data/` 目录，结构定义见 `schema/`，字段说明见 `format/`。

Data with citations of the original texts is provided as JSON in `data/`, with JSON Schema in `schema/` and field descriptions in `format/`.

| 名称 | Title | 文件 File | 条目数 Entries |
|---|---|---|---|
| 授时历二十八宿宿度与十二宫过宫度数 | Mansion widths and palace boundaries of the Shoushi calendar (1281) | `data/shoushi-mansions.json` | 40 |
| 量天尺 | Graduated ruler for the life degree (liangtian chi) | `data/life-degree-ruler.json` | 28 |
| 命宫、命度与紫炁的起法 | Rules for the life palace, the life degree and Ziqi | `data/methods.json` | 3 |
| 《郑氏星案》四十盘 | The forty charts of Zheng's Case Book | `data/zheng-charts.json` | 40 |
| 大限年数与限度 | Major limits: years per palace and progression | `data/limits.json` | 4 |
| 用恩仇难 | Helping and harming stars (yong, en, chou, nan) | `data/life-helpers.json` | 14 |
| 庙旺表 | Dignities of the eleven luminaries by palace | `data/dignity.json` | 6 |
| 神煞 | Spirit stars (shensha) | `data/shensha.json` | 106 |
| 化曜 | Transformed luminaries (huayao) | `data/huayao.json` | 47 |
| 星格 | Named chart patterns | `data/styles.json` | 151 |
| 二十八宿距星 | Determinative stars of the 28 lunar mansions | `data/mansion-stars.json` | 30 |
| ΔT 逐年表 | Delta T by year | `data/delta-t.json` | 4001 |

## 数据说明 Notes

《郑氏星案》的数值由人工智能依书影识读两遍，并经人工对照书影校核，有出入与从缺之处由人工智能另与明刻本对校，校读情形记于 `status` 字段，出生时刻为 GoodStar 推定。四十张星盘均属元代，紫炁没有对应的天体，其现代位置未经验证。

The values of the forty charts were transcribed from the scans twice by an AI model and checked against the scans by a human reader; positions that differed or were unclear were collated by an AI model with a Ming printing. The state of each reading is recorded in `status`. Birth times are inferred by GoodStar. All forty charts are from the Yuan dynasty. Ziqi corresponds to no celestial body, and its modern position has not been verified.

## 许可与引用 Licence and citation

采用 CC BY 4.0 许可协议，使用时须署名 GoodStar，并链接至 https://goodstar.app 。使用 `mansion-stars` 的，须同时署名原星表。

Licensed under CC BY 4.0. Please credit GoodStar and link to https://goodstar.app. Use of `mansion-stars` also requires attribution of the original catalogue:

> Boliang He, Chinese Ancient Astronomical Fundamental Reference Star Catalog, National Astronomical Data Center, 2024, DOI: 10.12149/100877, CC BY 4.0

引用格式 Citation:

> GoodStar，七政四余数表，版本 1.1.0，DOI: 10.5281/zenodo.25520779，https://goodstar.app

> GoodStar. Qizheng Siyu Data, version 1.1.0. DOI: 10.5281/zenodo.25520779. https://goodstar.app

勘误请提交至 [GitHub](https://github.com/goodstar-app/qizheng-data)。Corrections: [GitHub](https://github.com/goodstar-app/qizheng-data).
