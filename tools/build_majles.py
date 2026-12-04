"""Generate the Majles (National Consultative Assembly) system.

Historical basis (Persian Constitution of 1906 and its 1907 Supplement,
Majles of the Reza Shah era):
  * 136 elected deputies serving two-year terms; the 10th Majles sat from
    15 Khordad 1314 (June 1935) to 22 Khordad 1316 (June 1937), the 11th
    from Shahrivar 1316 to Shahrivar 1318, the 12th until Aban 1320.
  * Four seats reserved for religious minorities: one Armenian deputy for
    the north, one for the south, one Assyrian-Chaldean and one Zoroastrian
    (the Jewish seat was combined with the Armenian ones in some terms; the
    four-seat arrangement of 1909 is used here).
  * Tehran sent 12 deputies; other seats were apportioned to the electoral
    districts by population.
  * Constitutional powers: approval of the budget and of all taxes, loans and
    concessions to foreigners, ratification of treaties, votes of confidence
    in cabinets, and the right to interpellate ministers. Under Reza Shah the
    elections were managed by the Ministry of the Interior and the court, and
    the house rarely opposed the government.

Mechanics:
  * Each state elects deputies (`PER_seats` state variable) according to
    its population. Total: 132 regional seats + 4 minority seats = 136.
  * Five blocs share the seats as country variables: Court Loyalists,
    Progressive Modernists, Landed Notables, Clerical Faction and
    Independents. The court's share decides whether bills pass.
  * The Majles mood (`PER_majles_independence`, 0-100) rises when the court
    is weak and drives the national spirit, from a rubber-stamp house to an
    assertive parliament.
  * Decisions in the "Majles" category: hold elections (every two years),
    put bills before the house (budget, conscription, concessions, treaties,
    civil code, the 1316 administrative reform...), interpellate ministers,
    manage the elections and dissolve the house.

    python tools/build_majles.py
"""

from build_states import ROOT, STATES

TOTAL_REGIONAL_SEATS = 132
TEHRAN_SEATS = 12
MINORITY_SEATS = 4

# bloc key, name, starting seats (10th Majles), description
BLOCS = [
    ("court", "Court Loyalists", 86,
     "Deputies chosen by the court and the Ministry of the Interior. They vote as the Shah wishes."),
    ("modernist", "Progressive Modernists", 18,
     "Western-educated officials, lawyers and merchants who back secular reform and industry."),
    ("notables", "Landed Notables", 20,
     "Great landowners and tribal khans who defend their estates and local power."),
    ("clergy", "Clerical Faction", 6,
     "Ulama and bazaar deputies opposed to secularisation, the dress laws and the unveiling decree."),
    ("independent", "Independents", 6,
     "Deputies of no faction. A few constitutionalists of the old school sit among them."),
]

# bill key, name, cost (political power), required support (court + allies seats),
# allied blocs, effect lines, success description
BILLS = [
    ("budget", "Annual Budget Law", 25, 69, ["modernist"],
     ["add_political_power = 50", "add_stability = 0.02"],
     "The Majles approves the budget of the coming year."),
    ("railway_tax", "Sugar and Tea Monopoly Law", 40, 69, ["modernist"],
     ["add_timed_idea = { idea = PER_majles_railway_tax days = 730 }"],
     "Renews the state monopolies on sugar and tea that finance the Trans-Iranian Railway."),
    ("conscription", "Universal Conscription Amendment", 50, 69, ["modernist"],
     ["add_manpower = 20000", "add_ideas = PER_majles_conscription_law", "PER_fire_news_21 = yes"],
     "Extends conscription to the tribal regions and removes most exemptions (law of 29 Khordad 1317)."),
    ("civil_code", "Civil Code, Third Volume", 30, 69, ["modernist"],
     ["add_ideas = PER_majles_civil_code"],
     "Completes the civil code drafted by Davar's commission (13 Mehr 1314)."),
    ("insurance", "Insurance and Registration Laws", 25, 69, ["modernist"],
     ["add_ideas = PER_majles_insurance_law"],
     "The insurance law of 7 Ordibehesht 1316 and the notary law of 15 Khordad 1315."),
    ("bank_charter", "Bank Melli Charter", 40, 69, ["modernist", "notables"],
     ["add_ideas = PER_majles_bank_charter"],
     "Grants Bank Melli Iran a new charter (22 Mordad 1317) and the monopoly on banknotes."),
    ("foreign_loan", "Foreign Credit Agreement", 60, 80, ["modernist"],
     ["add_political_power = 75", "add_ideas = PER_majles_foreign_credit"],
     "Foreign loans require the consent of the Majles under Article 25 of the Constitution."),
    ("concession", "Mining Concession to a Foreign Company", 60, 80, ["notables"],
     ["add_ideas = PER_majles_mining_concession"],
     "Under Article 24 of the Constitution, concessions to foreigners need the approval of the Majles."),
    ("land_registration", "Land Registration Law", 50, 69, ["modernist"],
     ["add_ideas = PER_majles_land_registration"],
     "Registration of title deeds strengthens the state against the great landowners."),
    ("census", "General Census Law", 25, 69, ["modernist"],
     ["add_ideas = PER_majles_census"],
     "The census law of the 11th Majles gives the state its first count of the population."),
]

MODIFIERS = {
    "rubber_stamp": ("Rubber-Stamp Majles", "GFX_idea_PER_constitutional_shah",
                     {"political_power_factor": 0.10, "stability_factor": -0.03,
                      "democratic_drift": -0.02}),
    "managed": ("Managed Majles", "GFX_idea_generic_political_support",
                {"political_power_factor": 0.05, "stability_factor": 0.0}),
    "assertive": ("Assertive Majles", "GFX_idea_generic_conference",
                  {"political_power_factor": -0.05, "stability_factor": 0.05,
                   "democratic_drift": 0.02}),
    "obstructive": ("Obstructive Majles", "GFX_idea_generic_commission",
                    {"political_power_factor": -0.15, "stability_factor": 0.03,
                     "democratic_drift": 0.03}),
}


def apportion():
    """Largest-remainder apportionment of the regional seats by manpower,
    with Tehran fixed at 12 seats."""
    others = [e for e in STATES if e[1] != 266]
    free = TOTAL_REGIONAL_SEATS - TEHRAN_SEATS
    total = sum(e[4] for e in others)
    quotas = [(e[1], e[2], e[4] * free / total) for e in others]
    seats = {sid: max(1, int(q)) for sid, _, q in quotas}
    remaining = free - sum(seats.values())
    for sid, _, q in sorted(quotas, key=lambda item: item[2] - int(item[2]), reverse=True):
        if remaining <= 0:
            break
        seats[sid] += 1
        remaining -= 1
    while remaining < 0:
        largest = max(seats, key=seats.get)
        seats[largest] -= 1
        remaining += 1
    seats[266] = TEHRAN_SEATS
    names = {e[1]: e[2] for e in STATES}
    return [(sid, names[sid], seats[sid]) for sid in sorted(seats, key=lambda s: -seats[s])]


def block(lines, indent):
    return "\n".join(indent + line if line else "" for line in lines)


def emit_scripted_effects(seats):
    out = []
    out.append("PER_majles_setup = {")
    out.append("\tset_variable = { PER_majles_term = 10 }")
    out.append(f"\tset_variable = {{ PER_majles_total_seats = {TOTAL_REGIONAL_SEATS + MINORITY_SEATS} }}")
    out.append(f"\tset_variable = {{ PER_majles_minority_seats = {MINORITY_SEATS} }}")
    for key, name, start, desc in BLOCS:
        out.append(f"\tset_variable = {{ PER_seats_{key} = {start} }}")
    for sid, name, count in seats:
        out.append(f"\t{sid} = {{")
        out.append(f"\t\tset_variable = {{ PER_seats = {count} }}")
        out.append("\t\tadd_dynamic_modifier = { modifier = PER_majles_constituency }")
        out.append("\t}")
    out.append("\tset_country_flag = PER_majles_in_session")
    out.append("\tPER_majles_compute_independence = yes")
    out.append("\tPER_majles_update_mood = yes")
    out.append("}")
    out.append("")

    out.append("# Recalculates the Majles national spirit from the independence variable")
    out.append("PER_majles_update_mood = {")
    out.append("\tclamp_variable = { var = PER_majles_independence min = 0 max = 100 }")
    out.append("\tremove_ideas = { PER_majles_rubber_stamp PER_majles_managed PER_majles_assertive PER_majles_obstructive }")
    out.append("\tif = {")
    out.append("\t\tlimit = {")
    out.append("\t\t\thas_country_flag = PER_majles_in_session")
    out.append("\t\t\tcheck_variable = { PER_majles_independence < 25 }")
    out.append("\t\t}")
    out.append("\t\tadd_ideas = PER_majles_rubber_stamp")
    out.append("\t}")
    out.append("\telse_if = {")
    out.append("\t\tlimit = {")
    out.append("\t\t\thas_country_flag = PER_majles_in_session")
    out.append("\t\t\tcheck_variable = { PER_majles_independence < 50 }")
    out.append("\t\t}")
    out.append("\t\tadd_ideas = PER_majles_managed")
    out.append("\t}")
    out.append("\telse_if = {")
    out.append("\t\tlimit = {")
    out.append("\t\t\thas_country_flag = PER_majles_in_session")
    out.append("\t\t\tcheck_variable = { PER_majles_independence < 75 }")
    out.append("\t\t}")
    out.append("\t\tadd_ideas = PER_majles_assertive")
    out.append("\t}")
    out.append("\telse_if = {")
    out.append("\t\tlimit = { has_country_flag = PER_majles_in_session }")
    out.append("\t\tadd_ideas = PER_majles_obstructive")
    out.append("\t}")
    for key, name, cost, needed, allies, effect, desc in BILLS:
        for line in support_effect(key, allies):
            out.append("\t" + line)
    out.append("}")
    out.append("")

    regional = TOTAL_REGIONAL_SEATS
    out.append("# Elects a new Majles. Court-managed elections favour the loyalists;")
    out.append("# free elections follow the political balance of the country.")
    out.append("PER_majles_hold_election = {")
    out.append("\tadd_to_variable = { PER_majles_term = 1 }")
    out.append("\tset_country_flag = PER_majles_in_session")
    out.append("\tclr_country_flag = PER_majles_dissolved")
    out.append("\tif = {")
    out.append("\t\tlimit = { has_country_flag = PER_majles_managed_election }")
    out.append("\t\tset_temp_variable_to_random = { var = court_share min = 0.58 max = 0.70 }")
    out.append("\t\tclr_country_flag = PER_majles_managed_election")
    out.append("\t}")
    out.append("\telse_if = {")
    out.append("\t\tlimit = { has_country_flag = PER_majles_free_election }")
    out.append("\t\tset_temp_variable_to_random = { var = court_share min = 0.25 max = 0.40 }")
    out.append("\t\tclr_country_flag = PER_majles_free_election")
    out.append("\t}")
    out.append("\telse = {")
    out.append("\t\tset_temp_variable_to_random = { var = court_share min = 0.45 max = 0.60 }")
    out.append("\t}")
    out.append("\tif = {")
    out.append("\t\tlimit = { has_stability < 0.4 }")
    out.append("\t\tsubtract_from_temp_variable = { court_share = 0.08 }")
    out.append("\t}")
    out.append(f"\tset_temp_variable = {{ free_seats = {regional} }}")
    out.append(f"\tset_variable = {{ PER_seats_court = {regional} }}")
    out.append("\tmultiply_variable = { PER_seats_court = court_share }")
    out.append("\tround_variable = PER_seats_court")
    out.append("\tsubtract_from_temp_variable = { free_seats = PER_seats_court }")
    out.append("\tset_temp_variable_to_random = { var = mod_share min = 0.25 max = 0.40 }")
    out.append("\tif = { limit = { has_government = democratic } add_to_temp_variable = { mod_share = 0.10 } }")
    out.append("\tset_variable = { PER_seats_modernist = free_seats }")
    out.append("\tmultiply_variable = { PER_seats_modernist = mod_share }")
    out.append("\tround_variable = PER_seats_modernist")
    out.append("\tclamp_variable = { var = PER_seats_modernist max = free_seats }")
    out.append("\tset_temp_variable_to_random = { var = notable_share min = 0.30 max = 0.45 }")
    out.append("\tset_variable = { PER_seats_notables = free_seats }")
    out.append("\tmultiply_variable = { PER_seats_notables = notable_share }")
    out.append("\tround_variable = PER_seats_notables")
    out.append("\tset_temp_variable = { left_seats = free_seats }")
    out.append("\tsubtract_from_temp_variable = { left_seats = PER_seats_modernist }")
    out.append("\tclamp_variable = { var = PER_seats_notables max = left_seats }")
    out.append("\tsubtract_from_temp_variable = { left_seats = PER_seats_notables }")
    out.append("\tset_temp_variable_to_random = { var = clergy_share min = 0.10 max = 0.25 }")
    out.append("\tif = { limit = { has_idea = PER_islamic_traditions_ns } add_to_temp_variable = { clergy_share = 0.05 } }")
    out.append("\tset_variable = { PER_seats_clergy = free_seats }")
    out.append("\tmultiply_variable = { PER_seats_clergy = clergy_share }")
    out.append("\tround_variable = PER_seats_clergy")
    out.append("\tclamp_variable = { var = PER_seats_clergy max = left_seats }")
    out.append("\tsubtract_from_temp_variable = { left_seats = PER_seats_clergy }")
    out.append("\tset_variable = { PER_seats_independent = left_seats }")
    out.append(f"\tadd_to_variable = {{ PER_seats_independent = {MINORITY_SEATS} }}")
    out.append("\tPER_majles_compute_independence = yes")
    out.append("\tPER_majles_update_mood = yes")
    out.append("}")
    out.append("")

    total = TOTAL_REGIONAL_SEATS + MINORITY_SEATS
    out.append("# Independence 0-100 from the opposition share: 0 when the court holds")
    out.append("# three quarters of the house, 100 when it holds a quarter.")
    out.append("PER_majles_compute_independence = {")
    out.append(f"\tset_variable = {{ PER_majles_independence = {total} }}")
    out.append("\tsubtract_from_variable = { PER_majles_independence = PER_seats_court }")
    out.append(f"\tmultiply_variable = {{ PER_majles_independence = {round(200 / total, 4)} }}")
    out.append("\tsubtract_from_variable = { PER_majles_independence = 50 }")
    out.append("\tround_variable = PER_majles_independence")
    out.append("}")
    out.append("")

    out.append("PER_majles_dissolve = {")
    out.append("\tclr_country_flag = PER_majles_in_session")
    out.append("\tset_country_flag = PER_majles_dissolved")
    out.append("\tPER_majles_update_mood = yes")
    out.append("}")
    out.append("")
    return "\n".join(out)


def emit_triggers():
    out = []
    for key, name, cost, needed, allies, effect, desc in BILLS:
        out += [
            f"PER_majles_passes_{key} = {{",
            "\tcustom_trigger_tooltip = {",
            f"\t\ttooltip = PER_majles_majority_{needed}_tt",
            f"\t\tcheck_variable = {{ PER_majles_support_{key} > {needed - 1} }}",
            "\t}",
            "}",
            "",
        ]
    return "\n".join(out)


def support_effect(key, allies):
    lines = [f"set_variable = {{ PER_majles_support_{key} = PER_seats_court }}"]
    for ally in allies:
        lines.append(f"add_to_variable = {{ PER_majles_support_{key} = PER_seats_{ally} }}")
    return lines


def emit_decisions():
    def decision(ident, icon, cost, available, effect, visible=None, extra=None):
        lines = [f"\t{ident} = {{", f"\t\ticon = {icon}", f"\t\tcost = {cost}"]
        if extra:
            lines += [f"\t\t{line}" for line in extra]
        if visible:
            lines += ["", "\t\tvisible = {"] + [f"\t\t\t{line}" for line in visible] + ["\t\t}"]
        lines += ["", "\t\tavailable = {"] + [f"\t\t\t{line}" for line in available] + ["\t\t}"]
        lines += ["", "\t\tcomplete_effect = {"] + [f"\t\t\t{line}" for line in effect] + ["\t\t}"]
        lines += ["", "\t\tai_will_do = {", "\t\t\tfactor = 1", "\t\t}", "\t}", ""]
        return "\n".join(lines)

    out = ["PER_majles_category = {", ""]
    out.append(decision(
        "PER_majles_hold_elections", "GFX_decision_generic_political_discourse", 50,
        ["has_country_flag = PER_majles_election_due"],
        ["clr_country_flag = PER_majles_election_due", "PER_majles_hold_election = yes",
         "PER_fire_news_50 = yes"],
        visible=["NOT = { has_country_flag = PER_majles_dissolved }"]))
    out.append(decision(
        "PER_majles_manage_elections", "GFX_decision_generic_political_rally", 75,
        ["has_country_flag = PER_majles_election_due",
         "NOT = { has_country_flag = PER_majles_managed_election }",
         "NOT = { has_country_flag = PER_majles_free_election }"],
        ["set_country_flag = PER_majles_managed_election", "add_stability = -0.02",
         "add_popularity = { ideology = democratic popularity = -0.03 }"],
        visible=["NOT = { has_government = democratic }"]))
    out.append(decision(
        "PER_majles_free_elections", "GFX_decision_generic_political_discourse", 50,
        ["has_country_flag = PER_majles_election_due",
         "NOT = { has_country_flag = PER_majles_managed_election }",
         "NOT = { has_country_flag = PER_majles_free_election }"],
        ["set_country_flag = PER_majles_free_election",
         "add_popularity = { ideology = democratic popularity = 0.05 }"],
        visible=["OR = { has_government = democratic has_country_flag = PER_reza_abdicated }"]))
    out.append(decision(
        "PER_majles_interpellation", "GFX_decision_generic_political_address", 30,
        ["has_country_flag = PER_majles_in_session",
         "check_variable = { PER_majles_independence > 49 }"],
        ["add_stability = 0.03", "add_political_power = -40",
         "add_to_variable = { PER_majles_independence = 5 }", "PER_majles_update_mood = yes"],
        extra=["days_re_enable = 180"]))
    out.append(decision(
        "PER_majles_court_pressure", "GFX_decision_generic_political_rally", 50,
        ["has_country_flag = PER_majles_in_session",
         "check_variable = { PER_majles_independence > 20 }",
         "NOT = { has_country_flag = PER_reza_abdicated }"],
        ["add_to_variable = { PER_seats_court = 8 }",
         "add_to_variable = { PER_seats_independent = -4 }",
         "add_to_variable = { PER_seats_clergy = -2 }",
         "add_to_variable = { PER_seats_notables = -2 }",
         "clamp_variable = { var = PER_seats_independent min = 0 }",
         "clamp_variable = { var = PER_seats_clergy min = 0 }",
         "clamp_variable = { var = PER_seats_notables min = 0 }",
         "add_stability = -0.03", "PER_majles_compute_independence = yes",
         "PER_majles_update_mood = yes"],
        extra=["days_re_enable = 365"]))
    out.append(decision(
        "PER_majles_dissolve_house", "GFX_decision_generic_prepare_civil_war", 100,
        ["has_country_flag = PER_majles_in_session",
         "NOT = { has_government = democratic }"],
        ["PER_majles_dissolve = yes", "add_stability = -0.10", "PER_fire_news_51 = yes",
         "add_popularity = { ideology = democratic popularity = -0.05 }",
         "set_country_flag = PER_majles_election_due"]))
    out.append(decision(
        "PER_majles_reconvene", "GFX_decision_generic_political_discourse", 50,
        ["has_country_flag = PER_majles_dissolved"],
        ["clr_country_flag = PER_majles_dissolved", "PER_majles_hold_election = yes",
         "add_stability = 0.05"],
        visible=["has_country_flag = PER_majles_dissolved"]))
    for key, name, cost, needed, allies, effect, desc in BILLS:
        available = ["has_country_flag = PER_majles_in_session", f"PER_majles_passes_{key} = yes"]
        if key in ("concession", "foreign_loan"):
            available.append("NOT = { has_idea = PER_policy_nationalize_oil }")
        lines = [f"\tPER_bill_{key} = {{",
                 "\t\ticon = GFX_decision_generic_political_address",
                 f"\t\tcost = {cost}",
                 "\t\tfire_only_once = yes", "",
                 "\t\tvisible = {",
                 "\t\t\thas_country_flag = PER_majles_in_session",
                 "\t\t}", "",
                 "\t\tavailable = {"]
        lines += [f"\t\t\t{a}" for a in available]
        lines += ["\t\t}", "",
                  "\t\tcomplete_effect = {"]
        lines += [f"\t\t\t{e}" for e in effect]
        lines += ["\t\t\tadd_to_variable = { PER_majles_bills_passed = 1 }",
                  "\t\t}", "",
                  "\t\tai_will_do = {", "\t\t\tfactor = 2", "\t\t}", "\t}", ""]
        out.append("\n".join(lines))
    out.append("}")
    out.append("")
    return "\n".join(out)


def emit_ideas():
    entries = []
    for key, (name, picture, mods) in MODIFIERS.items():
        entries.append((f"PER_majles_{key}", picture, mods))
    bill_ideas = [
        ("PER_majles_railway_tax", "GFX_idea_PER_feat_of_engineering_idea",
         {"production_speed_infrastructure_factor": 0.15, "consumer_goods_factor": 0.02}),
        ("PER_majles_conscription_law", "GFX_idea_generic_manpower_bonus",
         {"conscription": 0.005, "stability_factor": -0.02}),
        ("PER_majles_civil_code", "GFX_idea_generic_constitutional_guarantees",
         {"stability_factor": 0.03, "political_power_factor": 0.03}),
        ("PER_majles_insurance_law", "GFX_idea_generic_economic_increase",
         {"consumer_goods_factor": -0.02, "stability_factor": 0.01}),
        ("PER_majles_bank_charter", "GFX_idea_PER_national_bank_iran",
         {"production_speed_buildings_factor": 0.05, "industrial_capacity_factory": 0.02}),
        ("PER_majles_foreign_credit", "GFX_idea_generic_foreign_capital",
         {"production_speed_buildings_factor": 0.10, "consumer_goods_factor": 0.03}),
        ("PER_majles_mining_concession", "GFX_idea_generic_exploit_mines",
         {"local_resources_factor": 0.10, "stability_factor": -0.03}),
        ("PER_majles_land_registration", "GFX_idea_generic_agrarian_reform",
         {"political_power_factor": 0.05, "stability_factor": -0.02, "research_speed_factor": 0.02}),
        ("PER_majles_census", "GFX_idea_generic_central_management",
         {"conscription_factor": 0.05, "political_power_factor": 0.02}),
    ]
    entries += bill_ideas
    out = ["ideas = {", "", "\tcountry = {", ""]
    for idea, picture, mods in entries:
        out += [f"\t\t{idea} = {{",
                "\t\t\tallowed = {", "\t\t\t\toriginal_tag = PER", "\t\t\t}",
                "\t\t\tallowed_civil_war = {", "\t\t\t\talways = yes", "\t\t\t}",
                f"\t\t\tpicture = {picture}",
                "\t\t\tremoval_cost = -1",
                "\t\t\tmodifier = {"]
        out += [f"\t\t\t\t{k} = {v}" for k, v in mods.items()]
        out += ["\t\t\t}", "\t\t}", ""]
    out += ["\t}", "}", ""]
    return "\n".join(out), [e[0] for e in entries]


def emit_on_actions():
    return "\n".join([
        "on_actions = {",
        "\ton_startup = {",
        "\t\teffect = {",
        "\t\t\tPER = {",
        "\t\t\t\tif = {",
        "\t\t\t\t\tlimit = { NOT = { has_country_flag = PER_majles_initialized } }",
        "\t\t\t\t\tset_country_flag = PER_majles_initialized",
        "\t\t\t\t\tPER_majles_setup = yes",
        "\t\t\t\t}",
        "\t\t\t}",
        "\t\t}",
        "\t}",
        "",
        "\ton_monthly_PER = {",
        "\t\teffect = {",
        "\t\t\tif = {",
        "\t\t\t\tlimit = {",
        "\t\t\t\t\thas_country_flag = PER_majles_in_session",
        "\t\t\t\t\tNOT = { has_country_flag = PER_majles_election_due }",
        "\t\t\t\t\tNOT = { has_country_flag = PER_majles_term_running }",
        "\t\t\t\t}",
        "\t\t\t\tset_country_flag = { flag = PER_majles_term_running days = 730 value = 1 }",
        "\t\t\t}",
        "\t\t\tif = {",
        "\t\t\t\tlimit = {",
        "\t\t\t\t\thas_country_flag = PER_majles_in_session",
        "\t\t\t\t\tNOT = { has_country_flag = PER_majles_term_running }",
        "\t\t\t\t\tNOT = { has_country_flag = PER_majles_election_due }",
        "\t\t\t\t}",
        "\t\t\t\tset_country_flag = PER_majles_election_due",
        "\t\t\t}",
        "\t\t\tif = {",
        "\t\t\t\tlimit = {",
        "\t\t\t\t\thas_country_flag = PER_majles_in_session",
        "\t\t\t\t\thas_stability < 0.35",
        "\t\t\t\t}",
        "\t\t\t\tadd_to_variable = { PER_majles_independence = 1 }",
        "\t\t\t\tPER_majles_update_mood = yes",
        "\t\t\t}",
        "\t\t}",
        "\t}",
        "}",
        "",
    ])


def emit_loc(seats, idea_ids):
    lines = ["\ufeffl_english:", ""]
    lines += [
        ' PER_majles_category: "Majles-e Shura-ye Melli"',
        ' PER_majles_category_desc: "The National Consultative Assembly sits in the Baharestan. '
        '[?PER_majles_total_seats] deputies of the [?PER_majles_term]th Majles represent the provinces and the religious minorities.'
        '\\n\\n§YCourt Loyalists:§! [?PER_seats_court]\\n§YProgressive Modernists:§! [?PER_seats_modernist]'
        '\\n§YLanded Notables:§! [?PER_seats_notables]\\n§YClerical Faction:§! [?PER_seats_clergy]'
        '\\n§YIndependents and Minorities:§! [?PER_seats_independent]'
        '\\n\\nIndependence of the house: §Y[?PER_majles_independence]§!/100. '
        'Under the Constitution the Majles approves the budget, taxes, foreign loans, concessions and treaties, '
        'and may interpellate ministers. A bill passes with a majority of the 136 seats."',
        "",
        ' PER_majles_hold_elections: "Hold Elections to the Majles"',
        ' PER_majles_hold_elections_desc: "The two-year term of the Majles has ended. New deputies must be elected in every district."',
        ' PER_majles_manage_elections: "Manage the Elections"',
        ' PER_majles_manage_elections_desc: "The Ministry of the Interior and the provincial governors draw up the list of acceptable candidates, as in every election since 1928."',
        ' PER_majles_free_elections: "Allow Free Elections"',
        ' PER_majles_free_elections_desc: "Let the districts choose their deputies without interference. The court may lose its majority."',
        ' PER_majles_interpellation: "Answer an Interpellation"',
        ' PER_majles_interpellation_desc: "Deputies demand that a minister explain his conduct before the house, as the Constitution allows."',
        ' PER_majles_court_pressure: "Court Pressure on the Deputies"',
        ' PER_majles_court_pressure_desc: "Deputies who displease the Shah lose their immunity, as Asadi and Ehtesham-zadeh did in the 10th Majles."',
        ' PER_majles_dissolve_house: "Dissolve the Majles"',
        ' PER_majles_dissolve_house_desc: "Close the Majles and govern by decree until new elections are held."',
        ' PER_majles_reconvene: "Reconvene the Majles"',
        ' PER_majles_reconvene_desc: "Hold elections and reopen the Baharestan."',
        "",
    ]
    for key, name, cost, needed, allies, effect, desc in BILLS:
        allies_text = ", ".join(b[1] for b in BLOCS if b[0] in allies)
        lines.append(f' PER_bill_{key}: "{name}"')
        lines.append(f' PER_bill_{key}_desc: "{desc}\\n\\nSupported by: §YCourt Loyalists§! and §Y{allies_text}§!."')
    for needed in sorted({b[3] for b in BILLS}):
        lines.append(f' PER_majles_majority_{needed}_tt: "At least §Y{needed}§! deputies support the bill"')
    lines.append("")
    names = {
        "PER_majles_rubber_stamp": ("Rubber-Stamp Majles", "The deputies approve whatever the court sends them. Government is swift, but the house has no authority with the people."),
        "PER_majles_managed": ("Managed Majles", "The court controls a working majority, but debates are real and ministers must sometimes explain themselves."),
        "PER_majles_assertive": ("Assertive Majles", "The deputies question ministers and amend bills. Government is slower but rests on a broader consent."),
        "PER_majles_obstructive": ("Obstructive Majles", "Factions in the Majles block bills and bring down cabinets."),
        "PER_majles_railway_tax": ("Sugar and Tea Monopoly", "Monopoly revenues finance the Trans-Iranian Railway."),
        "PER_majles_conscription_law": ("Universal Conscription Law", "The amended conscription law applies to the whole country."),
        "PER_majles_civil_code": ("Civil Code", "The civil code replaces sharia courts with state law in most civil matters."),
        "PER_majles_insurance_law": ("Insurance and Registration Laws", "State insurance and notary offices bring commerce under the law."),
        "PER_majles_bank_charter": ("Bank Melli Charter", "Bank Melli Iran issues the national currency and finances industry."),
        "PER_majles_foreign_credit": ("Foreign Credit", "Foreign loans approved by the Majles finance new factories."),
        "PER_majles_mining_concession": ("Mining Concession", "Foreign companies exploit Iranian mines under a concession approved by the Majles."),
        "PER_majles_land_registration": ("Land Registration", "Title deeds are registered with the state, weakening the great landowners."),
        "PER_majles_census": ("General Census", "The state knows its population for the first time."),
    }
    for idea in idea_ids:
        name, desc = names[idea]
        lines.append(f' {idea}: "{name}"')
        lines.append(f' {idea}_desc: "{desc}"')
    lines.append("")
    lines.append(' PER_majles_constituency: "Majles Constituency: [?PER_seats] Deputies"')
    lines.append(' PER_majles_constituency_desc: "This province elects §Y[?PER_seats]§! deputies to the National Consultative Assembly."')
    return "\n".join(lines) + "\n"


def main():
    seats = apportion()
    regional = sum(s[2] for s in seats)
    assert regional == TOTAL_REGIONAL_SEATS, regional
    assert sum(b[2] for b in BLOCS) == TOTAL_REGIONAL_SEATS + MINORITY_SEATS

    (ROOT / "common" / "scripted_effects" / "PER_majles_effects.txt").write_text(
        emit_scripted_effects(seats), encoding="utf-8", newline="\n")
    (ROOT / "common" / "scripted_triggers").mkdir(parents=True, exist_ok=True)
    (ROOT / "common" / "scripted_triggers" / "PER_majles_triggers.txt").write_text(
        emit_triggers(), encoding="utf-8", newline="\n")
    (ROOT / "common" / "decisions" / "PER_majles.txt").write_text(
        emit_decisions(), encoding="utf-8", newline="\n")
    ideas, idea_ids = emit_ideas()
    (ROOT / "common" / "ideas" / "PER_majles_ideas.txt").write_text(
        ideas, encoding="utf-8", newline="\n")
    (ROOT / "common" / "on_actions").mkdir(parents=True, exist_ok=True)
    (ROOT / "common" / "on_actions" / "PER_majles_on_actions.txt").write_text(
        emit_on_actions(), encoding="utf-8", newline="\n")
    (ROOT / "common" / "dynamic_modifiers").mkdir(parents=True, exist_ok=True)
    (ROOT / "common" / "dynamic_modifiers" / "PER_majles_dynamic_modifiers.txt").write_text(
        "\n".join([
            "# Shown on every Iranian state: the number of deputies it elects",
            "PER_majles_constituency = {",
            "\tenable = { always = yes }",
            "\ticon = GFX_modifiers_generic_city_construction",
            "\tstate_resources_factor = 0",
            "}",
            "",
        ]), encoding="utf-8", newline="\n")
    (ROOT / "localisation" / "english" / "zzz_persian_empire_majles_l_english.yml").write_text(
        emit_loc(seats, idea_ids), encoding="utf-8", newline="\n")

    for sid, name, count in seats:
        print(f"{name:20} {count:3}")
    print(f"regional {regional} + minorities {MINORITY_SEATS} = {regional + MINORITY_SEATS}")


if __name__ == "__main__":
    main()
