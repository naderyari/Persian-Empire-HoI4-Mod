"""Generate the Iranian government systems: prime ministers, cabinet,
crown prince and abdication.

Emits ideas, decisions, scripted effects, portrait sprites and localisation
from the data tables below. Run from the mod root:

    python tools/build_government.py
"""

import struct
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "portraits"


def write_dds(path, image):
    image = image.convert("RGBA")
    width, height = image.size
    data = bytearray()
    for red, green, blue, alpha in image.getdata():
        data += bytes((blue, green, red, alpha))
    header = b"DDS " + struct.pack("<IIIIIII", 124, 0x1007, height, width, width * 4, 0, 0)
    header += b"\0" * 44
    header += struct.pack("<IIIIIIII", 32, 0x41, 0, 32,
                          0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000)
    header += struct.pack("<IIIII", 0x1000, 0, 0, 0, 0)
    path.write_bytes(header + bytes(data))


def rounded_alpha(image, radius):
    mask = Image.new("L", image.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, image.width - 1, image.height - 1],
                                           radius=radius, fill=255)
    image = image.convert("RGBA")
    image.putalpha(mask)
    return image


def make_portraits(token, source):
    image = Image.open(SRC / source).convert("RGB")
    width, height = image.size

    box = (int(width * 0.10), int(height * 0.02),
           int(width * 0.90), int(height * 0.02) + int(width * 0.80 / 0.743))
    box = (box[0], box[1], box[2], min(height, box[3]))
    large = rounded_alpha(image.crop(box).resize((156, 210), Image.LANCZOS), 8)
    write_dds(ROOT / "gfx" / "leaders" / "PER" / f"portrait_{token}.dds", large)

    side = int(width * 0.60)
    box = (int(width * 0.5 - side / 2), int(height * 0.02),
           int(width * 0.5 + side / 2), int(height * 0.02) + side)
    box = (box[0], box[1], box[2], min(height, box[3]))
    small = rounded_alpha(image.crop(box).resize((65, 67), Image.LANCZOS), 6)
    write_dds(ROOT / "gfx" / "interface" / "ideas" / f"portrait_{token}_small.dds", small)


def has_portrait(token):
    return (SRC / f"{token}.jpg").exists() or (SRC / f"{token}.png").exists()


def minister_picture(token):
    if has_portrait(token):
        return f"GFX_idea_PER_gov_{token}"
    return "GFX_idea_generic_political_advisor_arab_3"


# token, name, available from, cost, modifiers, description
PMS = [
    ("foroughi", "Mohammad Ali Foroughi", "1936.1.1", 75,
     {"research_speed_factor": 0.03, "political_power_factor": 0.05,
      "stability_factor": 0.02, "army_defence_factor": -0.02},
     "Mokhber ol-Saltaneh. Scholar, diplomat and three-time premier; author of much of the civil "
     "code and negotiator of the 1933 oil concession."),
    ("mostowfi", "Hassan Mostowfi", "1936.1.1", 75,
     {"consumer_goods_factor": -0.03, "political_power_factor": -0.03, "stability_factor": 0.03},
     "Mostowfi ol-Mamalek. Veteran statesman and fiscal conservative who balances the budget by "
     "cutting the court's reach."),
    ("hedayat", "Mehdi Qoli Hedayat", "1936.1.1", 75,
     {"production_speed_buildings_factor": 0.05, "stability_factor": 0.05,
      "research_speed_factor": -0.02},
     "The longest-serving premier of the Pahlavi era, an administrator who built the modern "
     "bureaucracy and the state monopolies."),
    ("jam", "Mahmoud Jam", "1936.1.1", 0,
     {"political_power_factor": 0.05, "stability_factor": 0.04, "war_support_factor": -0.05,
      "local_resources_factor": -0.02},
     "Modir ol-Molk. The incumbent: a cautious courtier who keeps the Majles quiet and the oil "
     "company content, at the price of a weak foreign policy."),
    ("matin_daftari", "Ahmad Matin-Daftari", "1939.11.1", 75,
     {"political_power_factor": 0.05, "research_speed_factor": 0.03, "stability_factor": -0.02},
     "A French-trained lawyer and Germanophile who replaces Jam as the war in Europe begins."),
    ("ali_mansur", "Ali Mansur", "1940.6.1", 75,
     {"political_power_factor": 0.05, "stability_factor": 0.03,
      "production_speed_buildings_factor": -0.02},
     "Mansur ol-Molk. A court insider who tries to keep Iran neutral as German and Allied pressure "
     "mounts."),
    ("soheili", "Ali Soheili", "1942.2.1", 75,
     {"political_power_factor": 0.03, "stability_factor": 0.02, "research_speed_factor": 0.01},
     "A career diplomat who manages the occupation powers and signs the Tripartite Treaty."),
    ("qavam", "Ahmad Qavam", "1942.8.1", 100,
     {"political_power_factor": 0.10, "stability_factor": -0.03, "consumer_goods_factor": 0.02},
     "Qavam ol-Saltaneh. The great negotiator: a master of coalition politics who can outmanoeuvre "
     "the Majles and the embassies, but who polarises the country."),
    ("saed", "Mohammad Saed", "1944.3.1", 75,
     {"stability_factor": 0.03, "political_power_factor": -0.02},
     "A cautious diplomat preferred by the Allies, who keeps Iran steady through the oil crisis."),
    ("bayat", "Morteza-Qoli Bayat", "1944.11.1", 75,
     {"consumer_goods_factor": -0.02, "research_speed_factor": -0.03, "stability_factor": 0.02},
     "A landowning politician who represents the old elite and the provinces."),
    ("hakimi", "Ebrahim Hakimi", "1945.4.1", 75,
     {"stability_factor": 0.03, "research_speed_factor": 0.02},
     "Hakim ol-Molk. A physician and elder statesman called in when cabinets collapse."),
    ("sadr", "Mohsen Sadr", "1945.6.1", 75,
     {"stability_factor": 0.02, "political_power_factor": -0.03},
     "Sadr ol-Ashraf. A judge and conservative politician with a narrow base in the Majles."),
    ("hazhir", "Abdolhossein Hazhir", "1948.6.1", 80,
     {"production_speed_buildings_factor": 0.05, "research_speed_factor": 0.03,
      "stability_factor": -0.03},
     "A technocrat of the new generation who pushes development plans and is hated by the "
     "nationalists for it."),
    ("razmara", "Ali Razmara", "1950.6.1", 100,
     {"army_attack_factor": 0.05, "army_defence_factor": 0.05, "war_support_factor": 0.05,
      "political_power_factor": -0.05},
     "A soldier-premier who puts the army and the oil agreement before parliament."),
    ("fahimi", "Khalil Fahimi", "1951.3.1", 50,
     {"political_power_factor": -0.10, "stability_factor": 0.02},
     "A caretaker premier holding the government together for a few days."),
    ("ala", "Hossein Ala", "1951.3.10", 75,
     {"political_power_factor": 0.03, "stability_factor": 0.02, "research_speed_factor": 0.01},
     "A court diplomat acceptable to the Shah and, for a time, to the nationalists."),
    ("mosaddegh", "Mohammad Mosaddegh", "1951.4.1", 100,
     {"war_support_factor": 0.10, "political_power_factor": 0.05, "stability_factor": -0.05,
      "industrial_capacity_factory": -0.02},
     "Leader of the National Front: nationalise the oil industry, rule with the street, and break "
     "with Britain."),
    ("zahedi", "Fazlollah Zahedi", "1953.8.1", 100,
     {"stability_factor": 0.05, "army_attack_factor": 0.03, "political_power_factor": -0.05,
      "research_speed_factor": -0.03},
     "The strongman who restores order after the coup and settles with the oil consortium."),
]

# ministry key, title, icon, [token, name, from, cost, modifiers, description]
MINISTRIES = [
    ("court", "Court Minister", "GFX_decision_generic_political_address", [
        ("ala", "Hossein Ala", "1936.1.1", 50,
         {"political_power_factor": 0.03, "stability_factor": 0.02},
         "A polished diplomat who manages the Shah's household and foreign guests."),
        ("jam", "Mahmoud Jam", "1939.1.1", 50,
         {"stability_factor": 0.03, "political_power_factor": 0.02},
         "The former premier returns to court as minister of the royal household."),
        ("alam", "Asadollah Alam", "1953.1.1", 60,
         {"political_power_factor": 0.05, "stability_factor": 0.03},
         "A young landowner from Birjand and a favourite of the Shah."),
    ]),
    ("foreign", "Foreign Minister", "GFX_decision_generic_political_discourse", [
        ("kazemi", "Bagher Kazemi", "1936.1.1", 50,
         {"political_power_factor": 0.03, "stability_factor": 0.01},
         "A veteran diplomat who keeps the embassies informed and the Majles in the dark."),
        ("rais", "Mohsen Rais", "1938.1.1", 50,
         {"political_power_factor": 0.04},
         "A career foreign-service officer who favours close ties with Germany and Turkey."),
        ("soheili", "Ali Soheili", "1942.1.1", 60,
         {"political_power_factor": 0.04, "stability_factor": 0.02},
         "The diplomat who negotiates with the occupying powers."),
    ]),
    ("interior", "Minister of the Interior", "GFX_decision_generic_political_address", [
        ("jam", "Mahmoud Jam", "1936.1.1", 50,
         {"stability_factor": 0.04, "political_power_factor": -0.02},
         "A firm hand on the provinces and the gendarmerie."),
        ("forouhar", "Abolqasem Forouhar", "1937.1.1", 50,
         {"stability_factor": 0.03, "production_speed_buildings_factor": 0.02},
         "An administrator who reorganises the provincial governorships."),
        ("hazhir", "Abdolhossein Hazhir", "1943.1.1", 60,
         {"stability_factor": 0.02, "political_power_factor": 0.02},
         "A technocrat who uses the ministry to push development plans."),
    ]),
    ("finance", "Minister of Finance", "GFX_decision_generic_industry", [
        ("davar", "Ali Akbar Davar", "1936.1.1", 60,
         {"production_speed_buildings_factor": 0.06, "research_speed_factor": 0.03,
          "stability_factor": -0.03},
         "The iron-willed moderniser who built the civil code, the National Bank and the railway "
         "finances; hated by the landlords."),
        ("badr", "Mahmoud Badr", "1937.3.1", 50,
         {"production_speed_buildings_factor": 0.03, "political_power_factor": 0.02},
         "A career treasury official who continues Davar's budgets."),
        ("forouhar", "Abolqasem Forouhar", "1942.1.1", 50,
         {"political_power_factor": 0.04, "consumer_goods_factor": -0.02},
         "A pragmatic financier who keeps the currency stable under occupation."),
    ]),
    ("war", "Minister of War", "GFX_decision_generic_political_rally", [
        ("amir_ahmadi", "Ahmad Amir-Ahmadi", "1936.1.1", 50,
         {"army_defence_factor": 0.03, "war_support_factor": 0.03},
         "A senior general trusted by the Shah to keep the army loyal."),
        ("afkhami", "Abdolreza Afkhami", "1938.1.1", 50,
         {"army_attack_factor": 0.03, "army_defence_factor": 0.02},
         "A staff officer who modernises the infantry."),
        ("razmara", "Ali Razmara", "1943.1.1", 60,
         {"army_attack_factor": 0.05, "army_defence_factor": 0.05,
          "political_power_factor": -0.03},
         "The ambitious chief of staff who turns the army into a political actor."),
    ]),
    ("justice", "Minister of Justice", "GFX_decision_generic_political_discourse", [
        ("sadr", "Mohsen Sadr", "1936.1.1", 50,
         {"stability_factor": 0.03},
         "A senior judge who enforces the new civil code."),
        ("matin_daftari", "Ahmad Matin-Daftari", "1937.1.1", 50,
         {"political_power_factor": 0.03, "research_speed_factor": 0.02},
         "A lawyer-politician who uses the courts against the old elite."),
    ]),
    ("education", "Minister of Education", "GFX_decision_generic_research", [
        ("hekmat", "Ali-Asghar Hekmat", "1936.1.1", 50,
         {"research_speed_factor": 0.04, "stability_factor": 0.01},
         "The minister who founded the University of Tehran and expanded primary schools."),
        ("sadiq", "Isa Sadiq", "1941.1.1", 50,
         {"research_speed_factor": 0.03, "political_power_factor": 0.02},
         "An educator who spreads literacy and teacher training."),
    ]),
    ("public_works", "Minister of Public Works", "GFX_decision_generic_construction", [
        ("buzarjomehri", "Karim Buzarjomehri", "1936.1.1", 50,
         {"production_speed_buildings_factor": 0.05},
         "The mayor of Tehran and the Shah's favourite builder of roads and factories."),
        ("foroughi", "Mohammad Ali Foroughi", "1938.1.1", 50,
         {"production_speed_buildings_factor": 0.03, "research_speed_factor": 0.02},
         "The elder statesman oversees completion of the Trans-Iranian Railway."),
    ]),
]

# token, name, idea, picture, modifiers, description
PRINCES = [
    ("mohammad_reza", "Mohammad Reza Pahlavi", "PER_crown_prince_mohammad_reza",
     "GFX_idea_PER_gov_mohammad_reza",
     {"political_power_factor": 0.05, "stability_factor": 0.02, "research_speed_factor": 0.02},
     "The 16-year-old heir, educated in Switzerland and groomed for a modern Iran."),
    ("ali_reza", "Ali Reza Pahlavi", "PER_crown_prince_ali_reza",
     "GFX_idea_PER_shahbaz",
     {"stability_factor": 0.03, "army_defence_factor": 0.02, "research_speed_factor": -0.01},
     "The second son, raised as a soldier and favoured by the conservative court."),
    ("gholam_reza", "Gholam Reza Pahlavi", "PER_crown_prince_gholam_reza",
     "GFX_idea_PER_shahbaz",
     {"political_power_factor": 0.02, "war_support_factor": 0.02, "stability_factor": -0.02},
     "A young and popular prince with little political experience."),
]

POLICY_ICONS = {
    "university": "GFX_idea_PER_adult_literacy_idea",
    "saadabad": "GFX_idea_PER_saadabad_pact",
    "railway": "GFX_idea_PER_feat_of_engineering_idea",
    "german_trade": "GFX_idea_generic_license_production",
    "soviet_oil": "GFX_idea_generic_deal_with_the_devil",
    "aioc": "GFX_idea_generic_conference",
    "army": "GFX_idea_generic_acquire_tanks",
    "nationalize": "GFX_idea_PER_iranian_oil_company",
    "consortium": "GFX_idea_generic_foreign_capital",
}

# token, owner pm, from, cost, idea, modifiers, title
POLICIES = [
    ("university", "foroughi", "1936.2.1", 50, "PER_policy_university_endowment",
     {"research_speed_factor": 0.04, "political_power_factor": 0.02},
     "Endow the University of Tehran"),
    ("saadabad", "jam", "1937.7.8", 60, "PER_policy_saadabad_pact",
     {"stability_factor": 0.03, "political_power_factor": 0.03},
     "Sign the Saadabad Pact"),
    ("railway", "jam", "1938.5.1", 60, "PER_policy_trans_iranian_railway",
     {"production_speed_buildings_factor": 0.05, "local_resources_factor": 0.03},
     "Complete the Trans-Iranian Railway"),
    ("german_trade", "matin_daftari", "1939.12.1", 60, "PER_policy_german_trade",
     {"research_speed_factor": 0.03, "industrial_capacity_factory": 0.03},
     "Expand the German Trade Mission"),
    ("soviet_oil", "qavam", "1946.3.1", 80, "PER_policy_soviet_oil",
     {"political_power_factor": 0.05, "industrial_capacity_factory": 0.04,
      "stability_factor": -0.05},
     "Grant the Soviet Oil Concession"),
    ("aioc", "qavam", "1946.10.1", 60, "PER_policy_aioc_negotiation",
     {"political_power_factor": 0.03, "local_resources_factor": 0.05},
     "Renegotiate the Anglo-Iranian Concession"),
    ("army", "razmara", "1950.7.1", 60, "PER_policy_army_modernization",
     {"army_attack_factor": 0.05, "army_defence_factor": 0.05, "research_speed_factor": 0.02},
     "Modernise the Army"),
    ("nationalize", "mosaddegh", "1951.4.20", 80, "PER_policy_nationalize_oil",
     {"political_power_factor": 0.08, "local_resources_factor": 0.10, "stability_factor": -0.08},
     "Nationalise the Oil Industry"),
    ("consortium", "zahedi", "1954.8.1", 60, "PER_policy_oil_consortium",
     {"local_resources_factor": 0.05, "political_power_factor": 0.05, "stability_factor": 0.03},
     "Settle with the Oil Consortium"),
]


def modifier_block(mods, indent="\t\t\t"):
    lines = [f"{indent}modifier = {{"]
    for key, value in mods.items():
        lines.append(f"{indent}\t{key} = {value}")
    lines.append(f"{indent}}}")
    return "\n".join(lines)


def idea_block(idea, picture, mods):
    return "\n".join([
        f"\t\t{idea} = {{",
        "\t\t\tallowed = {",
        "\t\t\t\toriginal_tag = PER",
        "\t\t\t}",
        "",
        "\t\t\tallowed_civil_war = {",
        "\t\t\t\talways = yes",
        "\t\t\t}",
        "",
        f"\t\t\tpicture = {picture}",
        "",
        "\t\t\tremoval_cost = -1",
        "",
        modifier_block(mods),
        "\t\t}",
        "",
    ])


def emit_ideas():
    out = ["ideas = {", "", "\tcountry = {", ""]
    for token, name, start, cost, mods, desc in PMS:
        out.append(idea_block(f"PER_pm_{token}", f"GFX_idea_PER_gov_{token}", mods))
    for ministry, title, icon, candidates in MINISTRIES:
        for token, name, start, cost, mods, desc in candidates:
            out.append(idea_block(f"PER_min_{ministry}_{token}",
                                  minister_picture(token), mods))
    for token, name, idea, picture, mods, desc in PRINCES:
        out.append(idea_block(idea, picture, mods))
    for token, owner, date, cost, idea, mods, title in POLICIES:
        out.append(idea_block(idea, POLICY_ICONS[token], mods))
    out.append(idea_block("PER_abdication_crisis",
                          "GFX_idea_generic_king_handled",
                          {"stability_factor": -0.10, "political_power_factor": -0.10}))
    out += ["\t}", "}", ""]
    return "\n".join(out)


def clear_effect(name, tokens):
    return "\n".join([f"{name} = {{"] + [f"\tremove_ideas = {t}" for t in tokens] + ["}"])


def emit_scripted_effects():
    blocks = [clear_effect("PER_clear_pm", [f"PER_pm_{p[0]}" for p in PMS])]
    for ministry, title, icon, candidates in MINISTRIES:
        blocks.append(clear_effect(f"PER_clear_cabinet_{ministry}",
                                   [f"PER_min_{ministry}_{c[0]}" for c in candidates]))
    blocks.append(clear_effect("PER_clear_crown_prince", [p[2] for p in PRINCES]))
    return "\n\n".join(blocks) + "\n"


def decision(ident, icon, cost, available, effect, tooltip=None, visible=None,
             once=True, cooldown=None):
    lines = [f"\t{ident} = {{", f"\t\ticon = {icon}", f"\t\tcost = {cost}"]
    if once:
        lines.append("\t\tfire_only_once = yes")
    if cooldown:
        lines.append(f"\t\tdays_re_enable = {cooldown}")
    if visible:
        lines += ["", "\t\tvisible = {"] + [f"\t\t\t{line}" for line in visible] + ["\t\t}"]
    lines += ["", "\t\tavailable = {"]
    lines += [f"\t\t\t{line}" for line in available]
    lines += ["\t\t}", "", "\t\tcomplete_effect = {"]
    lines += [f"\t\t\t{line}" for line in effect]
    if tooltip:
        lines += [f"\t\t\tcustom_effect_tooltip = {tooltip}"]
    lines += ["\t\t}"]
    lines += ["", "\t\tai_will_do = {", "\t\t\tfactor = 1", "\t\t}", "\t}"]
    return "\n".join(lines)


def category(ident, picture, decisions):
    """Decisions grouped under a category declared in
    common/decisions/categories/PER_persian_empire_categories.txt."""
    return "\n".join([f"{ident} = {{", ""] + decisions + ["}", ""])


def era(start):
    """Hide people from the menu until a year before they historically rose."""
    year, month, day = (int(x) for x in start.split("."))
    return f"date > {year - 1}.{month}.{day}" if year > 1936 else "always = yes"


def emit_decisions():
    pm_decisions = []
    for token, name, start, cost, mods, desc in PMS:
        pm_decisions.append(decision(
            f"PER_appoint_pm_{token}", "GFX_decision_generic_political_address", cost,
            [f"date > {start}", "NOT = { has_country_flag = PER_cabinet_reshuffle_cooldown }"],
            ["PER_clear_pm = yes", f"add_ideas = PER_pm_{token}",
             "set_country_flag = { flag = PER_cabinet_reshuffle_cooldown days = 180 value = 1 }"],
            visible=[era(start), f"NOT = {{ has_idea = PER_pm_{token} }}"], once=False))

    cabinet_decisions = []
    for ministry, title, icon, candidates in MINISTRIES:
        for token, name, start, cost, mods, desc in candidates:
            cabinet_decisions.append(decision(
                f"PER_appoint_{ministry}_{token}", icon, cost,
                [f"date > {start}"],
                [f"PER_clear_cabinet_{ministry} = yes",
                 f"add_ideas = PER_min_{ministry}_{token}"],
                visible=[era(start), f"NOT = {{ has_idea = PER_min_{ministry}_{token} }}"],
                once=False, cooldown=90))

    monarchy = []
    for token, name, idea, picture, mods, desc in PRINCES:
        monarchy.append(decision(
            f"PER_designate_crown_prince_{token}", "GFX_decision_generic_political_address", 50,
            ["has_stability > 0.3"],
            ["PER_clear_crown_prince = yes", f"add_ideas = {idea}", "add_stability = -0.03"],
            visible=["NOT = { has_country_flag = PER_reza_abdicated }", f"NOT = {{ has_idea = {idea} }}"],
            once=False, cooldown=365))
    monarchy.append(decision(
        "PER_amend_article_37", "GFX_decision_generic_political_discourse", 50,
        ["date > 1938.11.1"],
        ["set_country_flag = PER_article_37_amended", "add_political_power = 20",
         "add_stability = 0.02"],
        visible=["date > 1938.1.1", "has_idea = PER_crown_prince_mohammad_reza"]))
    monarchy.append(decision(
        "PER_royal_marriage_fawzia", "GFX_decision_generic_political_address", 50,
        ["date > 1939.3.1", "has_country_flag = PER_article_37_amended"],
        ["set_country_flag = PER_fawzia_married", "add_stability = 0.03",
         "add_political_power = 25", "PER_fire_news_6 = yes"],
        visible=["has_country_flag = PER_article_37_amended"]))
    monarchy.append(decision(
        "PER_abdicate_reza_shah", "GFX_decision_generic_political_rally", 150,
        ["date > 1936.6.1",
         "has_stability > 0.4",
         "has_idea = PER_crown_prince_mohammad_reza"],
        ["set_country_flag = PER_reza_abdicated",
         "PER_clear_crown_prince = yes",
         "retire_country_leader = yes",
         "promote_character = { character = PER_mohammed_reza_pahlavi ideology = despotism }",
         "add_timed_idea = { idea = PER_abdication_crisis days = 180 }",
         "PER_fire_news_20 = yes"],
        tooltip="PER_abdicate_reza_shah_tt",
        visible=["NOT = { has_country_flag = PER_reza_abdicated }"]))

    policies = []
    for token, owner, date, cost, idea, mods, title in POLICIES:
        effect = [f"add_ideas = {idea}"]
        news = {"saadabad": 3, "railway": 5}
        if token in news:
            effect.append(f"PER_fire_news_{news[token]} = yes")
        if token == "nationalize":
            effect += ["remove_ideas = PER_anglo_iranian_oil_ns",
                       "413 = { add_resource = { type = oil amount = 10 } }",
                       "PER_fire_news_22 = yes"]
        policies.append(decision(
            f"PER_enact_{token}", "GFX_decision_generic_political_discourse", cost,
            [f"date > {date}"], effect,
            visible=[f"has_idea = PER_pm_{owner}"]))

    return "\n".join([
        category("PER_government_category", "", policies + pm_decisions),
        category("PER_cabinet_category", "", cabinet_decisions),
        category("PER_crown_category", "", monarchy),
    ])


def emit_gfx():
    lines = ["spriteTypes = {", ""]
    tokens = {p[0] for p in PMS}
    tokens |= {c[0] for m in MINISTRIES for c in m[3]}
    tokens.add("mohammad_reza")
    tokens = {t for t in tokens if has_portrait(t)}
    for token in sorted(tokens):
        lines += [
            " spriteType = {",
            f'  name = "GFX_portrait_PER_gov_{token}"',
            f'  texturefile = "gfx/leaders/PER/portrait_PER_gov_{token}.dds"',
            " }",
            "",
            " spriteType = {",
            f'  name = "GFX_portrait_PER_gov_{token}_small"',
            f'  texturefile = "gfx/interface/ideas/portrait_PER_gov_{token}_small.dds"',
            " }",
            "",
            " spriteType = {",
            f'  name = "GFX_idea_PER_gov_{token}"',
            f'  texturefile = "gfx/interface/ideas/portrait_PER_gov_{token}_small.dds"',
            " }",
            "",
        ]
    lines += ["}", ""]
    return "\n".join(lines)


PM_NAMES = {p[0]: p[1] for p in PMS}


def emit_loc():
    lines = ["\ufeffl_english:", ""]
    lines.append("")
    for token, name, start, cost, mods, desc in PMS:
        lines += [f' PER_pm_{token}: "{name}"', f' PER_pm_{token}_desc: "{desc}"',
                  f' PER_appoint_pm_{token}: "Appoint {name}"',
                  f' PER_appoint_pm_{token}_desc: "Dismiss the cabinet and ask {name} to form a government."']
    lines.append("")
    for ministry, title, icon, candidates in MINISTRIES:
        for token, name, start, cost, mods, desc in candidates:
            lines += [f' PER_min_{ministry}_{token}: "{name}, {title}"',
                      f' PER_min_{ministry}_{token}_desc: "{desc}"',
                      f' PER_appoint_{ministry}_{token}: "Appoint {name} as {title}"',
                      f' PER_appoint_{ministry}_{token}_desc: "Appoint {name} as {title}."']
    lines.append("")
    for token, name, idea, picture, mods, desc in PRINCES:
        lines += [f' {idea}: "Crown Prince {name}"', f' {idea}_desc: "{desc}"',
                  f' PER_designate_crown_prince_{token}: "Designate {name} as Crown Prince"',
                  f' PER_designate_crown_prince_{token}_desc: "Issue a decree naming {name} heir to the throne."']
    lines += [
        ' PER_amend_article_37: "Amend Article 37"',
        ' PER_amend_article_37_desc: "Allow the crown prince to marry a foreign princess."',
        ' PER_royal_marriage_fawzia: "The Royal Marriage"',
        ' PER_royal_marriage_fawzia_desc: "Arrange the marriage of the crown prince to Princess Fawzia of Egypt."',
        "",
        ' PER_abdicate_reza_shah: "Abdicate in Favour of the Crown Prince"',
        ' PER_abdicate_reza_shah_desc: "Reza Shah steps down and Mohammad Reza ascends the Peacock Throne."',
        ' PER_abdicate_reza_shah_tt: "§RReza Shah abdicates§!; Mohammad Reza becomes Shah. §Y-10%§! stability for 180 days"',
        ' PER_abdication_crisis: "Abdication Crisis"',
        ' PER_abdication_crisis_desc: "The abdication has shaken the court and the army; the young Shah must prove himself."',
        "",
    ]
    for token, owner, date, cost, idea, mods, title in POLICIES:
        lines += [f' {idea}: "{title}"', f' {idea}_desc: "{title}."',
                  f' PER_enact_{token}: "{title}"',
                  f' PER_enact_{token}_desc: "A policy available to the cabinet of {PM_NAMES[owner]}."']
    return "\n".join(lines) + "\n"


def main():
    for directory in ("common/ideas", "common/decisions", "common/scripted_effects",
                      "interface", "localisation/english", "gfx/leaders/PER",
                      "gfx/interface/ideas"):
        (ROOT / directory).mkdir(parents=True, exist_ok=True)
    (ROOT / "common" / "ideas" / "PER_government_ideas.txt").write_text(
        emit_ideas(), encoding="utf-8", newline="\n")
    (ROOT / "common" / "decisions" / "PER_government.txt").write_text(
        emit_decisions(), encoding="utf-8", newline="\n")
    (ROOT / "common" / "scripted_effects" / "PER_government_effects.txt").write_text(
        emit_scripted_effects(), encoding="utf-8", newline="\n")
    (ROOT / "interface" / "PER_portraits.gfx").write_text(
        emit_gfx(), encoding="utf-8", newline="\n")
    (ROOT / "localisation" / "english" / "zzz_persian_empire_government_l_english.yml").write_text(
        emit_loc(), encoding="utf-8", newline="\n")

    tokens = {p[0] for p in PMS} | {c[0] for m in MINISTRIES for c in m[3]}
    for token in tokens:
        if not has_portrait(token):
            continue
        source = SRC / f"{token}.jpg"
        if not source.exists():
            source = SRC / f"{token}.png"
        make_portraits(f"PER_gov_{token}", source.name)
    make_portraits("PER_gov_mohammad_reza", "mohammad_reza.jpg")
    print("government files written")


if __name__ == "__main__":
    main()
