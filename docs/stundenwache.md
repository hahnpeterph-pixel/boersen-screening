# Stundenwache

Stand: 2026-11-30 · 233 Werte mit Stundendaten · erstellt 2026-12-01 10:52 UTC

> **Sitzung noch nicht abgeschlossen.** 20 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 3, 5, 6, 7). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (1)

Schluss unter dem juengsten Swing-Tief. Die Sequenz ist gerissen.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| GSK | 18.91 | 18.905 | -0.013 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (8)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| BAC | 48.55 | 48.595 | 0.043 | 0 |
| WFC | 81.22 | 81.365 | 0.076 | 0 |
| CSGP | 33.21 | 33.325 | 0.087 | 0 |
| CL | 98.26 | 98.65 | 0.196 | 0 |
| CB | 375.73 | 377.195 | 0.233 | 0 |
| PAYX | 114.56 | 115.26 | 0.243 | 0 |
| DXCM | 81.47 | 82.52 | 0.388 | 0 |
| MCK | 1066.27 | 1075.98 | 0.429 | 0 |

## Swing-Hoch ueberwunden (52)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| TM | 3115.0 | 3446.0 | 4.267 | 7 |
| DIS | 120.44 | 128.59 | 2.501 | 7 |
| HDB | 821.0 | 868.05 | 2.284 | 7 |
| AXON | 320.17 | 366.35 | 2.186 | 7 |
| SHEL | 35.88 | 37.165 | 2.138 | 3 |
| PANW | 367.24 | 403.755 | 1.632 | 7 |
| NET | 304.0 | 331.55 | 1.254 | 7 |
| LOW | 228.7 | 236.63 | 1.253 | 7 |
| SAN | 10.612 | 10.942 | 1.103 | 3 |
| RIO | 58.06 | 59.84 | 1.081 | 3 |
| MFG | 7784.0 | 8127.0 | 1.073 | 7 |
| TSLA | 393.83 | 413.465 | 1.001 | 7 |
| MUFG | 3178.0 | 3279.0 | 0.999 | 7 |
| SMFG | 3059.0 | 3154.0 | 0.962 | 7 |
| NFLX | 59.72 | 61.53 | 0.922 | 7 |
| GE | 323.51 | 331.81 | 0.841 | 7 |
| SNOW | 278.28 | 291.29 | 0.804 | 7 |
| TTWO | 225.69 | 237.68 | 0.798 | 7 |
| FTNT | 139.03 | 144.33 | 0.796 | 7 |
| GILD | 171.7 | 175.06 | 0.79 | 7 |
| GOOGL | 285.14 | 294.78 | 0.776 | 7 |
| ZS | 247.9 | 260.48 | 0.774 | 7 |
| APP | 390.56 | 408.78 | 0.768 | 7 |
| HD | 349.73 | 355.97 | 0.734 | 7 |
| NEM | 102.07 | 105.54 | 0.69 | 7 |
| UBS | 38.17 | 38.75 | 0.657 | 3 |
| SKHY | 1212000.0 | 1270000.0 | 0.632 | 6 |
| TSM | 2230.0 | 2290.0 | 0.589 | 5 |
| MDB | 317.0 | 328.28 | 0.581 | 7 |
| HON | 224.66 | 228.18 | 0.552 | 7 |
| FANG | 180.12 | 182.83 | 0.539 | 7 |
| C | 115.37 | 117.055 | 0.524 | 7 |
| WDC | 308.28 | 321.93 | 0.512 | 7 |
| CAT | 560.0 | 572.1 | 0.437 | 7 |
| CVX | 210.13 | 212.02 | 0.426 | 7 |
| BKR | 47.18 | 47.87 | 0.414 | 7 |
| ILMN | 208.77 | 213.01 | 0.391 | 7 |
| PH | 921.29 | 930.64 | 0.339 | 7 |
| APH | 77.94 | 79.23 | 0.294 | 6 |
| ABNB | 176.16 | 178.04 | 0.291 | 6 |
| ON | 67.01 | 68.24 | 0.274 | 7 |
| EMR | 161.22 | 162.65 | 0.262 | 7 |
| RTX | 197.71 | 198.92 | 0.262 | 7 |
| CSCO | 97.24 | 98.06 | 0.208 | 7 |
| COP | 137.73 | 138.47 | 0.203 | 7 |
| STX | 554.4 | 563.54 | 0.188 | 7 |
| UL | 49.355 | 49.49 | 0.146 | 3 |
| UPS | 113.24 | 113.55 | 0.123 | 3 |
| BLK | 1159.87 | 1163.03 | 0.101 | 7 |
| MO | 76.23 | 76.39 | 0.096 | 3 |
| JPM | 321.61 | 322.17 | 0.076 | 7 |
| CVS | 82.31 | 82.48 | 0.06 | 4 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.