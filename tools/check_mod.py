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


def check_encoding():
    """Script files must be UTF-8 without BOM; localisation must have a BOM."""
    errors = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "docs" in path.parts:
            continue
        head = path.read_bytes()[:3]
        has_bom = head == b"\xef\xbb\xbf"
        relative = path.relative_to(ROOT)
        if path.suffix in (".txt", ".gfx", ".gui", ".mod") and has_bom:
            errors.append(f"BOM in script file (game cannot parse it): {relative}")
        if path.suffix == ".yml" and not has_bom:
            errors.append(f"localisation without BOM (game ignores it): {relative}")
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
    for path in mod_files("localisation/english/**/*.yml"):
        for line in read(path).splitlines():
            match = re.match(r'\s*([A-Za-z0-9_.]+):\d?\s*"', line)
            if match:
                keys.add(match.group(1))
    return keys


def check_loc():
    keys = loc_keys()
    errors = []
    seen = {}
    for path in mod_files("localisation/english/**/*.yml"):
        for line in read(path).splitlines():
            match = re.match(r'\s*([A-Za-z0-9_.]+):\d?\s*"', line)
            if match:
                key = match.group(1)
                if key in seen:
                    errors.append(f"duplicate loc key: {key} ({seen[key]}, {path.name})")
                seen[key] = path.name
    vanilla_keys = set()
    for path in game_files("localisation/english/*.yml"):
        for line in read(path).splitlines():
            match = re.match(r'\s*([A-Za-z0-9_.]+):\d?\s*"', line)
            if match:
                vanilla_keys.add(match.group(1))
    replaced = set()
    for path in mod_files("localisation/english/replace/*.yml"):
        replaced.update(re.findall(r'^\s*([A-Za-z0-9_.]+):\d?\s*"', read(path), re.MULTILINE))
    for key in sorted(set(seen) & vanilla_keys - replaced):
        errors.append(f"loc key collides with vanilla: {key} ({seen[key]})")
    for path in mod_files("common/decisions/categories/*.txt"):
        for ident in re.findall(r"^(PER_[A-Za-z0-9_]+)\s*=\s*\{", read(path), re.MULTILINE):
            if ident not in keys:
                errors.append(f"missing loc: {ident} ({path.name})")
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
    for path in (mod_files("common/ideas/*.txt") + mod_files("common/decisions/*.txt")
                 + mod_files("common/decisions/categories/*.txt") + mod_files("events/*.txt")
                 + mod_files("common/dynamic_modifiers/*.txt")):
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


DECISION_KEYS = {
    "icon", "cost", "fire_only_once", "days_re_enable", "days_remove", "available",
    "visible", "allowed", "complete_effect", "remove_effect", "cancel_trigger",
    "cancel_effect", "timeout_effect", "ai_will_do", "modifier", "targets",
    "target_trigger", "target_array", "on_map_mode", "custom_cost_trigger",
    "custom_cost_text", "state_target", "highlight_states", "selectable_mission",
    "is_good", "activation", "war_with_on_remove", "priority",
}


def check_decision_structure():
    errors = []
    categories = set()
    for base in (GAME, ROOT):
        for path in base.glob("common/decisions/categories/*.txt"):
            categories.update(re.findall(r"^([A-Za-z0-9_]+)\s*=\s*\{", read(path), re.MULTILINE))
    for path in mod_files("common/decisions/*.txt"):
        text = read(path)
        for name in re.findall(r"^([A-Za-z0-9_]+)\s*=\s*\{", text, re.MULTILINE):
            if name not in categories:
                errors.append(f"undeclared decision category: {name} ({path.name})")
        for key in re.findall(r"^\t\t([A-Za-z_]+)\s*=", text, re.MULTILINE):
            if key not in DECISION_KEYS:
                errors.append(f"invalid key in decision: {key} ({path.name})")
    return errors





def check_references():
    """Scripted effects/triggers used by the mod must be defined, and every
    news event must have its localisation."""
    errors = []
    effects = set()
    for path in mod_files("common/scripted_effects/*.txt") + game_files("common/scripted_effects/*.txt"):
        effects.update(re.findall(r"^([A-Za-z0-9_]+)\s*=\s*\{", read(path), re.MULTILINE))
    triggers = set()
    for path in mod_files("common/scripted_triggers/*.txt") + game_files("common/scripted_triggers/*.txt"):
        triggers.update(re.findall(r"^([A-Za-z0-9_]+)\s*=\s*\{", read(path), re.MULTILINE))
    scripts = (mod_files("common/**/*.txt") + mod_files("events/*.txt")
               + mod_files("history/countries/*.txt"))
    for path in scripts:
        text = read(path)
        for name in set(re.findall(r"\b(PER_[A-Za-z0-9_]+)\s*=\s*yes", text)):
            if name not in effects and name not in triggers:
                errors.append(f"undefined scripted effect/trigger: {name} ({path.name})")
        for event in set(re.findall(r"id\s*=\s*(PER_news\.\d+)", text)):
            if event + ".t" not in loc_keys():
                errors.append(f"missing news loc: {event} ({path.name})")
    return errors


def main():
    errors = (check_encoding() + check_braces() + duplicate_ids() + check_loc()
              + check_sprites() + check_characters() + check_decision_structure()
              + check_references())
    for error in errors:
        print(error)
    print(f"{len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
