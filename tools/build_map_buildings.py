"""Write map/buildings.txt with the building positions of the Iranian
states re-assigned to the 1936 state layout.

map/buildings.txt places every building model (factories, ports, forts...)
by state id. After splitting the vanilla states, many positions sit in
provinces that now belong to a different state, which the game rejects
("location is not within specified state ... BUILDING IGNORED") and, for
ports, warns may crash the game. This script looks up the province under
each position and re-tags the line with the province's new state.

    python tools/build_map_buildings.py
"""

from PIL import Image

from build_states import ROOT, STATES
from check_mod import GAME

STATE_LEVEL_TYPES = (
    "arms_factory", "industrial_complex", "air_base", "anti_air_building",
    "supply_node", "bunker", "synthetic_refinery", "fuel_silo", "radar_station",
    "rocket_site_spawn", "nuclear_reactor_spawn", "stronghold_network",
    "special_project_facility_spawn",
)


def province_lookup():
    Image.MAX_IMAGE_PIXELS = None
    image = Image.open(GAME / "map" / "provinces.bmp").convert("RGB")
    colours = {}
    for line in (GAME / "map" / "definition.csv").read_text(encoding="latin-1").splitlines():
        parts = line.split(";")
        if len(parts) > 4 and parts[0].isdigit():
            colours[(int(parts[1]), int(parts[2]), int(parts[3]))] = int(parts[0])
    pixels = image.load()
    height = image.height

    def lookup(x, z):
        return colours.get(pixels[int(x), height - 1 - int(z)])

    def centre(province):
        xs = zs = count = 0
        for y in range(int(height * 0.25), int(height * 0.55)):
            for x in range(int(image.width * 0.6), int(image.width * 0.7)):
                if colours.get(pixels[x, y]) == province:
                    xs += x
                    zs += height - 1 - y
                    count += 1
        return xs / count, zs / count

    return lookup, centre


def main():
    province_state = {p: entry[1] for entry in STATES for p in entry[11]}
    our_states = {str(entry[1]) for entry in STATES}
    lookup, centre = province_lookup()

    source = (GAME / "map" / "buildings.txt").read_text(encoding="utf-8-sig")
    output = []
    moved = dropped = 0
    for line in source.splitlines():
        parts = line.split(";")
        if len(parts) == 7 and parts[0] in our_states:
            province = lookup(float(parts[2]), float(parts[4]))
            state = province_state.get(province)
            if state is None:
                dropped += 1
                continue
            if str(state) != parts[0]:
                parts[0] = str(state)
                moved += 1
            line = ";".join(parts)
        output.append(line)

    present = {(line.split(";")[0], line.split(";")[1]) for line in output if line.count(";") == 6}
    templates = {}
    for line in output:
        parts = line.split(";")
        if len(parts) == 7 and parts[0] in our_states:
            templates.setdefault(parts[1], parts)
    added = 0
    for entry in STATES:
        state = str(entry[1])
        capital = entry[10][0][0] if entry[10] else entry[11][0]
        cx, cz = centre(capital)
        for kind in STATE_LEVEL_TYPES:
            if (state, kind) in present or kind not in templates:
                continue
            template = templates[kind]
            output.append(";".join([state, kind, f"{cx:.2f}", template[3], f"{cz:.2f}", template[5], "0"]))
            added += 1

    (ROOT / "map").mkdir(exist_ok=True)
    (ROOT / "map" / "buildings.txt").write_text("\n".join(output), encoding="utf-8", newline="\n")
    print(f"{moved} building positions re-assigned, {dropped} dropped, {added} added")


if __name__ == "__main__":
    main()
