"""Historical loading tips for Iran, 1921-1946. Written as numbered
LOADING_TIP_N keys to localisation/english/replace/loading_tips_l_english.yml,
which overrides the vanilla tips without key collisions.

    python tools/loading_tips.py
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TIPS = [
    # The rise of Reza Khan
    "On 3 Esfand 1299 (21 February 1921), Reza Khan led about 3,000 Cossacks from Qazvin into Tehran. Within five years the Cossack officer would be Shah of Iran.",
    "Reza Khan rose from private to commander of the Persian Cossack Brigade, then War Minister in 1921 and Prime Minister in 1923.",
    "In 1924 Reza Khan briefly championed a republic on the Turkish model. Opposition from the clergy and the bazaar made him abandon the idea and seek the crown instead.",
    "On 9 Aban 1304 (31 October 1925) the Majles deposed Ahmad Shah, the last Qajar ruler, who was then living in Europe.",
    "The Constituent Assembly proclaimed Reza Pahlavi Shah on 21 Azar 1304 (12 December 1925). He was crowned on 4 Ordibehesht 1305 (25 April 1926).",
    "Reza Shah chose the dynastic name Pahlavi, after the Middle Persian language of the Sasanian empire.",
    # Army
    "In 1921 Iran had five separate armed forces: the Cossack Brigade, the Gendarmerie, the South Persia Rifles, the Central Brigade and provincial levies. Reza Khan merged them into a single national army.",
    "The Universal Conscription Law of 1304 (1925) made two years of military service compulsory for Iranian men at the age of 21.",
    "In 1936 the Imperial Iranian Army numbered roughly 85,000 men, organised in regional divisions at Tehran, Tabriz, Mashhad, Shiraz and Kermanshah.",
    "By August 1941 the army had grown to 18 divisions and about 125,000 men, but it lacked motor transport, modern artillery and an air defence network.",
    "The Officers' College in Tehran opened in 1302 (1923). Its best graduates were sent on to Saint-Cyr in France and to military academies in Germany and Italy.",
    "Iran bought rifles and machine guns from the Brno arms works in Czechoslovakia, and a small number of Czechoslovak tanks for the Tehran garrison.",
    "The Baluchistan frontier was policed by camel-mounted troops, the Jammaz, well into the 1930s.",
    "Amanollah Jahanbani, a Qajar prince trained in Russia and France, led the campaign that brought Baluchistan under central control in 1928.",
    # Air force and navy
    "Iran's first military pilot, Ahmad Nakhjavan, landed a Breguet 19 at Qal'eh Morghi airfield in Tehran on 25 February 1925.",
    "In the 1930s the Imperial Iranian Air Force flew British Hawker Fury fighters and Hawker Audax and Hind army-cooperation aircraft.",
    "The Imperial Iranian Navy was founded on 14 Aban 1311 (5 November 1932), when six warships built in Italy were handed over at Naples.",
    "The sloops Babr (Tiger) and Palang (Leopard) were the largest ships of the pre-war Iranian navy. Each displaced about 950 tons.",
    "Iranian naval officers were trained in Italy, and Italian officers helped run the navy until the late 1930s.",
    "Admiral Gholamali Bayandor commanded the Imperial Iranian Navy from 1315 (1936). He was killed at Khorramshahr on the first morning of the Allied invasion of 1941.",
    # Modernisation
    "The Trans-Iranian Railway, 1,394 km from Bandar Shah on the Caspian to Bandar Shahpur on the Gulf, was built between 1927 and 1938 without foreign loans, financed by taxes on sugar and tea.",
    "The Veresk Bridge on the Trans-Iranian Railway crosses a gorge 110 metres deep in the Alborz mountains. It was completed in 1936.",
    "The University of Tehran, Iran's first modern university, was founded in 1313 (1934).",
    "Bank Melli Iran, the national bank, was founded in 1307 (1928) and took over the right to issue banknotes from the British-owned Imperial Bank of Persia.",
    "Ali Akbar Davar rebuilt Iran's justice system on European models between 1927 and 1933, replacing clerical courts with state courts.",
    "In 1927 Iran abolished the capitulations, the legal privileges that had exempted foreigners from Iranian courts since the Treaty of Turkmenchay in 1828.",
    "The Uniform Dress Law of 1307 (1928) required Iranian men to wear Western clothing and the Pahlavi cap.",
    "On 17 Dey 1314 (8 January 1936) Reza Shah decreed the Kashf-e Hijab, banning the veil in public. It remained one of the most controversial reforms of his reign.",
    "On 1 Farvardin 1314 (21 March 1935) the Iranian government asked foreign countries to call the country Iran instead of Persia.",
    "The Iranian Academy, the Farhangestan, was founded in 1935 to replace Arabic and French loanwords with Persian ones.",
    "In 1304 (1925) the Majles adopted the Solar Hijri calendar with Persian month names as Iran's official calendar.",
    "The Shah's government created state monopolies over foreign trade, sugar, tea, tobacco and other goods to pay for industrialisation.",
    # Oil
    "In 1908 William Knox D'Arcy's prospectors struck oil at Masjed Soleyman, the first commercial oil discovery in the Middle East.",
    "The Abadan refinery, built by the Anglo-Persian Oil Company, was the largest oil refinery in the world in the 1930s.",
    "In 1932 Reza Shah cancelled the D'Arcy concession. The 1933 agreement that replaced it extended the company's rights until 1993 in exchange for higher royalties.",
    "The Anglo-Persian Oil Company was renamed the Anglo-Iranian Oil Company in 1935, after Iran changed its official name.",
    # Administration
    "Until 1316 (1937), Iran was divided into traditional provinces: ayalats such as Azerbaijan, Khorasan, Fars and Kerman, and smaller velayats.",
    "The law of 16 Aban 1316 (7 November 1937) divided Iran into six ostans, soon revised to ten numbered ostans with 49 counties.",
    "Many Iranian towns were renamed under Reza Shah: Urmia became Rezaiyeh, Bandar Anzali became Bandar Pahlavi, and Mohammareh became Khorramshahr.",
    "Reza Shah ended the autonomy of powerful tribal leaders such as Sheikh Khazal of Mohammareh, who was arrested in 1925.",
    # Foreign policy
    "The Saadabad Pact, a non-aggression treaty between Iran, Turkey, Iraq and Afghanistan, was signed at the Saadabad Palace in Tehran on 8 July 1937.",
    "Reza Shah visited Atatürk in Turkey in 1934. It was the only foreign state visit of his reign.",
    "By 1939 Germany was Iran's largest trading partner, supplying machinery for factories, railways and the Tehran radio station.",
    "Iran declared its neutrality in September 1939, days after the German invasion of Poland.",
    "The 1921 Russo-Persian Treaty of Friendship allowed Soviet troops to enter Iran if a third power used Iranian territory to threaten the Soviet Union. Moscow cited it in 1941.",
    "In 1938 Crown Prince Mohammad Reza became engaged to Princess Fawzia of Egypt. The Majles amended the constitution so that a foreign-born princess could be mother of the heir.",
    # 1941 and after
    "At dawn on 3 Shahrivar 1320 (25 August 1941), British and Soviet forces invaded Iran without a declaration of war.",
    "The sloop Palang was sunk at her moorings in Abadan in the first minutes of the British attack on 25 August 1941.",
    "The Iranian army resisted for four days before the government ordered a ceasefire on 29 August 1941.",
    "Reza Shah abdicated on 25 Shahrivar 1320 (16 September 1941) in favour of his 21-year-old son, Mohammad Reza. He died in exile in Johannesburg in 1944.",
    "The Trans-Iranian Railway became the Persian Corridor, carrying more than four million tons of Allied supplies to the Soviet Union between 1942 and 1945.",
    "Iran declared war on Germany on 9 September 1943. The Tehran Conference of Churchill, Roosevelt and Stalin met in the Soviet embassy in Tehran that November.",
    "The Tehran Declaration of 1 December 1943 promised to respect Iran's independence and territorial integrity after the war.",
    "The Allies agreed to withdraw from Iran within six months of the end of the war. Soviet troops remained in Azerbaijan until May 1946.",
]


def main():
    lines = ["\ufeffl_english:"]
    for index, tip in enumerate(TIPS):
        text = tip.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
        lines.append(f' LOADING_TIP_{index}: "{text}"')
    path = ROOT / "localisation" / "english" / "replace" / "loading_tips_l_english.yml"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(TIPS)} loading tips written")


if __name__ == "__main__":
    main()
