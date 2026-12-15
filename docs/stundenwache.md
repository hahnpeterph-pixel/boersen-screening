# Stundenwache

Stand: 2026-12-15 · 233 Werte mit Stundendaten · erstellt 2026-12-15 16:07 UTC

> **Sitzung noch nicht abgeschlossen.** 206 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 2, 3, 5, 6, 7, 8). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (5)

Schluss unter dem juengsten Swing-Tief. Die Sequenz ist gerissen.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| COST | 1023.0 | 1022.54 | -0.026 | 1 |
| PGR | 219.24 | 219.15 | -0.019 | 1 |
| KDP | 32.44 | 32.435 | -0.005 | 1 |
| BRK-B | 553.59 | 553.561 | -0.004 | 1 |
| ROP | 451.51 | 451.5 | -0.001 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (34)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| DUK | 126.285 | 126.3 | 0.009 | 0 |
| ABBV | 282.41 | 282.49 | 0.014 | 0 |
| EXC | 43.015 | 43.025 | 0.015 | 0 |
| UNH | 337.31 | 337.46 | 0.017 | 0 |
| FDX | 291.72 | 291.85 | 0.017 | 0 |
| NKE | 33.78 | 33.805 | 0.022 | 0 |
| SCHW | 89.365 | 89.415 | 0.022 | 0 |
| WMT | 121.5601 | 121.62 | 0.024 | 0 |
| CVS | 78.85 | 78.905 | 0.025 | 0 |
| LIN | 494.7201 | 494.97 | 0.027 | 0 |
| CMCSA | 26.0 | 26.035 | 0.039 | 0 |
| V | 421.66 | 421.96 | 0.039 | 0 |
| RIO | 58.31 | 58.38 | 0.043 | 0 |
| SHW | 340.26 | 340.66 | 0.046 | 0 |
| BLK | 1062.33 | 1063.625 | 0.047 | 0 |
| BNY | 133.7 | 133.875 | 0.047 | 0 |
| UNP | 281.9 | 282.19 | 0.048 | 0 |
| MS | 158.725 | 158.94 | 0.05 | 0 |
| RTX | 204.06 | 204.235 | 0.052 | 0 |
| SO | 91.905 | 92.03 | 0.092 | 0 |
| APH | 71.0 | 71.345 | 0.101 | 0 |
| ADP | 303.47 | 304.11 | 0.106 | 0 |
| LLY | 1347.8199 | 1351.595 | 0.109 | 0 |
| TXN | 261.635 | 263.06 | 0.117 | 0 |
| HON | 220.25 | 221.01 | 0.125 | 0 |
| GS | 771.64 | 775.04 | 0.152 | 0 |
| IBM | 262.31 | 264.0 | 0.153 | 0 |
| PG | 172.085 | 172.42 | 0.154 | 0 |
| DXCM | 76.1 | 76.885 | 0.223 | 0 |
| DHR | 220.2 | 221.71 | 0.279 | 0 |
| NVDA | 119.78 | 121.97 | 0.285 | 0 |
| ETN | 309.11 | 313.43 | 0.343 | 0 |
| GM | 80.94 | 81.945 | 0.365 | 0 |
| CRWD | 222.16 | 231.0 | 0.537 | 0 |

## Swing-Hoch ueberwunden (11)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| CHTR | 156.56 | 174.115 | 1.849 | 2 |
| UL | 49.355 | 50.78 | 1.703 | 8 |
| SHOP | 157.27 | 169.955 | 1.448 | 2 |
| SPCX | 140.76 | 148.15 | 1.06 | 2 |
| ORCL | 103.85 | 107.805 | 0.644 | 2 |
| IBN | 1652.0 | 1674.0 | 0.636 | 7 |
| VRSK | 206.66 | 209.28 | 0.433 | 2 |
| AVGO | 346.06 | 353.48 | 0.417 | 2 |
| WDC | 321.8 | 330.13 | 0.377 | 2 |
| MCD | 284.02 | 285.04 | 0.208 | 2 |
| META | 669.3 | 669.995 | 0.026 | 1 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.