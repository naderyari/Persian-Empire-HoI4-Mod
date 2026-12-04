"""Generate the Iranian world news events (newspaper pop-ups).

Two kinds of news:
  * Historical news, fired on the real date while the situation still
    matches history (date triggered, checked monthly by on_actions).
  * Reactive news, fired by the mod's decisions (abdication, Majles
    elections, oil nationalisation, ...).

Major news (major = yes) is shown to every country; the rest only to Iran
and its neighbours.

    python tools/build_news.py
"""

from build_states import ROOT

# id, date or None (reactive), major, picture, title, description, trigger lines,
# Iranian option, foreign option
NEWS = [
    (1, "1936.1.8", False, "GFX_report_event_PER_reza_shah_pahlavi",
     "Iran Bans the Veil",
     "TEHRAN, 8 January 1936 - At the graduation ceremony of the Teachers' Training College, "
     "Queen Tadj ol-Molouk and the princesses Shams and Ashraf appeared in public unveiled. "
     "By the Shah's decree of 17 Dey, the chador and the veil are now banned in schools, offices "
     "and public places. Police have been ordered to enforce the law. Mosques in Mashhad, Tabriz "
     "and Qom report deep discontent among the clergy and the bazaar.",
     ["NOT = { has_country_flag = PER_reza_abdicated }"],
     "A step toward a modern Iran.", "The Shah follows the path of Ankara."),
    (2, "1936.12.20", False, "GFX_report_event_generic_train",
     "Veresk Bridge Completed",
     "MAZANDARAN, December 1936 - Engineers have completed the Veresk Bridge, which carries the "
     "Trans-Iranian Railway across a gorge 110 metres deep in the Alborz. The line from the Caspian "
     "to Tehran is now open. The railway has been built without a single foreign loan, paid for by "
     "the state monopolies on sugar and tea.",
     [],
     "A triumph of Iranian will.", "Remarkable engineering in the mountains of Persia."),
    (3, "1937.7.8", True, "GFX_news_event_generic_sign_treaty1",
     "Saadabad Pact Signed in Tehran",
     "TEHRAN, 8 July 1937 - The foreign ministers of Iran, Turkey, Iraq and Afghanistan today "
     "signed a treaty of non-aggression at the Saadabad Palace. The four nations pledge to respect "
     "their common borders, to consult on matters of mutual interest and to refrain from "
     "interference in each other's affairs. Observers see the pact as a Middle Eastern answer to "
     "the uncertainty in Europe.",
     ["has_war = no"],
     "Our borders are secure.", "A new bloc in the Middle East."),
    (4, "1937.11.7", False, "GFX_report_event_generic_parliament",
     "Iran Abolishes its Ancient Provinces",
     "TEHRAN, 7 November 1937 - The Majles has passed the Law on the Divisions of the Country. "
     "The old ayalats and velayats, some of them older than the Safavid dynasty, are abolished. "
     "Iran will be governed through numbered ostans and counties whose governors answer directly "
     "to the Ministry of the Interior.",
     ["NOT = { has_country_flag = PER_administrative_reform_1316 }"],
     "Iran is one nation.", "Tehran tightens its grip on the provinces."),
    (5, "1938.8.26", True, "GFX_report_event_generic_train",
     "Trans-Iranian Railway Opened",
     "BANDAR SHAH, 26 August 1938 - In the presence of the Shah, the last rail was laid today on "
     "the Trans-Iranian Railway. The line runs 1,394 kilometres from Bandar Shah on the Caspian to "
     "Bandar Shahpur on the Persian Gulf, through 224 tunnels and over 4,100 bridges. The Shah has "
     "called it the greatest work of his reign.",
     ["has_war = no"],
     "From the Caspian to the Gulf!", "A strategic artery across Persia."),
    (6, "1939.3.15", True, "GFX_report_event_royal_parade",
     "Royal Wedding in Cairo",
     "CAIRO, 15 March 1939 - Crown Prince Mohammad Reza Pahlavi of Iran was married today to "
     "Princess Fawzia, sister of King Farouk of Egypt, at the Abdeen Palace. The Majles amended "
     "Article 37 of the Supplementary Fundamental Law so that the princess could be declared "
     "Iranian and the mother of a future heir.",
     ["has_idea = PER_crown_prince_mohammad_reza"],
     "Long live the Crown Prince!", "Cairo and Tehran united by marriage."),
    (7, "1939.9.4", True, "GFX_news_event_generic_read_write",
     "Iran Declares Neutrality",
     "TEHRAN, September 1939 - The Iranian government has declared its strict neutrality in the "
     "war that has broken out in Europe. The Shah's government will continue to trade with all "
     "nations, but will not permit belligerents to use Iranian territory. Some 2,000 German "
     "technicians remain in the country.",
     ["has_war = no", "NOT = { has_government = fascism }", "NOT = { has_government = communism }"],
     "We will stay out of this war.", "Neutral Persia sits between the Empires."),
    (8, "1941.8.25", True, "GFX_news_event_SOV_invasion_iran",
     "Allied Armies Invade Iran",
     "TEHRAN, 25 August 1941 - At dawn, British forces attacked Abadan and Khorramshahr from Iraq "
     "while the Red Army crossed the Aras river into Azerbaijan. The sloop Palang was sunk at her "
     "moorings in Abadan and Admiral Bayandor was killed at Khorramshahr. The Iranian government, "
     "which had refused to expel the German community, has appealed in vain to President Roosevelt.",
     ["has_war_with = SOV", "has_war_with = ENG"],
     "We will defend every province!", "The Persian corridor is opened by force."),
    (20, None, True, "GFX_report_event_PER_mohammed_reza_shah",
     "The Shah Abdicates",
     "TEHRAN - Reza Shah Pahlavi has abdicated in favour of his son. Mohammad Reza Pahlavi has taken "
     "the oath before the Majles as Shah of Iran. The new sovereign has promised to respect the "
     "Constitution and the rights of the Majles. His father is expected to leave the country.",
     [],
     "Long live the Shah!", "A new Shah in Tehran."),
    (21, None, False, "GFX_report_event_generic_parliament",
     "The Majles Passes the Universal Conscription Law",
     "TEHRAN - The Majles has amended the conscription law. Every Iranian man of twenty-one will "
     "now serve two years under the colours, and the exemptions that protected the tribes and the "
     "sons of notables are abolished.",
     [],
     "Every Iranian a soldier.", "Persia arms itself."),
    (22, None, True, "GFX_news_event_generic_sign_treaty2",
     "Iran Nationalises its Oil",
     "TEHRAN - The Majles has voted to nationalise the oil industry. The government has taken over "
     "the installations of the Anglo-Iranian Oil Company at Abadan and Masjed Soleyman, and the "
     "British managers have been ordered to leave the country. London has protested in the "
     "strongest terms.",
     [],
     "The oil is ours!", "A blow to British interests in the Gulf."),
    (23, None, False, "GFX_report_event_generic_train",
     "Iran Begins Production at Aghajari",
     "KHUZESTAN - The new oil field of Aghajari has begun production. Engineers expect it to become "
     "one of the richest fields in the Middle East.",
     [],
     "Wealth for the nation.", "Persian oil production rises."),
    (50, None, False, "GFX_news_event_election_vote",
     "Elections to the Majles",
     "TEHRAN - Elections to the [?PER.PER_majles_term]th Majles have been held in every province. "
     "The new house has 136 deputies: [?PER.PER_seats_court] Court Loyalists, "
     "[?PER.PER_seats_modernist] Progressive Modernists, [?PER.PER_seats_notables] Landed Notables, "
     "[?PER.PER_seats_clergy] deputies of the Clerical Faction and [?PER.PER_seats_independent] "
     "Independents and representatives of the religious minorities.",
     [],
     "The nation has spoken.", "Persia elects a new parliament."),
    (51, None, True, "GFX_report_event_generic_parliament",
     "The Shah Dissolves the Majles",
     "TEHRAN - By royal decree the Majles has been dissolved. The Baharestan is closed and troops "
     "guard its gates. The government will rule by decree until new elections are called.",
     [],
     "Order must come first.", "Constitutional government suspended in Persia."),
]

NEIGHBOURS = ["TUR", "IRQ", "AFG", "SOV", "ENG", "RAJ", "SAU"]


def escape(text):
    return text.replace('"', '\\"')


def emit_events():
    out = ["add_namespace = PER_news", ""]
    for nid, date, major, picture, title, desc, trigger, own, foreign in NEWS:
        out += ["news_event = {",
                f"\tid = PER_news.{nid}",
                f"\ttitle = PER_news.{nid}.t",
                f"\tdesc = PER_news.{nid}.d",
                f"\tpicture = {picture}",
                ""]
        if major:
            out.append("\tmajor = yes")
        out += ["\tis_triggered_only = yes", "",
                "\toption = {",
                f"\t\tname = PER_news.{nid}.a",
                "\t\ttrigger = { original_tag = PER }",
                "\t}",
                "\toption = {",
                f"\t\tname = PER_news.{nid}.b",
                "\t\ttrigger = { NOT = { original_tag = PER } }",
                "\t}",
                "}",
                ""]
    return "\n".join(out)


def emit_on_actions():
    """Historical news is checked daily for Iran so it appears on the real
    date. Each item fires at most once and only within 60 days of the date."""
    from datetime import date as Date, timedelta
    out = ["on_actions = {", "\ton_daily_PER = {", "\t\teffect = {"]
    for nid, date, major, picture, title, desc, trigger, own, foreign in NEWS:
        if not date:
            continue
        day = Date(*(int(x) for x in date.split(".")))
        before = day - timedelta(days=1)
        latest = day + timedelta(days=60)
        out += ["\t\t\tif = {",
                "\t\t\t\tlimit = {",
                f"\t\t\t\t\tdate > {before.year}.{before.month}.{before.day}",
                f"\t\t\t\t\tdate < {latest.year}.{latest.month}.{latest.day}",
                f"\t\t\t\t\tNOT = {{ has_global_flag = PER_news_{nid}_fired }}"]
        out += [f"\t\t\t\t\t{line}" for line in trigger]
        out += ["\t\t\t\t}",
                f"\t\t\t\tset_global_flag = PER_news_{nid}_fired",
                f"\t\t\t\tPER_fire_news_{nid} = yes",
                "\t\t\t}"]
    out += ["\t\t}", "\t}", "}", ""]
    return "\n".join(out)


def emit_effects():
    """PER_fire_news_N sends the newspaper to everyone who should read it:
    every country for major news, Iran and its neighbours otherwise."""
    out = []
    for nid, date, major, picture, title, desc, trigger, own, foreign in NEWS:
        delay = 0
        out += [f"PER_fire_news_{nid} = {{",
                f"\tif = {{ limit = {{ has_global_flag = PER_news_{nid}_sent }} }}",
                "\telse = {",
                f"\tset_global_flag = PER_news_{nid}_sent",
                "\tevery_country = {"]
        if not major:
            out += ["\t\tlimit = {", "\t\t\tOR = {", "\t\t\t\toriginal_tag = PER"]
            out += [f"\t\t\t\ttag = {tag}" for tag in NEIGHBOURS]
            out += ["\t\t\t}", "\t\t}"]
        out += [f"\t\tnews_event = {{ id = PER_news.{nid} days = {delay} }}",
                "\t}",
                "\t}",
                "}",
                ""]
    return "\n".join(out)


def emit_loc():
    lines = ["\ufeffl_english:", ""]
    for nid, date, major, picture, title, desc, trigger, own, foreign in NEWS:
        lines += [f' PER_news.{nid}.t: "{escape(title)}"',
                  f' PER_news.{nid}.d: "{escape(desc)}"',
                  f' PER_news.{nid}.a: "{escape(own)}"',
                  f' PER_news.{nid}.b: "{escape(foreign)}"',
                  ""]
    return "\n".join(lines) + "\n"


def main():
    (ROOT / "events").mkdir(exist_ok=True)
    (ROOT / "events" / "PER_news.txt").write_text(emit_events(), encoding="utf-8", newline="\n")
    (ROOT / "common" / "on_actions" / "PER_news_on_actions.txt").write_text(
        emit_on_actions(), encoding="utf-8", newline="\n")
    (ROOT / "common" / "scripted_effects" / "PER_news_effects.txt").write_text(
        emit_effects(), encoding="utf-8", newline="\n")
    (ROOT / "localisation" / "english" / "zzz_persian_empire_news_l_english.yml").write_text(
        emit_loc(), encoding="utf-8", newline="\n")
    print(f"{len(NEWS)} news events written")


if __name__ == "__main__":
    main()
