"""Convert commander photos in tools/portraits/cmd_*.jpg into game DDS
portraits and write interface/PER_commanders.gfx.

    python tools/build_commanders.py
"""

from pathlib import Path

from build_government import ROOT, SRC, make_portraits


def main():
    tokens = sorted(p.stem[len("cmd_"):] for p in SRC.glob("cmd_*.jpg"))
    lines = ["spriteTypes = {", ""]
    for token in tokens:
        make_portraits(f"PER_cmd_{token}", f"cmd_{token}.jpg")
        lines += [
            " spriteType = {",
            f'  name = "GFX_portrait_PER_cmd_{token}"',
            f'  texturefile = "gfx/leaders/PER/portrait_PER_cmd_{token}.dds"',
            " }",
            "",
            " spriteType = {",
            f'  name = "GFX_portrait_PER_cmd_{token}_small"',
            f'  texturefile = "gfx/interface/ideas/portrait_PER_cmd_{token}_small.dds"',
            " }",
            "",
        ]
    lines += ["}", ""]
    (ROOT / "interface" / "PER_commanders.gfx").write_text(
        "\n".join(lines), encoding="utf-8-sig", newline="\n")
    print(f"{len(tokens)} commander portraits written")


if __name__ == "__main__":
    main()
