# Stundenwache

Stand: 2026-12-09 · 233 Werte mit Stundendaten · erstellt 2026-12-10 08:10 UTC

> **Sitzung noch nicht abgeschlossen.** 5 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 1, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (2)

Schluss unter dem juengsten Swing-Tief. Die Sequenz ist gerissen.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| ISRG | 414.83 | 412.81 | -0.143 | 3 |
| BNY | 143.0 | 142.43 | -0.138 | 3 |

## Tief zurueckerobert (1)

Im Tagesverlauf unter der Marke, am Ende darueber. Das ist der Fall, den die Tageskerze verschluckt.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| CM | 107.91 | 108.18 | 0.093 | 2 |

## Tief angetestet (22)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| CRM | 173.41 | 174.75 | 0.147 | 0 |
| GM | 82.4 | 83.08 | 0.255 | 0 |
| PFE | 28.22 | 28.375 | 0.256 | 0 |
| TTE | 80.53 | 80.88 | 0.268 | 0 |
| COST | 1075.37 | 1081.25 | 0.319 | 0 |
| BNS | 82.0 | 82.68 | 0.356 | 0 |
| TMO | 688.77 | 696.42 | 0.397 | 0 |
| MNST | 43.62 | 44.09 | 0.433 | 0 |
| USB | 54.72 | 55.365 | 0.435 | 0 |
| WFC | 78.32 | 79.345 | 0.483 | 0 |
| LRCX | 183.86 | 191.69 | 0.486 | 0 |
| CVX | 210.55 | 212.38 | 0.489 | 0 |
| UPS | 112.36 | 113.8 | 0.528 | 0 |
| ADI | 332.11 | 345.575 | 0.56 | 0 |
| XOM | 161.66 | 163.31 | 0.567 | 0 |
| CVS | 82.27 | 83.74 | 0.588 | 0 |
| KLAC | 136.87 | 143.54 | 0.611 | 0 |
| TJX | 135.17 | 137.61 | 0.664 | 0 |
| KDP | 33.53 | 34.18 | 0.698 | 0 |
| NXPI | 250.14 | 262.19 | 0.766 | 0 |
| EXC | 44.59 | 45.17 | 0.81 | 0 |
| AEP | 124.46 | 127.69 | 1.519 | 0 |

## Swing-Hoch ueberwunden (23)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| CSCO | 97.24 | 120.58 | 4.999 | 7 |
| FTNT | 139.03 | 175.79 | 3.633 | 7 |
| IBM | 248.94 | 283.63 | 3.297 | 7 |
| CHTR | 156.56 | 182.16 | 2.658 | 7 |
| RIO | 58.06 | 61.81 | 2.35 | 9 |
| AXON | 371.63 | 409.93 | 1.691 | 7 |
| UL | 49.355 | 50.86 | 1.675 | 9 |
| REGN | 1013.73 | 1052.8 | 1.419 | 7 |
| CCEP | 118.8 | 121.82 | 1.276 | 7 |
| CMCSA | 26.19 | 27.16 | 1.146 | 7 |
| GSK | 19.525 | 19.99 | 1.135 | 9 |
| SNPS | 433.8 | 457.32 | 1.049 | 7 |
| ABNB | 185.76 | 189.52 | 0.656 | 7 |
| SPOT | 636.04 | 648.35 | 0.647 | 7 |
| DIS | 131.64 | 133.145 | 0.539 | 7 |
| GE | 341.97 | 346.09 | 0.423 | 6 |
| BKNG | 153.27 | 155.46 | 0.42 | 7 |
| PLTR | 184.885 | 188.48 | 0.384 | 7 |
| CSGP | 33.22 | 33.68 | 0.289 | 7 |
| VRSK | 206.66 | 208.56 | 0.287 | 7 |
| IBN | 1652.0 | 1660.4 | 0.207 | 5 |
| V | 438.12 | 439.78 | 0.197 | 7 |
| BHP | 58.54 | 58.57 | 0.022 | 6 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.