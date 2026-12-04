# Stundenwache

Stand: 2026-12-03 · 233 Werte mit Stundendaten · erstellt 2026-12-04 05:51 UTC

> **Sitzung noch nicht abgeschlossen.** 11 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 3, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (0)

Keine.

## Tief zurueckerobert (2)

Im Tagesverlauf unter der Marke, am Ende darueber. Das ist der Fall, den die Tageskerze verschluckt.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| TRV | 399.85 | 402.24 | 0.306 | 1 |
| NKE | 35.18 | 36.05 | 0.517 | 1 |

## Tief angetestet (17)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| CPRT | 27.68 | 27.78 | 0.087 | 0 |
| FANG | 181.04 | 181.58 | 0.104 | 0 |
| TD | 112.14 | 112.47 | 0.122 | 0 |
| DXCM | 70.73 | 71.54 | 0.223 | 0 |
| PDD | 84.38 | 85.32 | 0.299 | 0 |
| AMZN | 255.18 | 258.74 | 0.345 | 0 |
| MDT | 92.01 | 92.97 | 0.384 | 0 |
| ENB | 48.17 | 48.47 | 0.387 | 0 |
| CMCSA | 24.65 | 24.9 | 0.407 | 0 |
| LLY | 1374.1801 | 1390.73 | 0.424 | 0 |
| USB | 56.21 | 56.935 | 0.511 | 0 |
| ADBE | 213.38 | 217.79 | 0.519 | 0 |
| TEAM | 137.06 | 142.34 | 0.651 | 0 |
| IDXX | 700.02 | 712.43 | 0.661 | 0 |
| MRNA | 234.779 | 246.02 | 0.7 | 0 |
| MA | 657.16 | 666.83 | 0.717 | 0 |
| PAYX | 112.53 | 115.3 | 0.97 | 0 |

## Swing-Hoch ueberwunden (67)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| TM | 3115.0 | 3466.0 | 4.68 | 6 |
| PANW | 367.24 | 461.965 | 3.573 | 7 |
| BIIB | 269.89 | 308.12 | 3.494 | 7 |
| FTNT | 139.03 | 164.46 | 3.272 | 7 |
| IBM | 248.94 | 274.82 | 3.048 | 7 |
| ZS | 247.9 | 302.91 | 2.862 | 7 |
| CSCO | 97.24 | 109.08 | 2.756 | 7 |
| SHEL | 35.88 | 37.715 | 2.747 | 9 |
| UPS | 113.24 | 119.13 | 2.26 | 7 |
| RIO | 58.06 | 61.74 | 2.171 | 9 |
| NEM | 102.07 | 110.85 | 1.841 | 7 |
| RTX | 197.71 | 205.43 | 1.831 | 7 |
| HON | 224.66 | 237.3 | 1.777 | 7 |
| GE | 323.51 | 339.45 | 1.746 | 7 |
| NXPI | 260.43 | 286.91 | 1.714 | 7 |
| TSLA | 393.83 | 424.655 | 1.594 | 7 |
| NET | 338.066 | 373.55 | 1.466 | 7 |
| DDOG | 173.735 | 190.62 | 1.457 | 7 |
| PH | 921.29 | 960.34 | 1.427 | 7 |
| CAT | 560.0 | 596.1 | 1.399 | 7 |
| EMR | 161.22 | 169.45 | 1.399 | 7 |
| GEV | 778.984 | 841.94 | 1.359 | 7 |
| PCAR | 108.85 | 113.13 | 1.269 | 7 |
| UL | 49.355 | 50.4 | 1.113 | 9 |
| NEE | 85.87 | 87.47 | 1.11 | 7 |
| CM | 105.85 | 108.865 | 1.034 | 7 |
| AEP | 128.23 | 130.32 | 1.029 | 7 |
| ANET | 187.48 | 201.11 | 1.016 | 7 |
| APH | 77.94 | 82.09 | 0.984 | 7 |
| CCEP | 118.8 | 120.98 | 0.96 | 7 |
| GLW | 112.0 | 119.64 | 0.925 | 7 |
| ILMN | 208.77 | 217.73 | 0.87 | 7 |
| CRWD | 256.73 | 271.58 | 0.859 | 7 |
| ETN | 342.5 | 356.03 | 0.847 | 7 |
| GSK | 19.525 | 19.885 | 0.844 | 9 |
| WDC | 308.28 | 329.78 | 0.828 | 7 |
| SCCO | 146.28 | 152.29 | 0.785 | 7 |
| AZN | 141.46 | 143.64 | 0.757 | 9 |
| PLTR | 175.41 | 181.68 | 0.675 | 7 |
| CVS | 83.5 | 85.315 | 0.66 | 7 |
| MU | 720.69 | 760.8 | 0.598 | 7 |
| BHP | 56.14 | 57.09 | 0.594 | 7 |
| SNDK | 94.51 | 101.17 | 0.58 | 7 |
| MCHP | 64.72 | 66.84 | 0.561 | 6 |
| DASH | 170.69 | 174.61 | 0.543 | 7 |
| CEG | 257.5 | 263.49 | 0.498 | 7 |
| SKHY | 1212000.0 | 1258000.0 | 0.486 | 6 |
| ACN | 245.13 | 249.68 | 0.449 | 6 |
| MRVL | 155.57 | 161.45 | 0.428 | 7 |
| SO | 95.5 | 96.13 | 0.409 | 7 |
| PG | 174.04 | 175.15 | 0.405 | 5 |
| GFS | 40.19 | 41.13 | 0.396 | 7 |
| ASML | 1240.4 | 1263.8 | 0.346 | 3 |
| SNY | 99.87 | 100.96 | 0.334 | 9 |
| KLAC | 150.86 | 154.52 | 0.332 | 7 |
| GD | 371.94 | 374.08 | 0.315 | 7 |
| SNOW | 278.28 | 283.67 | 0.314 | 7 |
| IBN | 1652.0 | 1664.0 | 0.296 | 3 |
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