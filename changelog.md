# 0.0.8

### National Spirit Icons

- Replace every question-mark icon with an Iranian or fitting vanilla icon (Saadabad Pact, Trans-Iranian Railway, Bank Melli, Iranian oil company, Lion and Sun, Qorkhaneh, shipyards...)
- Show premier, minister and crown prince portraits on their national spirits through `GFX_idea_PER_gov_*` sprites

### Decision Menu

- Regroup the decisions into six categories, in this order: The Peacock Throne, Government, Council of Ministers, Majles, Imperial Armed Forces, Oil, Mines and Administration
- Each category has its own icon, picture and description; empty categories are hidden
- People and projects appear only in their era (from a year before their historical date); serving premiers and ministers are hidden from the appointment list
- Premiers can be replaced every six months and ministers every three months; heirs can be changed once a year
- Premier policies only show while their premier is in office

### Iran First at Game Start

- Iran is pre-selected and shown first among the major countries in the 1936 and 1939 bookmarks

### Iranian World News

- 14 newspaper events: the unveiling decree, the Veresk Bridge, the Saadabad Pact, the abolition of the provinces, the opening of the Trans-Iranian Railway, the royal wedding in Cairo, Iranian neutrality, the Anglo-Soviet invasion, the abdication, conscription, oil nationalisation, Aghajari, Majles elections and the dissolution of the Majles
- Historical news fires on the real date while history is on course; player decisions fire the matching news once

### The Majles

- National Consultative Assembly of 136 deputies: 132 elected by the states in proportion to population, plus four minority seats
- Five blocs (Court Loyalists, Progressive Modernists, Landed Notables, Clerical Faction, Independents) and an independence score driving four national spirits, from Rubber-Stamp to Obstructive Majles
- Elections every two years, managed or free; interpellations, court pressure on deputies, dissolution and reconvening
- Ten bills that need a majority (budget, sugar and tea monopoly, conscription, civil code, insurance, Bank Melli charter, foreign credit, mining concession, land registration, census)
- See `docs/majles.md`

# 0.0.7

### Launch Fixes

- Remove the UTF-8 byte order mark from all script files: the game could not parse states, ideas, decisions and sprites that started with it, which broke loading
- Move decision category definitions to `common/decisions/categories/PER_persian_empire_categories.txt` as HOI4 1.20 requires
- Move `custom_effect_tooltip` inside `complete_effect` in all decisions
- Renumber the new states from 1100-1111 to 1082-1093: HOI4 needs contiguous state ids
- Add `map/buildings.txt` with building positions re-assigned to the 1936 states, fixing ignored factories and coastal ports without port buildings
- Keep every state inside one strategic region (Yasuj to Isfahan, the Gulf coast of Kerman to Laristan, Tabas desert to Semnan and Khorasan)
- Fix the Babr Class variant upgrade, the pride of the fleet flag and localisation key collisions with vanilla
- Extend `tools/check_mod.py` with encoding, decision structure, category and localisation collision checks

### Presentation

- Show the mod as "Persian Empire" in the launcher with a thumbnail
- Five loading screens and main menu backgrounds from public domain photographs of Iran (1930s Tehran, the Imperial Army in 1935, a barracks in 1934, the Khaju Bridge in Isfahan, Abadan in 1941)
- Replace the main menu logo with a "Persian Empire" logo
- Replace the loading tips with 54 tips on the history of Iran from 1921 to 1946

# 0.0.6

### Imperial Armed Forces

- Rebuild the 1936 army: 20 formations in eight historical templates (about 85,000 men) instead of six generic divisions
- Add 16 commanders missing from vanilla: 11 army, 3 air force, 2 navy, with portraits for nine of them
- Air force: about 80 aircraft in regiments at Tehran, Mashhad and Tabriz instead of 120 at Tehran only; airbases at Tabriz and Mashhad
- Navy: first Iranian naval OOB with the 1932 Italian-built fleet (sloops Babr and Palang, gunboats Simorgh, Karkas, Shahrokh, Shahbaz) based at Khorramshahr and Bushehr
- Add the "Imperial Armed Forces" category with 19 decisions: officer and war colleges, Czechoslovak rifles and tanks, the Tehran arsenal, conscription, tribal levies, a mechanized brigade, flight school, regional airfields, Hawker and German aircraft purchases, the Shahbaz aircraft factory, naval academy, Khorramshahr and Bandar Shahpur bases, Italian sloops, Caspian flotilla and coastal batteries

# 0.0.5

### Government

- Add the Premiership: 18 prime ministers from 1304 to 1332 (1925–1953), each with a portrait, buffs and drawbacks
- Add a starting premier (Mahmoud Jam) and cabinet through the country history file
- Add the Cabinet: eight ministries (Court, Foreign, Interior, Finance, War, Justice, Education, Public Works) with 21 ministers
- Add the Monarchy system: crown prince selection, the Article 37 amendment, the Fawzia marriage and abdication in favour of Mohammad Reza
- Add premier policy decisions: University endowment, Saadabad Pact, railway completion, German trade, Soviet oil concession, AIOC negotiation, army modernisation, oil nationalisation and the consortium
- Add `tools/build_government.py` for portraits, ideas, decisions and localisation, and `tools/check_mod.py` for static validation

# 0.0.4

### Oil, Mines and Administration

- Add the "Oil and Mines" decision category with 12 extraction projects gated by technology and date
- Oil: Masjed Soleyman expansion, Naft Shah, Abadan refinery, Gachsaran (1937), Aghajari (1938)
- Metals: Kerman iron, Bafq (1939), Sabzevar chromite, Angouran lead-zinc (1938), Tabas coal (1938), Sarcheshmeh copper (1940)
- Add the 1317 (1937) Ten-Ostan administrative reform and provincial councils decisions with national spirits

# 0.0.3

### 1936 State Layout

- Split the 17 vanilla Iranian states into 29 states matching the 1936 administrative divisions
- New states: Mazandaran, Astarabad, Zanjan, Ardabil, Kermanshah, Lorestan, Bushehr, Laristan, Sistan, Qom, Kashan, Arak
- Fix province assignments: Yasuj to Fars, Bushehr/Lar out of Fars, Kermanshah out of Kurdistan, Khorramabad out of Ilam, Arak/Qom out of Hamadan, Karaj/Zanjan/Ardabil out of Gilan, Mazandaran/Astarabad out of Tehran
- Rebalance manpower to 1936 population estimates (national total ~15.4M instead of ~12.5M with a 3.4M Tehran)
- Redistribute resources: oil concentrated in Khuzestan and Naft Shah, iron in Kerman/Zanjan/Isfahan, chromite in Khorasan/Baluchistan
- Replace `wasteland` (0 building slots) with `rural`/`pastoral` for inhabited desert states
- Add state localisation file and `tools/build_states.py` generator with province partition validation
- Add `docs/iran-1936-audit.md`

# 0.0.2

### HOI4 1.20 Compatibility

- Update `supported_version` to 1.20.*
- Remove provinces 1963, 8031, 10828 from 411 - Isfahan (moved to vanilla state 1002 - Yazd)
- Add 1002 - Yazd override keeping the mod's Yazd victory points (25)
- Remove provinces 7990, 10759, 10890, 12739, 12852 from 414 - Kerman (now vanilla state 1003 - South Khorasan)
- Remove province 12895 from 414 - Kerman (belongs to vanilla state 410 - Sistan)
- Add new vanilla province 13312 to 412 - Fars
- Add `local_supplies` to edited states to match the 1.20 format
- Add `use_legacy_ai_pp_spend` to Persia country file to match vanilla

# 0.0.1

### States Edit

- Add Masjed Soleiman Airport to 413 - Khuzestan
- Add Bandar Lengeh Airport(IATA: BDH, ICAO: OIBL) to 412 - Fars State .
- Add changelog.md file
