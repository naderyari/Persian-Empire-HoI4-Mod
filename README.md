<p align="center">
  <img src="docs/images/logo.png" alt="Persian Empire" width="448">
</p>

<p align="center">
  <b>A historical Iran mod for Hearts of Iron IV</b><br>
  <i>What would have happened if Iran had not been occupied in 1941 and Reza Shah had not abdicated?</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/HOI4-1.20.*-8b5a2b" alt="HOI4 1.20">
  <img src="https://img.shields.io/badge/version-0.0.8-d6b260" alt="Version 0.0.8">
  <img src="https://img.shields.io/badge/start-1936%20%7C%201939-4a6b3a" alt="Start dates">
  <img src="https://img.shields.io/badge/language-English-555" alt="English">
</p>

---

## About

**Persian Empire** rebuilds Iran from the ground up for the 1936 start of Hearts of Iron IV.
The country is shown as it was on 1 January 1936 (11 Dey 1314): the provinces of the
old administration, the army, air force and navy created by Reza Shah, the Majles, the
cabinet of Mahmoud Jam and the people who governed Iran between the coup of 1921 and the
oil crisis of 1953. Every system is based on historical sources, listed in [`docs/`](docs).

<p align="center">
  <img src="docs/images/loading_tehran.jpg" width="32%" alt="Tehran, 1930s">
  <img src="docs/images/loading_army.jpg" width="32%" alt="Imperial Iranian Army, 1935">
  <img src="docs/images/loading_isfahan.jpg" width="32%" alt="Khaju Bridge, 1934">
</p>

## Features

### 🗺️ Iran in 1936
- **29 states** following the pre-1937 provinces (Azerbaijan, Khorasan, Fars, Kerman,
  Khuzestan, Gilan, Mazandaran, Lorestan, Kurdistan...), instead of 17 vanilla states
- Manpower rebalanced to 1936 population estimates (about 15.4 million)
- Oil concentrated in Khuzestan and Naft Shah, iron, chromite, lead and copper in their real regions
- Factories, ports and forts re-assigned to the new states in `map/buildings.txt`

### 👑 The Peacock Throne and the Government
- **18 prime ministers** from 1925 to 1953 with historical portraits, from Foroughi and
  Jam to Qavam, Mosaddegh and Zahedi, each with strengths, weaknesses and their own policies
- **Council of Ministers**: eight ministries of 1936 and 21 ministers
- **Crown prince**: choose the heir, amend Article 37, arrange the marriage with Princess Fawzia
- **Abdication** of Reza Shah in favour of the crown prince

### 🏛️ The Majles
- National Consultative Assembly of **136 deputies**: 132 elected by the states in
  proportion to population plus four seats for the religious minorities
- Five blocs: Court Loyalists, Progressive Modernists, Landed Notables, Clerical Faction, Independents
- Four moods, from a **Rubber-Stamp** to an **Obstructive** Majles
- Elections every two years (managed or free), interpellations, dissolution
- Ten bills from the laws of the 10th and 11th Majles that need a majority to pass
- Details in [`docs/majles.md`](docs/majles.md)

### ⚔️ Imperial Armed Forces
- 1936 army of about 85,000 men in **20 formations**: Imperial Guard, Central divisions,
  regional and frontier divisions, cavalry brigades, the Baluchistan camel corps and the Amniyeh
- Air force of Hawker Furies and Audaxes at Tehran, Mashhad and Tabriz
- The 1932 navy: sloops *Babr* and *Palang* and four gunboats in the Persian Gulf
- **16 commanders** missing from the base game (Jahanbani, Shahbakhti, Yazdanpanah, Khosravani...)
- 19 decisions for officer schools, Czechoslovak arms, the Tehran arsenal, airfields and naval bases

### 🛢️ Oil, Mines and Administration
- Oil fields that open with technology and time: Masjed Soleyman, Naft Shah, Gachsaran, Aghajari
- Mines: Kerman iron, Bafq, Sabzevar chromite, Angouran, Tabas coal, Sarcheshmeh copper
- The Ten-Ostan reform of 1937 and provincial councils

### 📰 Presentation
- Iran pre-selected and listed first at game start
- **14 newspaper events** on the history of Iran, fired on the real dates
- Five loading screens from photographs of Iran in the 1930s, a Persian Empire main menu logo
- **54 loading tips** on Iranian history from 1921 to 1946

<p align="center">
  <img src="docs/images/premiers.jpg" alt="Prime ministers of Iran">
</p>

## Installation

### From GitHub
1. Download the latest release from the [Releases](../../releases) page, or clone the repository.
2. Put the folder in `Documents/Paradox Interactive/Hearts of Iron IV/mod/` and name it
   `Persian-Empire-HoI4-Mod`.
3. Create `Documents/Paradox Interactive/Hearts of Iron IV/mod/PersianEmpire.mod` containing:
   ```
   version="0.0.8"
   name="Persian Empire"
   picture="thumbnail.png"
   replace_path="gfx/loadingscreens"
   supported_version="1.20.*"
   path="mod/Persian-Empire-HoI4-Mod"
   ```
4. Enable **Persian Empire** in a playset in the Paradox Launcher and start the game.

### Requirements
- Hearts of Iron IV **1.20** (Operation Postern)
- Recommended: *Graveyard of Empires* (Iranian portraits and focus tree), *No Step Back*
  (tank designer), *By Blood Alone* (aircraft designer). The mod also loads without them.

### Compatibility
The mod replaces the Iranian states, the loading screens, the loading tips and the two
bookmarks. It is not compatible with mods that change the map of Iran or the bookmarks.

## For Developers

Most content is generated from data tables by the Python scripts in [`tools/`](tools)
(Python 3 and Pillow):

| Script | Generates |
| --- | --- |
| `build_states.py` | States, state names |
| `build_map_buildings.py` | `map/buildings.txt` for the new states |
| `build_government.py` | Premiers, ministers, crown princes, portraits |
| `build_commanders.py` | Commander portraits |
| `build_majles.py` | The Majles system |
| `build_news.py` | Newspaper events |
| `build_categories.py` | Decision categories |
| `build_bookmarks.py` | Bookmarks with Iran featured |
| `build_loadingscreens.py`, `loading_tips.py` | Loading screens, logo, tips |
| `check_mod.py` | Validation against the installed game |

Run `python tools/check_mod.py` before every commit. Script files must be UTF-8
**without** BOM, localisation files UTF-8 **with** BOM.

Further reading: [`docs/systems-overview.md`](docs/systems-overview.md),
[`docs/iran-1936-audit.md`](docs/iran-1936-audit.md), [`changelog.md`](changelog.md).

## Roadmap
- Iranian focus tree for the alternative history
- Events for Shahrivar 1320 and a playable defence of Iran
- 1939 start rebuilt like the 1936 start
- Persian localisation

## Credits
- Historical photographs and portraits: public domain images from Wikimedia Commons,
  including the Annemarie Schwarzenbach collection of the Swiss National Library and the
  Imperial War Museum.
- Hearts of Iron IV is a trademark of Paradox Interactive. This is a fan-made mod.

Author: **Nader Yari** ([naderyari.ir](https://naderyari.ir))
