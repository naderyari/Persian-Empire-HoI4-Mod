"""Decision categories of the Persian Empire mod, in the order they appear
in the decisions tab (higher priority first).

    python tools/build_categories.py
"""

from build_states import ROOT

# key, icon, picture, priority, name, description
CATEGORIES = [
    ("PER_crown_category", "GFX_decision_category_generic_monarchism",
     "GFX_decision_cat_picture_NOR_monarchism", 100,
     "The Peacock Throne",
     "The Shah reigns and rules. Under the Supplementary Fundamental Law the crown passes to the "
     "eldest son of Iranian mother, and the heir must be confirmed before the Majles."),
    ("PER_government_category", "GFX_decision_category_generic_political_actions",
     "GFX_decision_cat_picture_chi_political_support", 95,
     "Government of [PER.GetName]",
     "The Prime Minister is appointed by the Shah and must win a vote of confidence in the Majles. "
     "Each premier can carry out his own programme. A new premier can be appointed once every six months."),
    ("PER_cabinet_category", "GFX_decision_category_generic_political_actions",
     "GFX_decision_cat_picture_JAP_imperial_influence_diet", 90,
     "The Council of Ministers",
     "Ministers answer to the Prime Minister and to the Majles. Each ministry can be given a new "
     "minister once every three months."),
    ("PER_majles_category", "GFX_decision_category_generic_democracy",
     "GFX_decision_cat_picture_1936_election", 85,
     "", ""),
    ("PER_armed_forces_category", "GFX_decision_category_army_reform",
     "GFX_decision_cat_picture_reforming_our_armed_forces", 80,
     "Imperial Armed Forces",
     "The army, the air force and the navy created by Reza Shah. Projects appear as their time comes."),
    ("PER_economy_category", "GFX_decision_category_generic_industry",
     "GFX_decision_cat_picture_seize_gold_reserves", 75,
     "Oil, Mines and Administration",
     "Develop the oil fields of Khuzestan, open the mines of the plateau and reform the "
     "administration of the provinces. New projects become available as technology improves."),
]


def main():
    out = []
    loc = ["\ufeffl_english:", ""]
    for key, icon, picture, priority, name, desc in CATEGORIES:
        out += [f"{key} = {{",
                f"\ticon = {icon}",
                f"\tpicture = {picture}",
                f"\tpriority = {priority}",
                "\tvisible_when_empty = no",
                "\tallowed = {",
                "\t\toriginal_tag = PER",
                "\t}",
                "}",
                ""]
        if name:
            loc += [f' {key}: "{name}"', f' {key}_desc: "{desc}"', ""]
    path = ROOT / "common" / "decisions" / "categories" / "PER_persian_empire_categories.txt"
    path.write_text("\n".join(out), encoding="utf-8", newline="\n")
    (ROOT / "localisation" / "english" / "zzz_persian_empire_categories_l_english.yml").write_text(
        "\n".join(loc) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(CATEGORIES)} categories written")


if __name__ == "__main__":
    main()
