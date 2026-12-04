"""Copy the vanilla bookmarks and make Iran the featured country.

For each vanilla bookmark the script:
  * sets default_country to PER, so Iran is pre-selected and centred;
  * removes `minor = yes` from Iran so it is shown with the major powers;
  * moves the Iran entry to the top of the country list.

Re-run after a game update:

    python tools/build_bookmarks.py
"""

import re

from build_states import ROOT
from check_mod import GAME

BOOKMARK_IDEAS = {
    "the_gathering_storm.txt": ["PER_anglo_iranian_oil_ns", "PER_pm_jam", "PER_majles_rubber_stamp"],
}


def find_block(text, start):
    depth = 0
    for index in range(text.index("{", start), len(text)):
        if text[index] == "{":
            depth += 1
        elif text[index] == "}":
            depth -= 1
            if depth == 0:
                return index + 1
    raise ValueError("unbalanced block")


def feature_iran(text):
    text = re.sub(r'default_country\s*=\s*"?\w+"?', 'default_country = "PER"', text, count=1)
    match = re.search(r'\n(\t\t)"?PER"?\s*=\s*\{', text)
    if not match:
        raise SystemExit("PER entry not found in bookmark")
    end = find_block(text, match.start())
    block = text[match.start():end]
    text = text[:match.start()] + text[end:]
    block = re.sub(r"\n\t\t\tminor\s*=\s*yes", "", block)
    block = block.replace("history = PER_GATHERING_STORM_DESC", "history = PER_EMPIRE_GATHERING_STORM_DESC")
    anchor = re.search(r"\n\t\t\"?[A-Z]{3}\"?\s*=\s*\{", text)
    return text[:anchor.start()] + block + text[anchor.start():]


def set_ideas(text, ideas):
    match = re.search(r'\n\t\tPER\s*=\s*\{', text)
    end = find_block(text, match.start())
    block = text[match.start():end]
    ideas_block = "ideas = {\n" + "".join(f"\t\t\t\t{idea}\n" for idea in ideas) + "\t\t\t}"
    block = re.sub(r"ideas\s*=\s*\{[^}]*\}", ideas_block, block, count=1)
    return text[:match.start()] + block + text[end:]


def main():
    out_dir = ROOT / "common" / "bookmarks"
    out_dir.mkdir(parents=True, exist_ok=True)
    for path in sorted((GAME / "common" / "bookmarks").glob("*.txt")):
        text = path.read_text(encoding="utf-8-sig")
        text = feature_iran(text)
        if path.name in BOOKMARK_IDEAS:
            text = set_ideas(text, BOOKMARK_IDEAS[path.name])
        (out_dir / path.name).write_text(text, encoding="utf-8", newline="\n")
        print(f"{path.name}: Iran featured")


if __name__ == "__main__":
    main()
