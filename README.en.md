# Qizheng Siyu Data

[简体中文](README.md) | English

This dataset contains the mansion widths, the graduated ruler for the life degree (量天尺), rules and tables used in casting charts in Qizheng Siyu (七政四余, "Seven Governors and Four Remainders"), together with transcriptions of the forty fourteenth-century charts in *Zheng's Case Book* (郑氏星案). Every entry cites its source. The dataset is compiled by [GoodStar](https://goodstar.app), whose chart program uses the same tables. Positions of the Sun, Moon and planets must be computed from an ephemeris.

Version 1.1.1, 2026-12-25. Licensed under [CC BY 4.0](LICENSE).

## Overview of Qizheng Siyu

Qizheng Siyu is the traditional Chinese astrology that interprets a person's destiny from the state of the heavens at birth. The Seven Governors are the Sun, the Moon and the five planets Mercury, Venus, Mars, Jupiter and Saturn. The Four Remainders are Luohou (罗睺), Jidu (计都), Yuebei (月孛) and Ziqi (紫炁). Luohou and Jidu are the two nodes of the lunar orbit on the ecliptic, and Yuebei is the lunar apogee. Ziqi is a calculated point and corresponds to no celestial body.

To cast a chart, the positions of the eleven bodies are computed in degrees of the twenty-eight lunar mansions, and the life palace, the life degree and the twelve palaces are determined from the time of birth. The chart is then interpreted from the palaces and mansions occupied by the eleven bodies, with reference to their dignities, their helping and harming relations, the transformed luminaries, the spirit stars and the named chart patterns.

The art is traditionally said to date from the Tang dynasty. Zheng Xicheng (郑希诚) of the Yuan dynasty left *Zheng's Case Book*, and Wan Minying (万民英) of the Ming dynasty compiled *Xingxue Dacheng* (星学大成). *Zhang Guo Xingzong* (张果星宗) is preserved in *Gujin Tushu Jicheng* and *Xingxue Dacheng* in the *Siku Quanshu*; these are the principal texts of the art.

## Contents

| Title | File | Entries |
|---|---|---|
| Mansion widths and palace boundaries of the Shoushi calendar (1281) | `data/shoushi-mansions.json` | 40 |
| Graduated ruler for the life degree (liangtian chi) | `data/life-degree-ruler.json` | 28 |
| Rules for the life palace, the life degree and Ziqi | `data/methods.json` | 3 |
| The forty charts of Zheng's Case Book | `data/zheng-charts.json` | 40 |
| Major limits: years per palace and progression | `data/limits.json` | 4 |
| Helping and harming stars (yong, en, chou, nan) | `data/life-helpers.json` | 14 |
| Dignities of the eleven luminaries by palace | `data/dignity.json` | 6 |
| Spirit stars (shensha) | `data/shensha.json` | 106 |
| Transformed luminaries (huayao) | `data/huayao.json` | 47 |
| Named chart patterns | `data/styles.json` | 151 |
| Determinative stars of the 28 lunar mansions | `data/mansion-stars.json` | 30 |
| Delta T by year | `data/delta-t.json` | 4001 |

Tabular data is also provided as CSV with identical values:

| Title | File | Rows |
|---|---|---|
| Mansion widths of the Shoushi calendar | `csv/shoushi-mansions.csv` | 28 |
| Palace boundaries of the Shoushi calendar | `csv/shoushi-palaces.csv` | 12 |
| Graduated ruler for the life degree (liangtian chi) | `csv/life-degree-ruler.csv` | 28 |
| Determinative stars | `csv/mansion-stars.csv` | 30 |
| Forty charts: life palace, life degree and inferred birth time | `csv/zheng-charts.csv` | 40 |
| Forty charts: positions of the stars | `csv/zheng-stars.csv` | 440 |
| Forty charts: starting ages of the major limits | `csv/zheng-limits.csv` | 280 |
| Delta T by year | `csv/delta-t.csv` | 4001 |

## Format

Data files are JSON. The structure of each file is defined by the JSON Schema of the same name in `schema/`, and its fields are described in `format/`. The principal fields are:

| Field | Content |
|---|---|
| `method` | Procedure, in Chinese; English in `methodEn` where available |
| `sources` | Book, edition, juan, section title and original text |
| `decided` | Readings adopted by GoodStar where the books are silent |
| `otherReadings` | Variant statements found in the books |

Names of stars, mansions, palaces and spirit stars are given in simplified Chinese. Quotations in `sources` follow the characters of the edition cited and are unpunctuated. CSV files are encoded in UTF-8; empty cells correspond to `null`.

## Zheng's Case Book

*Zheng's Case Book* is the work of Zheng Xicheng of Wenzhou and survives in *Gujin Tushu Jicheng*. It contains forty charts, with inferred birth years between 1312 and 1376. In `data/zheng-charts.json`, `printed` records the values printed in the book and `inferred` the birth times derived from them. A link to the scan is given for each chart.

The printed values were transcribed from the scans twice by an AI model and checked against the scans by a human reader. All star positions were then collated by an AI model with a Ming printing, [*Guo lao xing zong ming ge da quan*](https://babel.hathitrust.org/cgi/pt?id=mdp.39015088726438). The value given is that of *Gujin Tushu Jicheng*, or of the Ming printing where the former is illegible, and the readings of both editions are recorded. The 119 positions where the two transcriptions differed, or where the print was unclear or doubtful, have the `status` `collated`, `noDegree` or `absent`. On the other 318 both transcriptions agree; the Ming printing has the same reading in 173, a different one in 95, and is illegible in 50. Values are as printed. In 11 positions where the book is in error and an edition, the palace, the order within the palace, the width of the mansion or a commentary allows a correction, `emended` gives the corrected value and `basisEn` the grounds.

Birth dates for these charts have been worked out before: Li Guangpu, *Zhengshi xing'an xinquan* (Wuling, 1998), dated fifteen of them. The dates in this dataset were derived independently by GoodStar.

The forty charts list 440 star positions. Of these, 431 have both a mansion and a degree. In 4 the book prints the mansion alone, 2 are printed in neither edition, and the remaining 3 are illegible and given as `null`. Of the 280 starting ages of the major limits, 219 have a value. The charts serve to select and test the mansion widths and rules, and are not an input to the casting of charts.

Recomputing the charts from the tables in this dataset gives:

| Item | Charts compared | Agree | Remarks |
|---|---|---|---|
| Life palace | 40 | 40 | |
| Life degree, within 2° | 40 | 39 | Chart 25 differs by 2.7° |
| Age on leaving the life palace | 39 | 31 | The other 8 differ by one year |
| Mansion of Ziqi | 38 | 36 | 30 agree within 2° |

The computation is in `examples/forty_charts.py` (Python 3.8 or later).

All forty charts are from the Yuan and early Ming dynasties, and the comparison applies to the mansion widths and rules of that period. Ziqi corresponds to no celestial body, and its modern position has not been verified.

## Sources

- **Shoushi calendar.** *Yuan Shi*, juan 54, Baina facsimile of the Hongwu edition, collated with the Wenyuange *Siku Quanshu* copy. Misprints and the grounds for each correction are recorded in `note`.
- **Rules and astrological tables.** *Xingxue Dacheng*, *Siku Quanshu* edition; *Zhang Guo Xingzong*, as included in *Gujin Tushu Jicheng*, Yishu Dian, juan 567–585. Links point to Chinese Wikisource. Where its transcription departs from the scan, the scan is followed.
- **Graduated ruler (量天尺).** Its use is described in *Zhang Guo Xingzong* and *Xingxue Dacheng*. The books do not state the widths of the mansions on it. GoodStar adopts the equatorial widths of the Shoushi calendar, selected by comparison with the forty charts; the grounds are given in `decided`.
- **Ziqi.** *Ming Shi*, juan 35 and 36, *Siku Quanshu* edition.
- **Determinative stars.** Boliang He, *Chinese Ancient Astronomical Fundamental Reference Star Catalog*, National Astronomical Data Center, 2024, [DOI 10.12149/100877](https://doi.org/10.12149/100877). Epoch J2000.
- **Delta T.** [Espenak–Meeus polynomials](https://eclipse.gsfc.nasa.gov/SEcat5/deltatpoly.html) (NASA) up to 1973; [observed](https://maia.usno.navy.mil/ser7/deltat.data) and [predicted](https://maia.usno.navy.mil/ser7/deltat.preds) values of the U.S. Naval Observatory from 1974; thereafter the last predicted value extended by the increments of the polynomials.

## Licence and attribution

The dataset is licensed under the [Creative Commons Attribution 4.0 International Licence](LICENSE), which permits copying, redistribution, modification and commercial use. Please credit GoodStar and link to https://goodstar.app.

Each item was either compiled by GoodStar from historical texts in the public domain or taken from published material whose terms permit redistribution under CC BY 4.0; see Sources. Data under incompatible terms is not included.

Use of the determinative star data also requires attribution of the original catalogue:

> Boliang He, Chinese Ancient Astronomical Fundamental Reference Star Catalog, National Astronomical Data Center, 2024, DOI: 10.12149/100877, CC BY 4.0

The quoted historical texts are in the public domain.

## Citation

> GoodStar. Qizheng Siyu Data, version 1.1.1. DOI: 10.5281/zenodo.25520778. https://goodstar.app

Other citation formats can be generated from `CITATION.cff`.

## Corrections

Corrections may be submitted through GitHub Issues or sent to support@goodstar.app, with the name of the entry and the book, edition and juan on which the correction is based. Revisions are listed in [CHANGELOG.md](CHANGELOG.md).
