"""Generate the 1936 Iranian state files and their localisation.

The province partition and all per-state data live in this file so that the
layout can be validated as a whole. Run from the mod root:

    python tools/build_states.py

Sources for the administrative layout:
  * Traditional divisions still in force in Dey 1314 / January 1936
    (12 ostans + Tehran): "استان‌های ایران", Persian Wikipedia.
  * Province coordinates derived from map/provinces.bmp and calibrated
    against known city coordinates.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATES_DIR = ROOT / "history" / "states"
LOC_DIR = ROOT / "localisation" / "english" / "replace"

# filename, id, name, category, manpower, resources, infra, factories, air, naval, vps, provinces
# factories: (arms_factory, industrial_complex)
STATES = [
    ("266-Persia.txt", 266, "Tehran", "large_city", 650000, {}, 4, (2, 2), 2, {},
     [(10837, 10), (10768, 1), (7969, 1)],
     [10837, 10768, 7969]),
    ("1082-Mazandaran.txt", 1082, "Mazandaran", "rural", 780000, {}, 2, (0, 0), 0, {},
     [(10385, 2), (4580, 1)],
     [4580, 10385]),
    ("1083-Astarabad.txt", 1083, "Astarabad", "rural", 330000, {}, 1, (0, 0), 0, {},
     [(7602, 2)],
     [7602]),
    ("420-Gilan.txt", 420, "Gilan", "rural", 950000, {}, 2, (0, 1), 0, {},
     [(4637, 2), (4609, 1)],
     [4609, 4637, 10454]),
    ("1084-Zanjan.txt", 1084, "Zanjan", "rural", 430000, {"steel": 2}, 1, (0, 0), 0, {},
     [(4553, 2)],
     [4553, 10523, 2071]),
    ("1000-East Azerbaijan.txt", 1000, "East Azerbaijan", "large_city", 1350000, {}, 3, (0, 1), 1, {},
     [(1896, 4), (4825, 1)],
     [1896, 4825, 4755, 12793, 12861]),
    ("1085-Ardabil.txt", 1085, "Ardabil", "rural", 380000, {}, 1, (0, 0), 0, {},
     [(4901, 2)],
     [4901]),
    ("419-Azerbaijan.txt", 419, "West Azerbaijan", "rural", 870000, {}, 2, (0, 0), 0, {},
     [(7604, 3), (1822, 1)],
     [1636, 7604, 13120, 1822]),
    ("1001-Kurdistan.txt", 1001, "Kurdistan", "rural", 430000, {}, 1, (0, 0), 0, {},
     [(4943, 2), (9816, 1)],
     [4943, 9816]),
    ("1086-Kermanshah.txt", 1086, "Kermanshah", "rural", 580000, {"oil": 6}, 2, (0, 0), 0, {},
     [(5098, 3)],
     [5098, 12773]),
    ("421-Kurdistan.txt", 421, "Ilam", "pastoral", 190000, {}, 1, (0, 0), 0, {},
     [(829, 1)],
     [829, 10774]),
    ("1087-Lorestan.txt", 1087, "Lorestan", "rural", 430000, {}, 1, (0, 0), 0, {},
     [(5050, 2)],
     [5050]),
    ("413-Khuzestan.txt", 413, "Khuzestan", "town", 620000, {"oil": 34}, 3, (0, 1), 0, {5005: 2},
     [(7953, 3), (5005, 2)],
     [1922, 5005, 5089, 7953]),
    ("412-Fars.txt", 412, "Fars", "large_town", 1050000, {}, 2, (0, 1), 0, {},
     [(8117, 4), (4966, 1)],
     [4966, 8117, 10797, 10881]),
    ("1088-Bushehr.txt", 1088, "Bushehr", "pastoral", 240000, {}, 1, (0, 0), 0, {12832: 1},
     [(12832, 2)],
     [12832]),
    ("1089-Laristan.txt", 1089, "Laristan", "rural", 390000, {}, 1, (0, 0), 0, {7982: 2},
     [(7982, 2), (4959, 1), (13312, 1)],
     [4959, 13312, 7982, 12780, 12863]),
    ("414-Kerman.txt", 414, "Kerman", "rural", 560000, {"steel": 6, "chromium": 2}, 2, (0, 0), 0, {},
     [(10913, 3), (12809, 1)],
     [1986, 10913, 11249, 12809]),
    ("410-Sistan.txt", 410, "Baluchistan", "pastoral", 330000, {"chromium": 1}, 1, (0, 0), 0, {},
     [(10782, 2), (4891, 1), (2070, 1)],
     [1889, 2039, 2070, 4891, 13082, 10782]),
    ("1090-Sistan.txt", 1090, "Sistan", "pastoral", 240000, {}, 1, (0, 0), 0, {},
     [(12895, 1)],
     [12895]),
    ("416-Razavi Khorasan.txt", 416, "Khorasan", "large_town", 1320000, {"chromium": 2, "steel": 2}, 3, (0, 1), 2, {},
     [(5029, 4), (1957, 1), (11671, 1)],
     [5029, 1957, 2000, 5073, 1888, 10806, 11671, 8009]),
    ("418-Semnan.txt", 418, "Semnan", "rural", 240000, {}, 1, (0, 0), 0, {},
     [(8093, 1)],
     [8093, 12748, 12818, 12704, 10873]),
    ("1091-Qom.txt", 1091, "Qom", "pastoral", 190000, {}, 1, (0, 0), 0, {},
     [(10922, 2)],
     [10922]),
    ("1003-South Khorasan.txt", 1003, "South Khorasan", "rural", 380000, {}, 1, (0, 0), 0, {},
     [(7990, 2)],
     [7990, 10759, 10890, 12852, 12739]),
    ("1004-North Khorasan.txt", 1004, "North Khorasan", "rural", 240000, {}, 1, (0, 0), 0, {},
     [(10351, 1)],
     [10351, 1521, 7573]),
    ("411-Hormozgan.txt", 411, "Isfahan", "town", 810000, {"steel": 2}, 3, (0, 1), 1, {},
     [(2026, 4), (12756, 1), (4928, 1)],
     [2026, 4983, 8074, 12756, 4928]),
    ("1092-Kashan.txt", 1092, "Kashan", "pastoral", 190000, {}, 1, (0, 0), 0, {},
     [(5067, 1)],
     [5067]),
    ("1002-Yazd.txt", 1002, "Yazd", "rural", 330000, {}, 1, (0, 0), 0, {},
     [(8031, 2)],
     [1963, 8031, 10828]),
    ("417-Golestan.txt", 417, "Hamadan", "rural", 470000, {}, 1, (0, 0), 0, {},
     [(8040, 2)],
     [8040, 8125]),
    ("1093-Arak.txt", 1093, "Arak", "rural", 430000, {}, 2, (0, 0), 0, {},
     [(2065, 2)],
     [2065, 1982]),
]


def state_text(entry):
    filename, sid, name, category, manpower, resources, infra, factories, air, naval, vps, provinces = entry
    arms, civ = factories
    lines = []
    lines.append("")
    lines.append("state={")
    lines.append(f"\tid={sid}")
    lines.append(f'\tname="STATE_{sid}"')
    lines.append(f"\tmanpower = {manpower}")
    if resources:
        lines.append("\tresources={")
        for key in ("oil", "steel", "aluminium", "tungsten", "chromium", "rubber"):
            if key in resources:
                lines.append(f"\t\t{key}={resources[key]}")
        lines.append("\t}")
    lines.append(f"\tstate_category = {category}")
    lines.append("")
    lines.append("\thistory={")
    lines.append("\t\towner = PER")
    lines.append("\t\tbuildings = {")
    lines.append(f"\t\t\tinfrastructure = {infra}")
    if arms:
        lines.append(f"\t\t\tarms_factory = {arms}")
    if civ:
        lines.append(f"\t\t\tindustrial_complex = {civ}")
    if air:
        lines.append(f"\t\t\tair_base = {air}")
    for province, level in naval.items():
        lines.append(f"\t\t\t{province} = {{")
        lines.append(f"\t\t\t\tnaval_base = {level}")
        lines.append("\t\t\t}")
    lines.append("\t\t}")
    for province, value in vps:
        lines.append("\t\tvictory_points = {")
        lines.append(f"\t\t\t{province} {value}")
        lines.append("\t\t}")
    lines.append("\t\tadd_core_of = PER")
    lines.append("\t}")
    lines.append("")
    lines.append("\tprovinces={")
    lines.append("\t\t" + " ".join(str(p) for p in provinces))
    lines.append("\t}")
    lines.append("")
    lines.append("\tlocal_supplies=0.0 ")
    lines.append("}")
    return "\n".join(lines) + "\n"


def main():
    LOC_DIR.mkdir(parents=True, exist_ok=True)
    seen = {}
    for entry in STATES:
        for province in entry[11]:
            if province in seen:
                raise SystemExit(f"province {province} listed in states {seen[province]} and {entry[1]}")
            seen[province] = entry[1]
    print(f"{len(STATES)} states, {len(seen)} provinces, manpower {sum(e[4] for e in STATES):,}")

    for entry in STATES:
        (STATES_DIR / entry[0]).write_text(state_text(entry), encoding="utf-8", newline="\n")

    loc = ['l_english:']
    for entry in STATES:
        loc.append(f' STATE_{entry[1]}: "{entry[2]}"')
    (LOC_DIR / "zzz_persian_empire_states_l_english.yml").write_text(
        "\ufeff" + "\n".join(loc) + "\n", encoding="utf-8", newline="\n")
    print("written")


if __name__ == "__main__":
    main()
