# Stundenwache

Stand: 2026-12-02 · 233 Werte mit Stundendaten · erstellt 2026-12-03 04:47 UTC

> **Sitzung noch nicht abgeschlossen.** 13 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 2, 3, 4, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| BAC | 48.55 | 48.51 | -0.038 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (9)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| CPRT | 29.61 | 29.665 | 0.051 | 0 |
| TXN | 283.91 | 284.85 | 0.053 | 0 |
| MCHP | 61.2 | 61.83 | 0.174 | 0 |
| COF | 182.02 | 182.89 | 0.178 | 0 |
| ASML | 1187.6 | 1205.6 | 0.27 | 0 |
| CTAS | 222.29 | 223.67 | 0.304 | 0 |
| LIN | 518.59 | 523.245 | 0.496 | 0 |
| MSFT | 468.07 | 476.73 | 0.553 | 0 |
| BNS | 80.8 | 84.145 | 1.746 | 0 |

## Swing-Hoch ueberwunden (80)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| TM | 3115.0 | 3424.0 | 4.128 | 5 |
| SHEL | 35.88 | 38.18 | 3.401 | 9 |
| DIS | 120.44 | 131.36 | 3.196 | 7 |
| UPS | 113.24 | 117.76 | 1.708 | 7 |
| HON | 224.66 | 236.28 | 1.66 | 7 |
| MUFG | 3178.0 | 3350.0 | 1.635 | 5 |
| PANW | 367.24 | 404.59 | 1.629 | 7 |
| TSLA | 393.83 | 424.49 | 1.565 | 7 |
| SKHY | 1212000.0 | 1351000.0 | 1.556 | 5 |
| FANG | 180.12 | 187.83 | 1.536 | 7 |
| GE | 323.51 | 338.18 | 1.503 | 7 |
| RIO | 58.06 | 60.43 | 1.426 | 9 |
| SAN | 10.612 | 11.034 | 1.396 | 9 |
| RTX | 197.71 | 203.75 | 1.362 | 7 |
| FTNT | 139.03 | 147.86 | 1.34 | 7 |
| APP | 390.56 | 422.17 | 1.334 | 7 |
| ABNB | 176.16 | 184.34 | 1.326 | 7 |
| BKR | 47.18 | 49.215 | 1.323 | 7 |
| NEM | 102.07 | 108.26 | 1.291 | 7 |
| SNOW | 278.28 | 298.64 | 1.264 | 7 |
| DDOG | 173.735 | 188.02 | 1.252 | 7 |
| PH | 921.29 | 955.39 | 1.229 | 7 |
| CVX | 210.13 | 215.68 | 1.224 | 7 |
| ODFL | 177.14 | 184.07 | 1.213 | 7 |
| C | 115.37 | 119.175 | 1.153 | 7 |
| EMR | 161.22 | 167.77 | 1.126 | 7 |
| CSCO | 97.24 | 101.4605 | 1.101 | 7 |
| NEE | 85.87 | 87.485 | 1.078 | 7 |
| TTWO | 225.69 | 240.28 | 1.069 | 7 |
| ZS | 247.9 | 265.23 | 1.036 | 7 |
| UL | 49.355 | 50.32 | 1.033 | 9 |
| AEP | 128.23 | 130.315 | 1.027 | 7 |
| CSX | 51.5 | 52.59 | 1.022 | 7 |
| CAT | 560.0 | 586.17 | 1.002 | 7 |
| REGN | 972.24 | 999.09 | 0.962 | 7 |
| AZN | 141.46 | 144.14 | 0.948 | 4 |
| PLTR | 175.41 | 183.87 | 0.905 | 7 |
| APH | 77.94 | 81.89 | 0.886 | 7 |
| TSM | 2230.0 | 2320.0 | 0.884 | 4 |
| GEV | 778.984 | 818.53 | 0.843 | 7 |
| ANET | 187.48 | 198.89 | 0.832 | 7 |
| COP | 137.73 | 140.69 | 0.828 | 7 |
| BHP | 56.14 | 57.48 | 0.824 | 6 |
| DASH | 170.69 | 175.625 | 0.678 | 7 |
| AMGN | 474.0 | 482.52 | 0.67 | 7 |
| ILMN | 208.77 | 215.49 | 0.624 | 7 |
| ON | 67.01 | 69.77 | 0.623 | 7 |
| TMUS | 171.01 | 173.64 | 0.612 | 7 |
| GILD | 171.7 | 174.25 | 0.609 | 7 |
| HSBC | 12.81 | 12.994 | 0.598 | 9 |
| ETN | 342.5 | 352.1 | 0.593 | 7 |
| WDC | 308.28 | 323.01 | 0.562 | 7 |
| SCCO | 146.28 | 150.6 | 0.553 | 7 |
| IBM | 248.94 | 252.67 | 0.531 | 7 |
| STX | 554.4 | 577.43 | 0.486 | 7 |
| JPM | 321.61 | 325.15 | 0.471 | 7 |
| GLW | 112.0 | 115.76 | 0.448 | 7 |
| UNP | 300.6 | 303.52 | 0.438 | 7 |
| ENB | 48.39 | 48.715 | 0.423 | 7 |
| GS | 834.54 | 846.95 | 0.418 | 7 |
| BMY | 62.38 | 63.09 | 0.416 | 7 |
| SNY | 99.87 | 101.06 | 0.375 | 9 |
| SPOT | 628.0 | 635.11 | 0.364 | 7 |
| NVS | 130.0 | 130.8 | 0.317 | 3 |
| CEG | 257.5 | 261.15 | 0.299 | 6 |
| MA | 669.26 | 672.94 | 0.272 | 7 |
| CVS | 83.5 | 84.225 | 0.262 | 3 |
| ING | 27.975 | 28.155 | 0.262 | 4 |
| BLK | 1159.87 | 1167.97 | 0.254 | 7 |
| SO | 95.5 | 95.91 | 0.253 | 6 |
| V | 430.99 | 433.16 | 0.25 | 7 |
| BMO | 161.74 | 162.76 | 0.243 | 3 |
| NXPI | 260.43 | 263.45 | 0.213 | 7 |
| VRTX | 536.27 | 539.88 | 0.18 | 2 |
| MO | 77.1 | 77.35 | 0.148 | 4 |
| PG | 174.04 | 174.36 | 0.116 | 3 |
| META | 643.91 | 646.52 | 0.109 | 4 |
| PCAR | 108.85 | 109.18 | 0.105 | 7 |
| ROP | 487.68 | 488.57 | 0.087 | 6 |
| AMZN | 262.48 | 262.56 | 0.008 | 1 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.