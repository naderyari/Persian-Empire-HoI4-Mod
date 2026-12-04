"""Static checks for the mod against the installed game.

Verifies brace balance, duplicate identifiers against vanilla, missing
localisation keys and missing sprite references.

    python tools/check_mod.py
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = Path(r"C:\Games\Hearts of Iron IV")


def read(path):
    return path.read_text(encoding="utf-8-sig", errors="ignore")


def mod_files(pattern):
    return list(ROOT.glob(pattern))


def game_files(pattern):
    return list(GAME.glob(pattern))


def check_braces():
    errors = []
    for path in [p for p in ROOT.rglob("*.txt") if p.is_file()]:
        text = read(path)
        if text.count("{") != text.count("}"):
            errors.append(f"unbalanced braces: {path.relative_to(ROOT)}")
    return errors


def collect_ids(paths, block_pattern):
    ids = {}
    for path in paths:
        text = read(path)
        for match in re.finditer(block_pattern, text, re.MULTILINE):
            ids.setdefault(match.group(1), []).append(path.name)
    return ids


def duplicate_ids():
    errors = []
    idea_pattern = r"^\t\t([A-Za-z0-9_]+)\s*=\s*\{"
    decision_pattern = r"^\t([A-Za-z0-9_]+)\s*=\s*\{"
    ours_ideas = collect_ids(mod_files("common/ideas/*.txt"), idea_pattern)
    ours_decisions = collect_ids(mod_files("common/decisions/*.txt"), decision_pattern)
    vanilla_ideas = collect_ids(game_files("common/ideas/*.txt"), idea_pattern)
    vanilla_decisions = collect_ids(game_files("common/decisions/*.txt"), decision_pattern)
    for key, files in ours_ideas.items():
        if len(files) > 1:
            errors.append(f"duplicate idea in mod: {key} ({files})")
        if key in vanilla_ideas:
            errors.append(f"idea overrides vanilla: {key}")
    for key, files in ours_decisions.items():
        if key in vanilla_decisions:
            errors.append(f"decision category overrides vanilla: {key}")
    return errors


def loc_keys():
    keys = set()
    for path in mod_files("localisation/english/*.yml"):
        for line in read(path).splitlines():
            match = re.match(r'\s*([A-Za-z0-9_.]+):\d?\s*"', line)
            if match:
                keys.add(match.group(1))
    return keys


def check_loc():
    keys = loc_keys()
    errors = []
    for path in mod_files("common/ideas/*.txt") + mod_files("common/decisions/*.txt"):
        text = read(path)
        for ident in re.findall(r"^\t\t(PER_[A-Za-z0-9_]+)\s*=\s*\{", text, re.MULTILINE):
            if ident not in keys:
                errors.append(f"missing loc: {ident} ({path.name})")
        for ident in re.findall(r"^\t(PER_[A-Za-z0-9_]+)\s*=\s*\{", text, re.MULTILINE):
            if ident not in keys:
                errors.append(f"missing loc: {ident} ({path.name})")
    return errors


def check_sprites():
    sprites = set()
    for base in (GAME, ROOT):
        for path in list(base.glob("interface/**/*.gfx")) + list(base.glob("dlc/**/interface/*.gfx")):
            sprites.update(re.findall(r'name\s*=\s*"([^"]+)"', read(path)))
    errors = []
    for path in mod_files("common/ideas/*.txt") + mod_files("common/decisions/*.txt"):
        for sprite in re.findall(r"(?:picture|icon)\s*=\s*(GFX_[A-Za-z0-9_]+)", read(path)):
            if sprite not in sprites:
                errors.append(f"missing sprite: {sprite} ({path.name})")
    for path in mod_files("common/ideas/*.txt"):
        for picture in re.findall(r"picture\s*=\s*([A-Za-z][A-Za-z0-9_]+)", read(path)):
            if not picture.startswith("GFX_") and f"GFX_idea_{picture}" not in sprites:
                errors.append(f"missing idea picture: GFX_idea_{picture} ({path.name})")
    for path in mod_files("common/characters/*.txt"):
        for sprite in re.findall(r"(?:large|small)\s*=\s*(GFX_[A-Za-z0-9_]+)", read(path)):
            if sprite not in sprites:
                errors.append(f"missing portrait: {sprite} ({path.name})")
    return errors


def check_characters():
    errors = []
    ours = set()
    for path in mod_files("common/characters/*.txt"):
        ours.update(re.findall(r"^\t(PER_[A-Za-z0-9_]+)\s*=\s*\{", read(path), re.MULTILINE))
    vanilla = set()
    for path in game_files("common/characters/*.txt"):
        vanilla.update(re.findall(r"^\t([A-Za-z0-9_]+)\s*=\s*\{", read(path), re.MULTILINE))
    for name in ours & vanilla:
        errors.append(f"character overrides vanilla: {name}")
    keys = loc_keys()
    for name in ours - keys:
        errors.append(f"missing character loc: {name}")
    history = read(ROOT / "history" / "countries" / "PER - Persia.txt")
    for name in re.findall(r"recruit_character\s*=\s*(PER_[A-Za-z0-9_]+)", history):
        if name not in ours and name not in vanilla:
            errors.append(f"recruit of unknown character: {name}")
    ideas = set()
    for path in mod_files("common/ideas/*.txt") + game_files("common/ideas/*.txt"):
        ideas.update(re.findall(r"^\t\t([A-Za-z0-9_]+)\s*=\s*\{", read(path), re.MULTILINE))
    for name in re.findall(r"add_ideas\s*=\s*(PER_[A-Za-z0-9_]+)", history):
        if name not in ideas:
            errors.append(f"history adds unknown idea: {name}")
    return errors


def main():
    errors = (check_braces() + duplicate_ids() + check_loc() + check_sprites()
              + check_characters())
    for error in errors:
        print(error)
    print(f"{len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
