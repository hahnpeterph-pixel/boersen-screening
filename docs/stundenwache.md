# Stundenwache

Stand: 2026-12-30 · 233 Werte mit Stundendaten · erstellt 2026-12-31 02:39 UTC

> **Sitzung noch nicht abgeschlossen.** 4 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 1, 2, 4, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| CRM | 153.9 | 152.93 | -0.203 | 3 |

## Tief zurueckerobert (1)

Im Tagesverlauf unter der Marke, am Ende darueber. Das ist der Fall, den die Tageskerze verschluckt.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| GEV | 805.01 | 806.675 | 0.056 | 6 |

## Tief angetestet (19)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| PEP | 138.78 | 138.79 | 0.004 | 0 |
| NEE | 83.03 | 83.11 | 0.06 | 0 |
| ENB | 49.24 | 49.3 | 0.075 | 0 |
| WFC | 78.33 | 78.47 | 0.091 | 0 |
| AMT | 196.39 | 196.72 | 0.099 | 0 |
| FDX | 310.13 | 310.73 | 0.102 | 0 |
| KDP | 32.98 | 33.07 | 0.116 | 0 |
| CVS | 79.49 | 79.69 | 0.124 | 0 |
| EXC | 43.5 | 43.585 | 0.129 | 0 |
| QCOM | 159.39 | 160.34 | 0.145 | 0 |
| AMAT | 288.44 | 291.26 | 0.17 | 0 |
| ON | 65.94 | 66.485 | 0.173 | 0 |
| EQIX | 1060.79 | 1064.84 | 0.179 | 0 |
| ADI | 351.49 | 354.42 | 0.222 | 0 |
| LULU | 97.07 | 97.86 | 0.23 | 0 |
| BLK | 1116.58 | 1121.6801 | 0.231 | 0 |
| GS | 798.75 | 803.03 | 0.251 | 0 |
| ETN | 327.91 | 331.15 | 0.34 | 0 |
| SNPS | 405.22 | 411.41 | 0.343 | 0 |

## Swing-Hoch ueberwunden (46)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| PSX | 239.98 | 260.11 | 3.063 | 7 |
| CSCO | 124.49 | 137.33 | 2.899 | 7 |
| UL | 49.355 | 51.01 | 2.348 | 9 |
| BTI | 44.7 | 45.73 | 1.487 | 9 |
| ABT | 108.47 | 111.43 | 1.313 | 7 |
| FTNT | 204.5 | 214.79 | 1.238 | 7 |
| BBVA | 21.41 | 21.84 | 1.132 | 9 |
| CB | 358.27 | 364.2 | 1.118 | 7 |
| UBS | 37.56 | 38.26 | 1.072 | 9 |
| DXCM | 80.04 | 81.99 | 1.008 | 7 |
| PAYX | 111.28 | 114.26 | 0.981 | 7 |
| BNS | 79.51 | 80.54 | 0.981 | 7 |
| ADP | 315.32 | 321.41 | 0.968 | 7 |
| ZS | 293.87 | 304.55 | 0.854 | 7 |
| GSK | 18.975 | 19.235 | 0.811 | 9 |
| PANW | 506.91 | 522.9 | 0.78 | 7 |
| EQNR | 388.7 | 395.2 | 0.778 | 8 |
| NET | 400.31 | 417.02 | 0.766 | 7 |
| TTE | 79.57 | 80.71 | 0.758 | 9 |
| CPRT | 33.09 | 33.67 | 0.717 | 7 |
| SNY | 99.55 | 100.48 | 0.68 | 9 |
| SHEL | 38.43 | 38.925 | 0.662 | 9 |
| PGR | 229.28 | 231.64 | 0.617 | 7 |
| MCK | 1095.08 | 1105.24 | 0.541 | 7 |
| SNOW | 300.486 | 306.85 | 0.512 | 7 |
| PLTR | 209.55 | 212.81 | 0.45 | 6 |
| BP | 5.704 | 5.764 | 0.434 | 9 |
| TMO | 717.64 | 724.67 | 0.428 | 7 |
| DDOG | 198.0 | 202.43 | 0.424 | 7 |
| MAR | 405.34 | 408.375 | 0.404 | 7 |
| SMFG | 2973.0 | 2997.0 | 0.379 | 7 |
| MFG | 7559.0 | 7629.0 | 0.338 | 7 |
| MPC | 372.94 | 376.09 | 0.292 | 7 |
| BMO | 147.55 | 148.2 | 0.28 | 7 |
| MO | 76.8 | 77.225 | 0.269 | 7 |
| MRNA | 255.08 | 259.79 | 0.248 | 7 |
| AZN | 138.12 | 138.6 | 0.208 | 9 |
| WDAY | 167.94 | 168.64 | 0.159 | 7 |
| TRV | 384.42 | 385.45 | 0.157 | 7 |
| IBM | 284.37 | 285.54 | 0.154 | 4 |
| ANET | 231.83 | 233.26 | 0.152 | 7 |
| TSM | 2140.0 | 2150.0 | 0.151 | 2 |
| SAN | 10.748 | 10.776 | 0.144 | 9 |
| CDW | 188.86 | 189.69 | 0.139 | 6 |
| CNQ | 46.25 | 46.3 | 0.05 | 7 |
| VLO | 374.95 | 374.98 | 0.003 | 1 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.