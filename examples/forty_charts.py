"""Check the rules in this package against the forty fourteenth-century charts.
用本数据包重算《郑氏星案》四十盘的命宫、命度、起限岁数与紫炁。

Needs Python 3.8+ and nothing else. Run from the root of the repository:

    python3 examples/forty_charts.py
"""
import json
from math import cos, floor, radians, sin
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"


def load(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


SHOUSHI = load("shoushi-mansions")
DELTA_T = load("delta-t")
CHARTS = load("zheng-charts")["charts"]
ZIQI = next(item for item in load("methods")["items"] if item["id"] == "ziqi")["values"]

DU = 360 / SHOUSHI["circle"]  # degrees in one ancient degree 一古度合多少度
MANSIONS = SHOUSHI["mansions"]
NAMES = [m["name"] for m in MANSIONS]
JI = NAMES.index("箕")


def ecliptic_scale():
    """Start of every mansion in degrees, counted from the start of 箕. 各宿的黄道起点，从箕宿初度量起。"""
    starts, at = {}, 0.0
    for k in range(28):
        mansion = MANSIONS[(JI + k) % 28]
        starts[mansion["name"]] = at
        at += mansion["ecliptic"] * DU
    return starts


ECLIPTIC = ecliptic_scale()
EQUATORIAL = {m["name"]: m["start"] for m in load("life-degree-ruler")["mansions"]}  # the ruler 量天尺


def locate(starts, x):
    """Mansion and degree at position x of a scale. 尺上某一点在哪一宿几度。"""
    name = max((n for n in starts if starts[n] <= x % 360), key=lambda n: starts[n])
    return name, x % 360 - starts[name]


def sun_longitude(jd_ut):
    """Apparent longitude of the Sun, low-precision formula in Meeus, Astronomical Algorithms, ch. 25. 太阳视黄经。"""
    year = 2000 + (jd_ut - 2451545) / 365.25
    seconds = DELTA_T["values"][floor(year) - DELTA_T["firstYear"]]
    t = (jd_ut + seconds / 86400 - 2451545) / 36525
    mean = 280.46646 + 36000.76983 * t + 0.0003032 * t * t
    m = radians(357.52911 + 35999.05029 * t - 0.0001537 * t * t)
    centre = (
        (1.914602 - 0.004817 * t - 0.000014 * t * t) * sin(m)
        + (0.019993 - 0.000101 * t) * sin(2 * m)
        + 0.000289 * sin(3 * m)
    )
    return (mean + centre - 0.00569 - 0.00478 * sin(radians(125.04 - 1934.136 * t))) % 360


def precession(jd):
    t = (jd - 2451545) / 36525
    terms = (5028.796195, 1.1054348, 0.00007964, -0.000023857, -0.0000000383)
    return sum(c * t ** (i + 1) for i, c in enumerate(terms)) / 3600


def sun_on_ecliptic_scale(jd_ut):
    """Degrees from the start of 箕, as described in method of shoushi-mansions.json. 太阳离箕宿初度的度数。"""
    moved = precession(jd_ut) - precession(SHOUSHI["epochJdUt"])
    return (sun_longitude(jd_ut) - 270 + SHOUSHI["solsticeInJi"] * DU - moved) % 360


def palace_of(x):
    """Branch of the palace containing x on the ecliptic scale. 黄道上某一点在哪一宫。"""
    def past(palace):
        return (x - ECLIPTIC[palace["mansion"]] - palace["degree"] * DU) % 360
    return min(SHOUSHI["palaces"], key=past)["branch"]


def life(sun, sun_palace, hour_branch, ruler):
    """Life palace, and life degree as a position on the ruler. 命宫，命度在尺上的位置。"""
    steps = (3 - BRANCHES.index(hour_branch)) % 12
    palace = BRANCHES[(BRANCHES.index(sun_palace) + steps) % 12]
    mansion, degree = locate(ECLIPTIC, sun)
    return palace, (ruler[mansion] + degree - 30 * steps) % 360


def middle(mansion, degree, ruler):
    """A printed whole degree stands for the middle of that degree. 印的整数度取这一度的正中。"""
    return ruler[mansion] + (degree + 0.5) * DU


def gap(a, b):
    return (a - b + 180) % 360 - 180


def ziqi(jd_ut):
    """Ziqi on the ecliptic scale. 紫炁离箕宿初度的度数。"""
    days = ZIQI["afterSolsticeDays"] + jd_ut - SHOUSHI["epochJdUt"]
    return days % ZIQI["periodDays"] / ZIQI["periodDays"] * 360


def first_age(printed):
    """Age at which the limit leaves the life palace, from the printed life degree. 照印的命度推走完命宫的虚岁。"""
    palace = next(p for p in SHOUSHI["palaces"] if p["branch"] == printed["lifePalace"])
    edge = middle(palace["mansion"], palace["degree"] - 0.5, EQUATORIAL)
    inside = gap(middle(printed["lifeMansion"], printed["lifeDegree"], EQUATORIAL), edge) % 360
    return 11 + floor(inside / 3)


def star(chart, name):
    return next(s for s in chart["printed"]["stars"] if s["star"] == name)


def check_life():
    palaces = close = same_mansion = 0
    print("No. date        printed   computed   difference (degrees)")
    for chart in CHARTS:
        printed, birth = chart["printed"], chart["inferred"]
        sun = sun_on_ecliptic_scale(birth["jdUt"])
        palace, point = life(sun, palace_of(sun), printed["pillars"][3][1], EQUATORIAL)
        mansion, degree = locate(EQUATORIAL, point)
        difference = gap(point, middle(printed["lifeMansion"], printed["lifeDegree"], EQUATORIAL))
        palaces += palace == printed["lifePalace"]
        same_mansion += mansion == printed["lifeMansion"]
        close += abs(difference) <= 2
        print(f"{chart['number']:>2}  {birth['date']}  {printed['lifePalace']} {printed['lifeMansion']}{printed['lifeDegree']:<3}  "
              f"{palace} {mansion}{degree / DU:<5.1f} {difference:+.1f}")
    print(f"life palace identical 命宫相同: {palaces}/{len(CHARTS)}")
    print(f"life degree within 2 degrees 命度相差不到 2 度: {close}/{len(CHARTS)}")
    print(f"same mansion 命度的宿相同: {same_mansion}/{len(CHARTS)}")


def check_ruler():
    charts = [c for c in CHARTS if star(c, "日")["degree"] is not None]
    for kind, ruler in (("equatorial 赤道宿度", EQUATORIAL), ("ecliptic 黄道宿度", ECLIPTIC)):
        near = 0
        for chart in charts:
            printed, sun = chart["printed"], star(chart, "日")
            steps = (3 - BRANCHES.index(printed["pillars"][3][1])) % 12
            point = middle(sun["mansion"], sun["degree"], ruler) - 30 * steps
            near += abs(gap(point, middle(printed["lifeMansion"], printed["lifeDegree"], ruler))) <= 1
        print(f"from the printed Sun, within 1 degree 用图上印的日度推, {kind}: {near}/{len(charts)}")


def check_ages():
    pairs = [(first_age(c["printed"]), c["printed"]["limits"][0]["age"]) for c in CHARTS]
    pairs = [(rule, age) for rule, age in pairs if age is not None]
    print(f"first age identical 起限岁数相同: {sum(rule == age for rule, age in pairs)}/{len(pairs)}, "
          f"one year apart 差一岁: {sum(abs(rule - age) == 1 for rule, age in pairs)}")


def check_ziqi():
    charts = [c for c in CHARTS if star(c, "炁")["degree"] is not None]
    same = close = 0
    for chart in charts:
        printed, x = star(chart, "炁"), ziqi(chart["inferred"]["jdUt"])
        same += locate(ECLIPTIC, x)[0] == printed["mansion"]
        close += abs(gap(x, middle(printed["mansion"], printed["degree"], ECLIPTIC))) <= 2
    print(f"Ziqi in the same mansion 紫炁的宿相同: {same}/{len(charts)}, within 2 degrees 相差不到 2 度: {close}")


if __name__ == "__main__":
    check_life()
    check_ruler()
    check_ages()
    check_ziqi()
