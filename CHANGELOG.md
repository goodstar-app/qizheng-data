# 版本记录 Changelog

## 1.1.1 · 2026-12-25

《郑氏星案》四十盘的全部星位与明刻本对校。All star positions of the forty charts collated with a Ming printing.

- `ming` 字段补全：1.1.0 版未与明刻本对校的 318 项，173 项两版相同，95 项不同，50 项明刻本认不清。The field `ming` is now given throughout: of the 318 positions not collated in 1.1.0, the Ming printing agrees in 173, differs in 95 and is illegible in 50.
- 第 19 盘罗睺，原书所印为井宿 1 度，1.1.0 版误录为斗宿 1 度，现照原书录入，斗宿 1 度改作校正值。Chart 19, Luohou: the book prints 井 1; 1.1.0 gave 斗 1, which is now the corrected value.
- 第 27 盘罗睺，补出取值斗宿 22 度，存疑。Chart 27, Luohou: the value 斗 22 is supplied and marked doubtful.
- 第 10 盘太阳，明刻本此字刻作「元」，当读为「九」，依据写详，取值不变。Chart 10, Sun: the character in the Ming printing is cut as 元 and is to be read 九; the grounds are given in full and the value is unchanged.
- 第 35 盘太阳，明刻本所印为轸宿 4 度，1.1.0 版误记为 14 度，校正值不变，依据改正。第 23、37 盘的依据一并写详。Chart 35, Sun: the Ming printing has 轸 4, not 14 as stated in 1.1.0; the correction stands and its grounds are revised. The grounds for charts 23 and 37 are given more fully.
- 第 8、31 盘的出生年为 1376 年，已入明代，说明文字改作「元代与明初」。Charts 8 and 31 date from 1376, in the early Ming; the notes now say so.

## 1.1.0 · 2026-12-25

《郑氏星案》四十盘的星位与明刻本对校。The star positions of the forty charts collated with a Ming printing.

- 星位有取值的由 341 项增至 430 项，新增 `source`、`ming`、`emended`、`basis`、`basisEn` 五个字段。Positions with a value rise from 341 to 430; the fields `source`, `ming`, `emended`, `basis` and `basisEn` are added.
- 改正 1.0.0 版的 12 项。Twelve positions in 1.0.0 corrected: 第 2 盘火，第 9 盘罗、计，第 18 盘水，第 25 盘火，第 28 盘月，第 29 盘水，第 32 盘水，第 38 盘孛，第 39 盘水、火、木 (charts 2, 9, 18, 25, 28, 29, 32, 38, 39).
- 紫炁的重算结果改为 38 张中 36 张同宿、30 张相差不足 2 度；1.0.0 版只有 21 张可比。The result for Ziqi is now 36 of 38 charts in the same mansion and 30 within 2°; only 21 charts could be compared in 1.0.0.
- 原书印错的 10 项给出校正值与依据。Corrections with their grounds are given for ten positions where the book is in error.
- 四十盘的推定日期不变。The inferred dates are unchanged.

## 1.0.0 · 2026-12-22

首次发布。First public release.

- 授时历二十八宿宿度与十二宫过宫度数。Mansion widths and palace boundaries of the Shoushi calendar.
- 量天尺。Graduated ruler for the life degree.
- 命宫、命度、紫炁与大限的起法。Rules for the life palace, the life degree, Ziqi and the major limits.
- 《郑氏星案》四十盘。The forty charts of Zheng's Case Book.
- 庙旺、神煞、化曜、用恩仇难、星格。Dignities, spirit stars, transformed luminaries, helping and harming stars, and named patterns.
- 二十八宿距星与 ΔT。Determinative stars and Delta T.
