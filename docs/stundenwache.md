# Stundenwache

Stand: 2026-12-08 · 233 Werte mit Stundendaten · erstellt 2026-12-08 16:28 UTC

> **Sitzung noch nicht abgeschlossen.** 206 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 2, 4, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| SYK | 307.26 | 306.7 | -0.059 | 1 |
| ROST | 195.78 | 195.64 | -0.019 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (17)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| LIN | 515.9 | 515.9282 | 0.003 | 0 |
| UBS | 37.56 | 37.62 | 0.073 | 0 |
| BLK | 1112.72 | 1115.99 | 0.106 | 0 |
| MCD | 281.4976 | 282.29 | 0.146 | 0 |
| COF | 173.685 | 174.47 | 0.16 | 0 |
| PBR | 45.24 | 45.57 | 0.191 | 0 |
| V | 432.25 | 433.9725 | 0.208 | 0 |
| PLD | 126.85 | 127.32 | 0.215 | 0 |
| HD | 347.8667 | 350.7 | 0.332 | 0 |
| BA | 160.52 | 162.535 | 0.385 | 0 |
| LMT | 613.3001 | 619.64 | 0.455 | 0 |
| SO | 94.85 | 95.53 | 0.477 | 0 |
| JPM | 305.4 | 309.085 | 0.488 | 0 |
| KO | 95.67 | 96.545 | 0.498 | 0 |
| DUK | 130.3 | 131.3 | 0.521 | 0 |
| MRK | 141.67 | 144.08 | 0.551 | 0 |
| SCHW | 89.34 | 92.05 | 1.183 | 0 |

## Swing-Hoch ueberwunden (26)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| CSCO | 97.24 | 117.8 | 4.602 | 2 |
| FTNT | 139.03 | 180.745 | 4.265 | 2 |
| PANW | 367.24 | 475.8 | 3.788 | 2 |
| IBM | 248.94 | 278.0 | 3.03 | 2 |
| CHTR | 156.56 | 180.755 | 2.658 | 2 |
| UL | 49.355 | 51.36 | 2.118 | 9 |
| RIO | 58.06 | 61.2 | 2.001 | 9 |
| GSK | 19.525 | 20.31 | 1.897 | 9 |
| CCEP | 118.8 | 122.41 | 1.54 | 2 |
| BHP | 56.14 | 58.1 | 1.333 | 7 |
| REGN | 1013.73 | 1045.74 | 1.197 | 2 |
| CMCSA | 26.19 | 26.99 | 0.993 | 2 |
| ADP | 317.42 | 321.71 | 0.685 | 2 |
| CSGP | 33.22 | 34.075 | 0.558 | 2 |
| AXON | 371.63 | 383.48 | 0.537 | 2 |
| DIS | 131.64 | 133.29 | 0.527 | 2 |
| CDW | 180.43 | 184.07 | 0.429 | 2 |
| LLY | 1423.5 | 1437.4351 | 0.363 | 2 |
| SPOT | 636.04 | 642.88 | 0.356 | 2 |
| IBN | 1652.0 | 1665.2 | 0.327 | 7 |
| VRSK | 206.66 | 208.235 | 0.24 | 2 |
| PFE | 28.92 | 29.055 | 0.226 | 2 |
| DHR | 232.47 | 233.43 | 0.174 | 2 |
| META | 655.75 | 659.18 | 0.129 | 2 |
| ABT | 107.58 | 107.78 | 0.069 | 2 |
| TMO | 710.0 | 710.64 | 0.035 | 2 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.