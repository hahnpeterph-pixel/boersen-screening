# Stundenwache

Stand: 2026-12-03 · 233 Werte mit Stundendaten · erstellt 2026-12-03 20:15 UTC

> **Sitzung noch nicht abgeschlossen.** 206 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| FANG | 181.86 | 181.79 | -0.014 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (14)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| COP | 137.38 | 137.675 | 0.083 | 0 |
| BNY | 147.63 | 148.025 | 0.107 | 0 |
| CNQ | 46.99 | 47.185 | 0.146 | 0 |
| XOM | 161.06 | 161.635 | 0.167 | 0 |
| MDT | 92.01 | 92.6951 | 0.274 | 0 |
| MSTR | 69.32 | 71.94 | 0.316 | 0 |
| SPG | 228.3098 | 229.88 | 0.398 | 0 |
| MA | 657.2 | 663.255 | 0.449 | 0 |
| ABT | 100.41 | 102.07 | 0.562 | 0 |
| ENB | 48.17 | 48.615 | 0.574 | 0 |
| MMM | 189.655 | 192.065 | 0.584 | 0 |
| CL | 97.05 | 98.26 | 0.586 | 0 |
| RY | 182.47 | 185.5 | 0.703 | 0 |
| NOW | 83.985 | 87.43 | 0.775 | 0 |

## Swing-Hoch ueberwunden (70)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| TM | 3115.0 | 3423.0 | 4.118 | 7 |
| PANW | 367.24 | 463.42 | 3.628 | 6 |
| FTNT | 139.03 | 166.81 | 3.574 | 6 |
| IBM | 248.94 | 275.8 | 3.167 | 6 |
| BIIB | 269.89 | 302.955 | 3.131 | 6 |
| CSCO | 97.24 | 109.63 | 2.884 | 6 |
| ZS | 247.9 | 302.82 | 2.857 | 6 |
| SHEL | 35.88 | 37.715 | 2.745 | 9 |
| RIO | 58.06 | 61.74 | 2.171 | 9 |
| UPS | 113.24 | 118.69 | 2.122 | 6 |
| NEM | 102.07 | 111.28 | 1.931 | 6 |
| HON | 224.66 | 238.32 | 1.92 | 6 |
| GE | 323.51 | 340.785 | 1.899 | 6 |
| RTX | 197.71 | 205.675 | 1.889 | 6 |
| MUFG | 3178.0 | 3360.0 | 1.73 | 7 |
| DDOG | 173.735 | 193.75 | 1.727 | 6 |
| EMR | 161.22 | 170.79 | 1.627 | 6 |
| TSLA | 393.83 | 425.145 | 1.62 | 6 |
| NXPI | 260.43 | 285.0 | 1.607 | 6 |
| NET | 338.066 | 375.855 | 1.562 | 6 |
| PH | 921.29 | 963.455 | 1.541 | 6 |
| GEV | 778.984 | 848.32 | 1.496 | 6 |
| CAT | 560.0 | 597.105 | 1.438 | 6 |
| SKHY | 1212000.0 | 1328000.0 | 1.289 | 6 |
| PCAR | 108.85 | 113.18 | 1.285 | 6 |
| ANET | 187.48 | 202.77 | 1.139 | 6 |
| UL | 49.355 | 50.4 | 1.113 | 9 |
| AEP | 128.23 | 130.48 | 1.108 | 6 |
| NEE | 85.87 | 87.465 | 1.107 | 6 |
| CM | 105.85 | 109.01 | 1.086 | 6 |
| APH | 77.94 | 82.475 | 1.075 | 6 |
| GLW | 112.0 | 120.66 | 1.049 | 6 |
| WDC | 308.28 | 333.885 | 0.986 | 6 |
| ETN | 342.5 | 357.76 | 0.956 | 6 |
| TSM | 2230.0 | 2325.0 | 0.93 | 5 |
| CRWD | 256.73 | 272.68 | 0.922 | 6 |
| SCCO | 146.28 | 152.9396 | 0.87 | 6 |
| GSK | 19.525 | 19.885 | 0.844 | 9 |
| PLTR | 175.41 | 182.98 | 0.815 | 6 |
| CCEP | 118.8 | 120.62 | 0.811 | 6 |
| BHP | 56.14 | 57.41 | 0.781 | 7 |
| AZN | 141.46 | 143.64 | 0.757 | 9 |
| ILMN | 208.77 | 216.54 | 0.755 | 6 |
| SNDK | 94.51 | 102.3299 | 0.682 | 6 |
| MU | 720.69 | 763.99 | 0.646 | 6 |
| CEG | 257.5 | 264.91 | 0.617 | 6 |
| CVS | 83.5 | 85.13 | 0.595 | 6 |
| MRVL | 155.57 | 162.78 | 0.525 | 6 |
| SNOW | 278.28 | 287.22 | 0.521 | 6 |
| MCHP | 64.72 | 66.6 | 0.5 | 5 |
| DASH | 170.69 | 173.87 | 0.441 | 6 |
| SO | 95.5 | 96.07 | 0.371 | 6 |
| UNP | 300.6 | 302.97 | 0.36 | 6 |
| GD | 371.94 | 374.33 | 0.351 | 6 |
| AMGN | 474.0 | 478.515 | 0.349 | 6 |
| ASML | 1240.4 | 1263.8 | 0.346 | 3 |
| GFS | 40.19 | 40.985 | 0.335 | 6 |
| SNY | 99.87 | 100.96 | 0.334 | 9 |
| AMD | 477.75 | 491.215 | 0.31 | 5 |
| KLAC | 150.86 | 154.15 | 0.299 | 6 |
| NVS | 130.0 | 130.74 | 0.291 | 9 |
| NVO | 285.95 | 288.1 | 0.284 | 8 |
| PG | 174.04 | 174.69 | 0.239 | 4 |
| ACN | 245.13 | 247.41 | 0.226 | 5 |
| CDW | 180.43 | 182.065 | 0.198 | 5 |
| GILD | 171.7 | 172.45 | 0.181 | 6 |
| LRCX | 208.42 | 210.92 | 0.152 | 5 |
| CTSH | 64.54 | 64.675 | 0.056 | 5 |
| DELL | 379.03 | 379.72 | 0.02 | 4 |
| LMT | 619.5 | 619.52 | 0.001 | 4 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.