# Systems Overview

## 1. 1936 State Layout (v0.0.3)

**29 states** matching the pre-1317 administrative divisions, generated from `tools/build_states.py`:

- **Split from vanilla oversized states**: Mazandaran (1082), Astarabad (1083), Zanjan (1084), Ardabil (1085), Kermanshah (1086), Lorestan (1087), Bushehr (1088), Laristan (1089), Sistan (1090), Qom (1091), Kashan (1092), Arak (1093)
- **Rebalanced**: Manpower to 1936 population estimates (~15.4M total); oil concentrated in Khuzestan (34) and Kermanshah (6); steel in Kerman/Zanjan/Isfahan; chromite in Khorasan/Baluchistan
- **Fixed categories**: Rural/pastoral instead of wasteland for inhabited desert provinces
- **Validation**: Province partition checked against vanilla to avoid conflicts

See `docs/iran-1936-audit.md` for the full historical audit and vanilla discrepancies.

---

## 2. Oil and Mines (v0.0.4)

**12 extraction decisions** in the "Oil and Mines" category, gated by excavation technology and historical discovery dates:

### Oil
- **Masjed Soleyman expansion** (1936.3, excavation1): +4 oil in Khuzestan
- **Naft Shah field** (1936.6, excavation1): +4 oil in Kermanshah
- **Abadan refinery** (1937.1, basic_machine_tools): +1 civ factory, +2 slots, +2 oil in Khuzestan
- **Gachsaran field** (1937.6, excavation2): +8 oil in Fars
- **Aghajari field** (1938.3, excavation2): +10 oil in Khuzestan

### Metals
- **Kerman iron mines** (1937.1, excavation1): +4 steel in Kerman
- **Bafq deposits** (1939.1, excavation2): +3 steel in Yazd, +2 steel in Kerman
- **Sabzevar chromite** (1936.9, excavation1): +3 chromium in Khorasan
- **Angouran mine** (1938.1, excavation2): +2 steel in Zanjan (lead-zinc)
- **Tabas coal** (1938.6, excavation2): +1 civ factory, +2 slots in South Khorasan
- **Sarcheshmeh copper** (1940.1, excavation3): +2 steel, +1 slot in Kerman

Total potential resources: **+28 oil, +11 steel, +3 chromium** plus industrial expansion.

---

## 3. Administrative Reform (v0.0.4)

Two decisions in the "Imperial Administration" category:

### Ten-Ostan Reform (1937.11.6)
- Requires 40%+ stability
- Grants **Ten-Ostan Reform** national spirit: +5% political power, +5% stability, +2% research speed, +5% construction speed
- Reflects the law of 16 Aban 1316 that replaced the old eyalats with numbered ostans

### Provincial Councils
- Requires the reform completed and 50%+ stability
- Grants **Provincial Councils** spirit: +3% stability, +3% resources, +2% conscription
- Models the civilian administration of the new provinces

---

## 4. The Premiership (v0.0.5)

**18 prime ministers** from 1304 to 1332 (1925â€“1953), each with a portrait, decision cost, availability date and unique modifier. Appointment decisions in the "Premiership" category clear the previous premier.

### Starting premier (1936.1.1)
- **Mahmoud Jam** (Modir ol-Molk): +5% political power, +4% stability, âˆ’5% war support, âˆ’2% resources
  - In office: a cautious courtier who keeps the Majles quiet and the oil company content

### Available from start
- **Mohammad Ali Foroughi** (Mokhber ol-Saltaneh, 75 PP): +3% research, +5% political power, +2% stability, âˆ’2% army defence
- **Hassan Mostowfi** (Mostowfi ol-Mamalek, 75 PP): âˆ’3% consumer goods, âˆ’3% political power, +3% stability
- **Mehdi Qoli Hedayat** (75 PP): +5% construction, +5% stability, âˆ’2% research

### Wartime and post-war premiers
- **Ahmad Matin-Daftari** (1939.11, 75 PP): Germanophile lawyer
- **Ali Mansur** (1940.6, 75 PP): Court insider during neutrality
- **Ali Soheili** (1942.2, 75 PP): Diplomat for the occupation powers
- **Ahmad Qavam** (Qavam ol-Saltaneh, 1942.8, 100 PP): Master negotiator, âˆ’3% stability but +10% political power
- **Mohammad Saed** (1944.3, 75 PP): Allied-backed diplomat
- **Morteza-Qoli Bayat** (1944.11, 75 PP): Landowning politician
- **Ebrahim Hakimi** (Hakim ol-Molk, 1945.4, 75 PP): Elder statesman
- **Mohsen Sadr** (Sadr ol-Ashraf, 1945.6, 75 PP): Conservative judge
- **Abdolhossein Hazhir** (1948.6, 80 PP): Technocrat, +5% construction, +3% research, âˆ’3% stability
- **Ali Razmara** (1950.6, 100 PP): Soldier-premier, +5% army attack/defence, +5% war support, âˆ’5% political power
- **Khalil Fahimi** (1951.3, 50 PP): Caretaker for a few days
- **Hossein Ala** (1951.3.10, 75 PP): Court diplomat
- **Mohammad Mosaddegh** (1951.4, 100 PP): Nationalist, +10% war support, +5% political power, âˆ’5% stability, âˆ’2% factory output
- **Fazlollah Zahedi** (1953.8, 100 PP): Post-coup strongman, +5% stability, +3% army attack, âˆ’5% political power, âˆ’3% research

Each premier unlocks specific policies (see section 7).

---

## 5. The Cabinet (v0.0.5)

**21 ministers** across eight ministries, each with portrait (or generic advisor icon), cost, date and modifiers. Appointment decisions in the "Cabinet" category clear the previous minister in that portfolio.

### Court Minister
- **Hossein Ala** (1936.1, 50 PP): +3% political power, +2% stability
- **Mahmoud Jam** (1939.1, 50 PP): +3% stability, +2% political power
- **Asadollah Alam** (1953.1, 60 PP): +5% political power, +3% stability

### Foreign Minister
- **Bagher Kazemi** (1936.1, 50 PP): +3% political power, +1% stability
- **Mohsen Rais** (1938.1, 50 PP): +4% political power (pro-German)
- **Ali Soheili** (1942.1, 60 PP): +4% political power, +2% stability

### Minister of the Interior
- **Mahmoud Jam** (1936.1, 50 PP): +4% stability, âˆ’2% political power
- **Abolqasem Forouhar** (1937.1, 50 PP): +3% stability, +2% construction
- **Abdolhossein Hazhir** (1943.1, 60 PP): +2% stability, +2% political power

### Minister of Finance
- **Ali Akbar Davar** (1936.1, 60 PP): +6% construction, +3% research, âˆ’3% stability (iron-willed moderniser)
- **Mahmoud Badr** (1937.3, 50 PP): +3% construction, +2% political power
- **Abolqasem Forouhar** (1942.1, 50 PP): +4% political power, âˆ’2% consumer goods

### Minister of War
- **Ahmad Amir-Ahmadi** (1936.1, 50 PP): +3% army defence, +3% war support
- **Abdolreza Afkhami** (1938.1, 50 PP): +3% army attack, +2% army defence
- **Ali Razmara** (1943.1, 60 PP): +5% army attack/defence, âˆ’3% political power

### Minister of Justice
- **Mohsen Sadr** (1936.1, 50 PP): +3% stability
- **Ahmad Matin-Daftari** (1937.1, 50 PP): +3% political power, +2% research

### Minister of Education
- **Ali-Asghar Hekmat** (1936.1, 50 PP): +4% research, +1% stability (founder of University of Tehran)
- **Isa Sadiq** (1941.1, 50 PP): +3% research, +2% political power

### Minister of Public Works
- **Karim Buzarjomehri** (1936.1, 50 PP): +5% construction (mayor of Tehran)
- **Mohammad Ali Foroughi** (1938.1, 50 PP): +3% construction, +2% research (railway completion)

**Starting cabinet** (wired in `history/countries/PER - Persia.txt`):
- Premier: Mahmoud Jam
- Finance: Ali Akbar Davar
- Crown Prince: Mohammad Reza Pahlavi

---

## 6. The Monarchy (v0.0.5)

Four decisions in the "Monarchy" category:

### Crown Prince Selection
Three options (50 PP each):
- **Mohammad Reza Pahlavi** (default): +5% political power, +2% stability, +2% research
- **Ali Reza Pahlavi**: +3% stability, +2% army defence, âˆ’1% research
- **Gholam Reza Pahlavi**: +2% political power, +2% war support, âˆ’2% stability

### Article 37 Amendment (1938.11.1, 50 PP)
- Amends the Supplementary Fundamental Law to allow a foreign princess as mother of the crown prince
- Grants +20 PP and +2% stability

### Royal Marriage (1939.3.1, 50 PP)
- Requires the amendment; arranges the marriage to Princess Fawzia of Egypt
- Grants +25 PP and +3% stability

### Abdication (1936.6.1, 150 PP)
- Requires Mohammad Reza as crown prince and 40%+ stability
- Reza Shah abdicates; Mohammad Reza becomes Shah
- Grants **Abdication Crisis** timed idea (180 days): âˆ’10% stability, âˆ’10% political power

---

## 7. Premier's Policies (v0.0.5)

Nine policies in the "Premier's Policies" category, each gated on a specific premier:

### Mohammad Ali Foroughi
- **Endow the University of Tehran** (1936.2, 50 PP): +4% research, +2% political power

### Mahmoud Jam
- **Sign the Saadabad Pact** (1937.7.8, 60 PP): +3% stability, +3% political power
- **Complete the Trans-Iranian Railway** (1938.5, 60 PP): +5% construction, +3% resources

### Ahmad Matin-Daftari
- **Expand the German Trade Mission** (1939.12, 60 PP): +3% research, +3% factory output

### Ahmad Qavam
- **Grant the Soviet Oil Concession** (1946.3, 80 PP): +5% political power, +4% factory output, âˆ’5% stability
- **Renegotiate the Anglo-Iranian Concession** (1946.10, 60 PP): +3% political power, +5% resources

### Ali Razmara
- **Modernise the Army** (1950.7, 60 PP): +5% army attack/defence, +2% research

### Mohammad Mosaddegh
- **Nationalise the Oil Industry** (1951.4.20, 80 PP): +8% political power, +10% resources, âˆ’8% stability
  - Also removes the Anglo-Iranian Oil national spirit and adds +10 oil to Khuzestan

### Fazlollah Zahedi
- **Settle with the Oil Consortium** (1954.8, 60 PP): +5% resources, +5% political power, +3% stability

---

## 8. Imperial Armed Forces (v0.0.6)

### Army, January 1936
About 85,000 men in 20 formations (`history/units/PER_1936.txt`):
- **Tehran**: Imperial Guard, 1st and 2nd Central Divisions, Tehran Cavalry Brigade, Amniyeh
- **Regional divisions**: Northwest (Tabriz), East (Mashhad), South (Shiraz), West (Kermanshah)
- **Frontier divisions**: Ardabil, Torbat, Gorgan
- **Independent brigades**: Rezaiyeh, Khuzestan, Lorestan, Kerman, Gilan, Kurdistan cavalry
- **Baluchistan Camel Corps** (`camelry`) and Amniyeh of Isfahan

### Air force
Imperial Iranian Air Force at Qal'eh Morghi (Tehran), Mashhad and Tabriz: 24 Hawker Fury fighters and 54 Audax/Hind army-cooperation aircraft.

### Navy
Southern Fleet at Khorramshahr: sloops *Babr* and *Palang* ("Babr Class"), gunboats *Simorgh*, *Karkas*, *Shahrokh* and *Shahbaz* ("Karkas Class") at Bushehr. The Caspian is a lake in game, so the Caspian flotilla is a national spirit.

### Commanders (`common/characters/PER_commanders.txt`)
| Commander | Role | Notes |
| --- | --- | --- |
| Amanollah Jahanbani | Field marshal, army chief | Pacifier of Baluchistan |
| Mohammad Shahbakhti | General | Azerbaijan and Lorestan |
| Morteza Yazdanpanah | General, high command | Central Division |
| Mohammad Nakhjavan | General, army chief | Chief of staff |
| Farajollah Aghevli | General | Gendarmerie officer |
| Abdollah Hedayat | General, theorist | Saint-Cyr graduate |
| Abdolhossein Hejazi | General | Later Ground Forces commander |
| Ezzatollah Zarghami | General | Cavalry officer |
| Ali Riazi | General | War Minister after 1941 |
| Habibollah Shaybani | General, high command | Former chief of staff |
| Karim Buzarjomehri | High command | Army logistics |
| Ahmad Khosravani | Air chief | Air Force commander 1936-41 |
| Hedayatollah Gilanshah | Air high command | Fighter pilot |
| Nasrollah Naqdi | Air high command | Chief of the Air Staff |
| Gholamhossein Bayandor | Admiral | Later Navy commander |
| Yadollah Bayandor | Admiral | Gunboat flotilla |

### Decisions (`common/decisions/PER_military.txt`)
- **Army**: Officers' College â†’ War College, Czechoslovak rifles â†’ tanks â†’ Tehran Mechanized Brigade, Tehran Arsenal, Universal Conscription, Tribal Levies
- **Air**: Flight School â†’ Hawker Fury IIs / Shahbaz aircraft factory, Regional Airfields, Hawker Hinds, German aircraft
- **Navy**: Naval Academy â†’ Italian sloops, Khorramshahr expansion (dockyard), Bandar Shahpur base, Caspian Flotilla, Gulf coastal batteries

---

## Code Generation

Two Python generators produce the systems from data tables:

### `tools/build_states.py`
- Emits 29 state files and their localisation from a single table
- Validates province partition against vanilla to prevent duplicates
- Run: `python tools/build_states.py`

### `tools/build_government.py`
- Generates ideas, decisions, scripted effects, sprite definitions and localisation for 18 premiers, 21 ministers, 3 princes and 9 policies
- Converts portraits from `tools/portraits/*.jpg` to DDS (156Ã—210 for leaders, 65Ã—67 for ideas) with rounded alpha
- Run: `python tools/build_government.py`

### `tools/build_map_buildings.py`
- Re-assigns vanilla building positions (factories, ports, forts) in `map/buildings.txt` to the 1936 states
- Run after changing the state layout: `python tools/build_map_buildings.py`

### `tools/build_loadingscreens.py` and `tools/loading_tips.py`
- Build the loading screens, main menu logo and loading tips
- Run: `python tools/build_loadingscreens.py` and `python tools/loading_tips.py`

### `tools/check_mod.py`
- Static validation: brace balance, duplicate IDs against vanilla, missing localisation keys, missing sprite references
- Run: `python tools/check_mod.py`

---

## Portraits

All 27 government portraits sourced from Persian and English Wikipedia under public domain licences. Originals in `tools/portraits/`, converted to DDS with rounded corners by the generator.

**Large portraits** (156Ã—210 DDS): `gfx/leaders/PER/portrait_PER_gov_*.dds`  
**Small portraits** (65Ã—67 DDS): `gfx/interface/ideas/portrait_PER_gov_*_small.dds`  
**Sprite definitions**: `interface/PER_portraits.gfx`

Three ministers with no photo use the vanilla `GFX_idea_generic_political_advisor_arab_3`.

---

## AI Behaviour

All decisions have `ai_will_do = { factor = 1 }` or higher. The AI will:
- Take extraction decisions when tech and date requirements are met
- Appoint available premiers and ministers
- Complete the Ten-Ostan Reform and provincial councils when stability permits
- Nationalise oil if Mosaddegh is in office (factor 1)

The mod does not force historical appointments; the player chooses the cabinet and succession.

---

## Localisation

All text is in English, stored in:
- `localisation/english/zzz_persian_empire_states_l_english.yml` (state names)
- `localisation/english/zzz_persian_empire_economy_l_english.yml` (oil, mines, administration)
- `localisation/english/zzz_persian_empire_government_l_english.yml` (premiers, ministers, monarchy, policies)

Filenames prefixed `zzz_` load after vanilla to avoid conflicts.

---

## Compatibility

- **HOI4 version**: 1.20.*
- **Overwrites vanilla**: 17 Iranian states (266, 410â€“421, 1000â€“1004) completely replaced
- **New state IDs**: 1082â€“1093 (safe; vanilla maxes at 1081)
- **DLC dependencies**: None
- **Namespace**: All ideas, decisions and flags prefixed `PER_`
- **No conflicts with vanilla**: Checked by `tools/check_mod.py`

The mod is compatible with any other mod that does not touch Iranian states or government mechanics.
