# Iran at the 1 January 1936 Start

Audit of the historical situation represented by the mod, and of the
discrepancies found in the vanilla 1.20 setup.

## Timeline, 1299–1314 (1921–1936)

| Persian date | Gregorian | Event | In-game representation |
| --- | --- | --- | --- |
| 1299.12.03 | 1921-02-21 | Coup of 3 Esfand; Reza Khan becomes War Minister | Background (before start) |
| 1302 | 1923 | Reza Khan becomes Prime Minister | Background |
| 1303 | 1924 | Republican attempt defeated; Sinclair oil concession cancelled | Background |
| 1304.10.12 | 1925-12-12 | Constituent Assembly deposes the Qajars; Reza Shah proclaimed | Reza Shah is country leader |
| 1305.01.15 | 1926-04-25 | Coronation | Background |
| 1306 | 1927 | Capitulations abolished; modern judiciary created | Starting laws/tech |
| 1307 | 1928 | Bank Melli founded; uniform dress law | Starting economy |
| 1308–1317 | 1929–1938 | Trans-Iranian Railway built | Railway + construction decisions |
| 1312 | 1933 | Anglo-Iranian Oil Company concession renegotiated | `PER_anglo_iranian_oil_ns` |
| 1313 | 1934 | University of Tehran founded; Ferdowsi millenary | Starting education |
| 1314.10 | 1936-01 | Kashf-e hijab begins | Modernisation events |
| 1314.09 | 1935-12 | Mahmoud Jam forms his cabinet | Prime Minister system |

At the start date the country is a constitutional monarchy in name and a
personal rule of Reza Shah in practice: no Senate yet, the 10th Majles in
session, about 100,000 men under arms, a small air force, no real navy, and
the AIOC concession running Abadan.

## Vanilla discrepancies corrected

| Problem | Correction |
| --- | --- |
| State 266 "Tehran" also contained Chalus, Sari and Astarabad | Split into 266 Tehran, 1100 Mazandaran, 1101 Astarabad |
| State 420 "Gilan" also contained Karaj, Zanjan and Ardabil | Split into 420 Gilan, 1102 Zanjan, 1103 Ardabil |
| State 1001 "Kurdistan" also contained Kermanshah | Split into 1001 Kurdistan and 1104 Kermanshah |
| State 421 "Ilam" also contained Khorramabad | Split into 421 Ilam and 1105 Lorestan |
| State 417 "Hamadan" also contained Arak, Qom and Mahallat | Split into 417 Hamadan, 1111 Arak, 1109 Qom |
| State 411 "Isfahan" also contained Yasuj (Kuhgiluyeh) | Yasuj moved to Fars |
| State 412 "Fars" also contained Bushehr, Lar and Bandar Abbas | Split into 412 Fars, 1106 Bushehr, 1107 Laristan |
| State 410 "Sistan" mixed Sistan and Baluchistan | 410 Baluchistan + 1108 Sistan |
| Kerman and South Khorasan used `wasteland` (0 slots) | Changed to `rural`; real desert provinces kept low value |
| Oil was placed in Isfahan (12) and spread over Fars | Oil concentrated in Khuzestan (34) and Naft Shah/Kermanshah (6) |
| Tehran manpower was 3.45M for a city of ~500k | Rebalanced to 1936 population estimates; national total ~15.4M |
| No prime minister, cabinet or crown prince existed | Added by the government systems |

## State layout

The 1936 administration is modelled with the pre-1317 divisions: the
traditional ostans (Azerbaijan, Khorasan, Fars, Kerman and Baluchistan,
Khuzestan, Gilan, Mazandaran, Lorestan, Ardalan, Iraq-e Ajam) plus Tehran,
split into 29 game states named after their 1936 centres.

The law of 16 Aban 1316 (7 November 1937) replaced this with six, then ten
numbered ostans. See `common/decisions/PER_administration.txt`.

## Sources

- "استان‌های ایران", Persian Wikipedia — traditional twelve ostans.
- "پیشینه تقسیمات کشوری ایران" — laws of 1286, 1290, 1316.
- "فهرست نخست‌وزیران ایران" — cabinet dates used by the prime minister system.
- Province centres computed from `map/provinces.bmp` and calibrated against
  known city coordinates.
