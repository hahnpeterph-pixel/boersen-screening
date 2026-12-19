# Stundenwache

Stand: 2026-12-18 · 233 Werte mit Stundendaten · erstellt 2026-12-19 01:23 UTC

> **Sitzung noch nicht abgeschlossen.** 5 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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

## Tief angetestet (8)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| NKE | 31.715 | 31.78 | 0.057 | 0 |
| STX | 591.496 | 606.14 | 0.359 | 0 |
| GLW | 108.5001 | 111.65 | 0.526 | 0 |
| MSTR | 55.382 | 59.12 | 0.647 | 0 |
| REGN | 1012.29 | 1029.7 | 0.685 | 0 |
| SNDK | 85.82 | 92.311 | 0.71 | 0 |
| LLY | 1285.35 | 1316.58 | 0.916 | 0 |
| SPOT | 578.04 | 599.04 | 1.08 | 0 |

## Swing-Hoch ueberwunden (48)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| ORCL | 103.85 | 120.49 | 2.622 | 7 |
| PLTR | 182.73 | 204.29 | 2.527 | 7 |
| AVGO | 346.06 | 391.36 | 2.469 | 7 |
| ARM | 165.39 | 195.31 | 2.466 | 7 |
| AMD | 438.98 | 513.02 | 2.257 | 7 |
| SPCX | 140.76 | 153.98 | 2.112 | 7 |
| ANET | 204.05 | 226.33 | 1.986 | 7 |
| AMT | 191.0 | 198.3 | 1.866 | 7 |
| GEV | 747.92 | 818.25 | 1.728 | 7 |
| ASML | 1234.0 | 1314.8 | 1.706 | 9 |
| META | 669.3 | 712.54 | 1.68 | 7 |
| MRVL | 157.36 | 175.32 | 1.664 | 7 |
| DELL | 315.34 | 354.38 | 1.614 | 7 |
| AXON | 410.58 | 440.78 | 1.443 | 7 |
| CAT | 545.51 | 572.17 | 1.324 | 7 |
| DHR | 225.66 | 233.21 | 1.307 | 7 |
| TXN | 284.67 | 300.07 | 1.224 | 7 |
| CSCO | 124.49 | 130.98 | 1.176 | 7 |
| APP | 459.125 | 491.69 | 1.143 | 7 |
| VZ | 48.82 | 50.045 | 1.105 | 7 |
| EMR | 157.27 | 162.53 | 1.095 | 7 |
| EQIX | 1025.6801 | 1054.34 | 1.036 | 7 |
| UL | 49.355 | 50.21 | 1.024 | 9 |
| KLAC | 144.5 | 152.85 | 1.001 | 7 |
| ILMN | 223.47 | 233.6 | 0.936 | 7 |
| PSX | 239.98 | 246.43 | 0.88 | 7 |
| NVDA | 134.39 | 141.23 | 0.876 | 7 |
| GOOGL | 275.28 | 282.585 | 0.86 | 7 |
| TSLA | 379.02 | 393.425 | 0.797 | 7 |
| AMZN | 259.52 | 264.67 | 0.7 | 7 |
| SNPS | 467.27 | 481.1 | 0.691 | 7 |
| GFS | 38.99 | 40.12 | 0.581 | 7 |
| MPC | 352.49 | 359.74 | 0.579 | 7 |
| DDOG | 195.22 | 203.14 | 0.576 | 7 |
| TSM | 2080.0 | 2115.0 | 0.503 | 5 |
| CEG | 269.375 | 274.0 | 0.398 | 7 |
| INTC | 57.61 | 58.8704 | 0.355 | 5 |
| BHP | 56.955 | 57.37 | 0.35 | 6 |
| CDNS | 319.83 | 324.12 | 0.334 | 7 |
| FTNT | 186.37 | 189.92 | 0.303 | 7 |
| APH | 77.78 | 78.63 | 0.257 | 5 |
| PANW | 481.24 | 487.39 | 0.226 | 7 |
| T | 23.48 | 23.605 | 0.192 | 1 |
| TJX | 139.53 | 139.98 | 0.125 | 7 |
| AMAT | 326.23 | 328.29 | 0.111 | 1 |
| NOW | 79.27 | 79.5 | 0.063 | 2 |
| ISRG | 416.97 | 417.51 | 0.041 | 7 |
| PEP | 139.36 | 139.42 | 0.021 | 4 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.