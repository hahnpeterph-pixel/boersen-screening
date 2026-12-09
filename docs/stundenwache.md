# Stundenwache

Stand: 2026-12-08 · 233 Werte mit Stundendaten · erstellt 2026-12-09 04:04 UTC

> **Sitzung noch nicht abgeschlossen.** 12 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 1, 3, 4, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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

## Tief angetestet (20)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| ADI | 336.85 | 338.12 | 0.053 | 0 |
| ORLY | 89.85 | 90.07 | 0.099 | 0 |
| ON | 61.7 | 62.22 | 0.117 | 0 |
| XEL | 79.57 | 79.75 | 0.149 | 0 |
| TJX | 136.18 | 136.87 | 0.153 | 0 |
| PCAR | 109.77 | 110.47 | 0.205 | 0 |
| ODFL | 173.04 | 174.48 | 0.22 | 0 |
| GM | 82.86 | 83.7 | 0.307 | 0 |
| SCCO | 146.2 | 148.45 | 0.323 | 0 |
| AMT | 185.21 | 186.81 | 0.362 | 0 |
| COP | 135.47 | 136.75 | 0.379 | 0 |
| SYK | 301.7 | 305.72 | 0.408 | 0 |
| GS | 791.25 | 805.89 | 0.514 | 0 |
| SHOP | 146.202 | 150.84 | 0.543 | 0 |
| PLD | 126.72 | 128.08 | 0.61 | 0 |
| SPGI | 471.55 | 478.53 | 0.661 | 0 |
| BLK | 1112.38 | 1134.5 | 0.712 | 0 |
| WDAY | 169.63 | 176.39 | 0.829 | 0 |
| AXP | 302.41 | 309.88 | 1.042 | 0 |
| SCHW | 89.34 | 94.16 | 2.055 | 0 |

## Swing-Hoch ueberwunden (26)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| FTNT | 139.03 | 184.55 | 4.519 | 7 |
| CSCO | 97.24 | 117.01 | 4.281 | 7 |
| IBM | 248.94 | 286.22 | 3.68 | 7 |
| PANW | 367.24 | 471.09 | 3.6 | 7 |
| CHTR | 156.56 | 178.36 | 2.355 | 7 |
| UL | 49.355 | 51.335 | 2.092 | 9 |
| RIO | 58.06 | 61.26 | 2.04 | 9 |
| GSK | 19.525 | 20.3 | 1.873 | 9 |
| REGN | 1013.73 | 1059.0 | 1.634 | 7 |
| CCEP | 118.8 | 122.36 | 1.519 | 7 |
| CMCSA | 26.19 | 27.32 | 1.372 | 7 |
| AXON | 371.63 | 397.45 | 1.17 | 7 |
| CSGP | 33.22 | 34.58 | 0.871 | 7 |
| ADP | 317.42 | 322.7 | 0.841 | 6 |
| VRSK | 206.66 | 210.8 | 0.615 | 7 |
| DHR | 232.47 | 235.59 | 0.548 | 7 |
| SPOT | 636.04 | 646.43 | 0.54 | 7 |
| IBN | 1652.0 | 1672.0 | 0.498 | 1 |
| DIS | 131.64 | 133.07 | 0.457 | 7 |
| CDW | 180.43 | 184.06 | 0.428 | 7 |
| MAR | 429.39 | 432.09 | 0.339 | 5 |
| AAPL | 352.31 | 354.03 | 0.23 | 4 |
| TMO | 710.0 | 713.92 | 0.213 | 7 |
| META | 655.75 | 660.37 | 0.174 | 7 |
| ABT | 107.58 | 107.69 | 0.037 | 7 |
| MCK | 1083.6801 | 1084.28 | 0.026 | 6 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.