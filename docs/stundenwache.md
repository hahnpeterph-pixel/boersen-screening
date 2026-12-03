# Stundenwache

Stand: 2026-12-03 · 233 Werte mit Stundendaten · erstellt 2026-12-03 21:38 UTC

> **Sitzung noch nicht abgeschlossen.** 3 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (0)

Keine.

## Tief zurueckerobert (1)

Im Tagesverlauf unter der Marke, am Ende darueber. Das ist der Fall, den die Tageskerze verschluckt.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| NKE | 35.18 | 36.05 | 0.517 | 1 |

## Tief angetestet (14)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| COP | 137.38 | 137.51 | 0.037 | 0 |
| CNQ | 46.99 | 47.06 | 0.052 | 0 |
| XOM | 161.06 | 161.36 | 0.087 | 0 |
| BNY | 147.62 | 148.01 | 0.106 | 0 |
| MSTR | 69.32 | 70.93 | 0.194 | 0 |
| MMM | 189.655 | 190.97 | 0.319 | 0 |
| MDT | 92.01 | 92.97 | 0.384 | 0 |
| ENB | 48.17 | 48.47 | 0.387 | 0 |
| SPG | 228.3098 | 230.47 | 0.546 | 0 |
| ABT | 100.41 | 102.09 | 0.569 | 0 |
| CL | 97.05 | 98.46 | 0.683 | 0 |
| MA | 657.2 | 666.83 | 0.714 | 0 |
| NOW | 83.985 | 87.76 | 0.85 | 0 |
| RY | 182.47 | 187.4 | 1.144 | 0 |

## Swing-Hoch ueberwunden (68)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| TM | 3115.0 | 3423.0 | 4.115 | 7 |
| PANW | 367.24 | 461.965 | 3.574 | 7 |
| BIIB | 269.89 | 308.12 | 3.499 | 7 |
| FTNT | 139.03 | 164.46 | 3.272 | 7 |
| IBM | 248.94 | 274.8 | 3.046 | 7 |
| ZS | 247.9 | 302.91 | 2.862 | 7 |
| CSCO | 97.24 | 109.08 | 2.756 | 7 |
| SHEL | 35.88 | 37.715 | 2.745 | 9 |
| UPS | 113.24 | 119.13 | 2.262 | 7 |
| RIO | 58.06 | 61.74 | 2.171 | 9 |
| NEM | 102.07 | 110.85 | 1.841 | 7 |
| RTX | 197.71 | 205.43 | 1.831 | 7 |
| HON | 224.66 | 237.3 | 1.776 | 7 |
| GE | 323.51 | 339.46 | 1.747 | 7 |
| MUFG | 3178.0 | 3360.0 | 1.73 | 7 |
| NXPI | 260.43 | 286.91 | 1.714 | 7 |
| TSLA | 393.83 | 424.655 | 1.594 | 7 |
| NET | 338.066 | 373.55 | 1.466 | 7 |
| DDOG | 173.735 | 190.62 | 1.457 | 7 |
| PH | 921.29 | 960.63 | 1.438 | 7 |
| CAT | 560.0 | 596.1 | 1.399 | 7 |
| EMR | 161.22 | 169.45 | 1.399 | 7 |
| GEV | 778.984 | 841.94 | 1.359 | 7 |
| SKHY | 1212000.0 | 1328000.0 | 1.289 | 6 |
| PCAR | 108.85 | 113.13 | 1.27 | 7 |
| UL | 49.355 | 50.4 | 1.113 | 9 |
| NEE | 85.87 | 87.47 | 1.11 | 7 |
| CM | 105.85 | 108.865 | 1.036 | 7 |
| AEP | 128.23 | 130.32 | 1.029 | 7 |
| ANET | 187.48 | 201.11 | 1.016 | 7 |
| APH | 77.94 | 82.09 | 0.984 | 7 |
| CCEP | 118.8 | 120.98 | 0.96 | 7 |
| TSM | 2230.0 | 2325.0 | 0.93 | 5 |
| GLW | 112.0 | 119.64 | 0.925 | 7 |
| ILMN | 208.77 | 217.73 | 0.87 | 7 |
| CRWD | 256.73 | 271.58 | 0.859 | 7 |
| ETN | 342.5 | 356.03 | 0.847 | 7 |
| GSK | 19.525 | 19.885 | 0.844 | 9 |
| WDC | 308.28 | 329.78 | 0.828 | 7 |
| SCCO | 146.28 | 152.26 | 0.781 | 7 |
| BHP | 56.14 | 57.41 | 0.781 | 7 |
| AZN | 141.46 | 143.64 | 0.757 | 9 |
| PLTR | 175.41 | 181.68 | 0.675 | 7 |
| CVS | 83.5 | 85.315 | 0.66 | 7 |
| MU | 720.69 | 761.25 | 0.605 | 7 |
| SNDK | 94.51 | 101.17 | 0.58 | 7 |
| MCHP | 64.72 | 66.84 | 0.561 | 6 |
| DASH | 170.69 | 174.61 | 0.543 | 7 |
| CEG | 257.5 | 263.49 | 0.498 | 7 |
| ACN | 245.13 | 249.68 | 0.449 | 6 |
| MRVL | 155.57 | 161.45 | 0.428 | 7 |
| PG | 174.04 | 175.15 | 0.405 | 5 |
| SO | 95.5 | 96.12 | 0.402 | 7 |
| GFS | 40.19 | 41.13 | 0.396 | 7 |
| ASML | 1240.4 | 1263.8 | 0.346 | 3 |
| SNY | 99.87 | 100.96 | 0.334 | 9 |
| KLAC | 150.86 | 154.52 | 0.332 | 7 |
| SNOW | 278.28 | 283.67 | 0.314 | 7 |
| GD | 371.94 | 374.07 | 0.313 | 7 |
| NVS | 130.0 | 130.74 | 0.291 | 9 |
| AMD | 477.75 | 490.29 | 0.288 | 6 |
| NVO | 285.95 | 288.1 | 0.284 | 8 |
| AMGN | 474.0 | 477.66 | 0.283 | 7 |
| UNP | 300.6 | 301.84 | 0.188 | 7 |
| LRCX | 208.42 | 211.06 | 0.16 | 6 |
| CDW | 180.43 | 181.1 | 0.081 | 6 |
| CTSH | 64.54 | 64.71 | 0.071 | 6 |
| GILD | 171.7 | 171.78 | 0.019 | 7 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.