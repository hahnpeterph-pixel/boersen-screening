# Stundenwache

Stand: 2026-12-04 · 233 Werte mit Stundendaten · erstellt 2026-12-05 03:40 UTC

> **Sitzung noch nicht abgeschlossen.** 3 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| NKE | 35.18 | 34.76 | -0.24 | 3 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (8)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| PLTR | 176.822 | 177.82 | 0.107 | 0 |
| AXP | 308.18 | 309.02 | 0.12 | 0 |
| GE | 335.42 | 336.78 | 0.148 | 0 |
| PDD | 83.28 | 83.91 | 0.203 | 0 |
| BAC | 46.4 | 46.74 | 0.291 | 0 |
| XOM | 160.69 | 162.27 | 0.464 | 0 |
| HDB | 850.1 | 862.1 | 0.564 | 0 |
| DXCM | 70.04 | 72.515 | 0.674 | 0 |

## Swing-Hoch ueberwunden (58)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| FTNT | 139.03 | 178.27 | 4.697 | 7 |
| TM | 3115.0 | 3461.0 | 4.613 | 7 |
| PANW | 367.24 | 466.61 | 3.731 | 7 |
| CSCO | 97.24 | 109.48 | 3.069 | 7 |
| BIIB | 269.89 | 301.47 | 2.76 | 7 |
| ZS | 247.9 | 296.94 | 2.51 | 7 |
| NEM | 102.07 | 114.42 | 2.508 | 7 |
| IBM | 248.94 | 270.54 | 2.391 | 7 |
| UPS | 113.24 | 119.08 | 2.236 | 7 |
| RIO | 58.06 | 61.84 | 2.154 | 9 |
| RTX | 197.71 | 206.26 | 2.006 | 7 |
| UL | 49.355 | 51.1 | 1.783 | 9 |
| AZN | 141.46 | 146.0 | 1.538 | 9 |
| PCAR | 108.85 | 113.71 | 1.415 | 7 |
| NVS | 130.0 | 133.26 | 1.276 | 9 |
| GSK | 19.525 | 20.07 | 1.269 | 9 |
| MO | 77.1 | 79.28 | 1.24 | 7 |
| CM | 105.85 | 109.48 | 1.226 | 7 |
| HON | 224.66 | 232.67 | 1.104 | 7 |
| ACN | 245.13 | 256.69 | 1.069 | 7 |
| NEE | 85.87 | 87.42 | 1.06 | 7 |
| CVS | 83.5 | 86.05 | 0.948 | 7 |
| CCEP | 118.8 | 120.96 | 0.939 | 7 |
| BMY | 63.42 | 64.88 | 0.871 | 7 |
| AMGN | 474.0 | 485.25 | 0.846 | 7 |
| GILD | 171.7 | 174.92 | 0.747 | 7 |
| GD | 371.94 | 377.09 | 0.738 | 7 |
| AEP | 128.23 | 129.7 | 0.719 | 7 |
| SNDK | 94.51 | 102.5 | 0.702 | 7 |
| PG | 174.04 | 175.9 | 0.687 | 7 |
| CRWD | 256.73 | 267.31 | 0.623 | 7 |
| BHP | 56.14 | 57.09 | 0.594 | 7 |
| CTSH | 64.54 | 66.02 | 0.59 | 7 |
| WELL | 251.26 | 254.19 | 0.544 | 7 |
| LMT | 619.5 | 627.28 | 0.534 | 7 |
| VRTX | 536.27 | 547.27 | 0.525 | 7 |
| NXPI | 260.43 | 268.46 | 0.509 | 7 |
| PM | 188.26 | 190.61 | 0.45 | 7 |
| VZ | 48.02 | 48.445 | 0.411 | 7 |
| CDW | 180.43 | 183.95 | 0.41 | 7 |
| SKHY | 1212000.0 | 1249000.0 | 0.387 | 6 |
| FAST | 53.97 | 54.325 | 0.278 | 7 |
| IBN | 1652.0 | 1663.0 | 0.271 | 7 |
| UNP | 300.6 | 302.2 | 0.247 | 7 |
| ADP | 317.42 | 318.93 | 0.238 | 6 |
| COST | 1101.3 | 1105.14 | 0.211 | 7 |
| SO | 95.5 | 95.81 | 0.21 | 7 |
| REGN | 1013.73 | 1018.88 | 0.194 | 6 |
| DE | 665.99 | 670.17 | 0.174 | 7 |
| CSGP | 33.22 | 33.445 | 0.15 | 7 |
| CL | 98.86 | 99.07 | 0.101 | 4 |
| DASH | 170.69 | 171.38 | 0.096 | 7 |
| AMT | 187.35 | 187.78 | 0.093 | 1 |
| ROP | 492.01 | 492.43 | 0.036 | 7 |
| NVO | 285.95 | 286.2 | 0.034 | 7 |
| DHR | 232.47 | 232.6 | 0.023 | 1 |
| LOW | 239.45 | 239.54 | 0.015 | 7 |
| DUK | 132.13 | 132.15 | 0.01 | 2 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.