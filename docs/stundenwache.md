# Stundenwache

Stand: 2026-12-07 · 233 Werte mit Stundendaten · erstellt 2026-12-08 05:25 UTC

> **Sitzung noch nicht abgeschlossen.** 14 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 2, 4, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (0)

Keine.

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (16)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| INTU | 272.88 | 273.82 | 0.061 | 0 |
| LULU | 96.45 | 96.9 | 0.092 | 0 |
| MRK | 142.58 | 143.04 | 0.105 | 0 |
| ODFL | 175.52 | 176.39 | 0.131 | 0 |
| APH | 75.59 | 76.15 | 0.133 | 0 |
| WFC | 79.43 | 79.845 | 0.194 | 0 |
| SHW | 358.71 | 360.26 | 0.196 | 0 |
| MDLZ | 66.11 | 66.41 | 0.242 | 0 |
| NEE | 86.64 | 87.03 | 0.28 | 0 |
| GLW | 104.65 | 107.11 | 0.297 | 0 |
| XEL | 80.51 | 80.89 | 0.324 | 0 |
| AMGN | 476.24 | 481.26 | 0.38 | 0 |
| SNPS | 391.86 | 400.05 | 0.421 | 0 |
| LRCX | 183.4 | 190.43 | 0.429 | 0 |
| TSLA | 357.7 | 368.075 | 0.473 | 0 |
| PH | 929.74 | 948.19 | 0.699 | 0 |

## Swing-Hoch ueberwunden (33)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| FTNT | 139.03 | 168.42 | 3.224 | 7 |
| CSCO | 97.24 | 110.665 | 3.187 | 7 |
| PANW | 367.24 | 455.36 | 3.143 | 7 |
| UL | 49.355 | 51.83 | 2.55 | 9 |
| IBM | 248.94 | 268.03 | 1.988 | 7 |
| RIO | 58.06 | 61.27 | 1.886 | 9 |
| NVS | 130.0 | 133.72 | 1.531 | 9 |
| CCEP | 118.8 | 122.24 | 1.507 | 7 |
| BHP | 56.14 | 58.25 | 1.435 | 6 |
| GSK | 19.525 | 20.07 | 1.348 | 9 |
| DASH | 170.69 | 180.59 | 1.295 | 7 |
| MO | 77.1 | 79.215 | 1.207 | 7 |
| PG | 174.04 | 176.77 | 1.058 | 7 |
| REGN | 1013.73 | 1035.42 | 0.823 | 7 |
| BMY | 63.42 | 64.69 | 0.788 | 7 |
| VZ | 48.02 | 48.735 | 0.677 | 7 |
| WELL | 251.26 | 254.5 | 0.593 | 7 |
| IBN | 1652.0 | 1675.7 | 0.586 | 2 |
| VRTX | 536.27 | 546.17 | 0.484 | 7 |
| CHTR | 156.56 | 160.05 | 0.437 | 3 |
| CDW | 180.43 | 184.12 | 0.435 | 7 |
| AXON | 371.63 | 380.65 | 0.412 | 7 |
| SHOP | 143.665 | 147.07 | 0.391 | 7 |
| GILD | 171.7 | 173.31 | 0.383 | 7 |
| DIS | 131.64 | 132.94 | 0.37 | 7 |
| ADP | 317.42 | 319.76 | 0.364 | 6 |
| AMT | 187.35 | 188.855 | 0.32 | 7 |
| SPGI | 472.45 | 475.36 | 0.255 | 7 |
| SPOT | 636.04 | 639.26 | 0.166 | 7 |
| DHR | 232.47 | 233.28 | 0.141 | 7 |
| LLY | 1423.5 | 1428.55 | 0.13 | 3 |
| CVS | 83.5 | 83.76 | 0.094 | 7 |
| CSGP | 33.22 | 33.25 | 0.02 | 7 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.