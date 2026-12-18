# Stundenwache

Stand: 2026-12-17 · 233 Werte mit Stundendaten · erstellt 2026-12-18 01:35 UTC

> **Sitzung noch nicht abgeschlossen.** 11 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 1, 2, 3, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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

## Tief angetestet (16)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| SPOT | 579.61 | 582.15 | 0.133 | 0 |
| PDD | 85.74 | 86.265 | 0.192 | 0 |
| ACN | 211.57 | 214.26 | 0.226 | 0 |
| LOW | 212.495 | 215.71 | 0.592 | 0 |
| SYK | 285.391 | 291.01 | 0.651 | 0 |
| DE | 602.06 | 613.88 | 0.676 | 0 |
| DASH | 165.15 | 169.94 | 0.681 | 0 |
| WMT | 118.282 | 120.12 | 0.716 | 0 |
| SO | 90.45 | 91.71 | 0.905 | 0 |
| SHW | 328.05 | 336.47 | 0.932 | 0 |
| MCD | 274.8 | 279.76 | 0.969 | 0 |
| WDAY | 155.665 | 162.45 | 0.998 | 0 |
| VRTX | 512.55 | 528.1 | 1.059 | 0 |
| DUK | 123.32 | 125.295 | 1.066 | 0 |
| SBUX | 100.1114 | 102.78 | 1.106 | 0 |
| SPG | 216.03 | 221.98 | 1.41 | 0 |

## Swing-Hoch ueberwunden (44)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| ORCL | 103.85 | 120.08 | 2.507 | 7 |
| WDC | 321.8 | 380.09 | 2.428 | 7 |
| AVGO | 346.06 | 389.05 | 2.303 | 7 |
| ARM | 165.39 | 192.63 | 2.239 | 7 |
| AMD | 438.98 | 507.27 | 2.135 | 7 |
| STX | 547.0 | 631.96 | 2.022 | 6 |
| SPCX | 140.76 | 152.39 | 1.822 | 7 |
| MRVL | 157.36 | 176.765 | 1.795 | 7 |
| MU | 774.8 | 862.475 | 1.523 | 7 |
| DHR | 225.66 | 234.26 | 1.512 | 7 |
| PLTR | 182.73 | 194.74 | 1.486 | 7 |
| ASML | 1234.0 | 1303.2 | 1.466 | 9 |
| ANET | 204.05 | 219.71 | 1.416 | 7 |
| DELL | 315.34 | 349.69 | 1.383 | 7 |
| GEV | 747.92 | 805.43 | 1.366 | 7 |
| META | 669.3 | 703.84 | 1.315 | 7 |
| AMT | 191.0 | 196.15 | 1.307 | 7 |
| GLW | 104.53 | 112.0 | 1.226 | 7 |
| CAT | 545.51 | 569.84 | 1.181 | 7 |
| TSM | 2080.0 | 2140.0 | 0.862 | 1 |
| EQIX | 1025.6801 | 1049.5699 | 0.849 | 7 |
| KLAC | 144.5 | 151.365 | 0.823 | 7 |
| ILMN | 223.47 | 231.42 | 0.735 | 7 |
| GFS | 38.99 | 40.36 | 0.706 | 7 |
| UL | 49.355 | 49.925 | 0.686 | 9 |
| TXN | 284.67 | 291.11 | 0.537 | 7 |
| GOOGL | 275.28 | 279.85 | 0.482 | 7 |
| NVDA | 134.39 | 137.949 | 0.458 | 6 |
| DDOG | 195.22 | 201.32 | 0.448 | 7 |
| EMR | 157.27 | 159.35 | 0.442 | 7 |
| LRCX | 195.21 | 199.79 | 0.381 | 7 |
| SNPS | 467.27 | 474.33 | 0.355 | 7 |
| INTC | 57.61 | 58.6 | 0.284 | 6 |
| IBN | 1652.0 | 1660.0 | 0.238 | 5 |
| SNDK | 94.48 | 96.58 | 0.233 | 7 |
| AXON | 410.58 | 414.83 | 0.216 | 4 |
| PSX | 239.98 | 241.49 | 0.21 | 5 |
| SKHY | 1223000.0 | 1240000.0 | 0.198 | 2 |
| CDNS | 319.83 | 322.25 | 0.191 | 7 |
| CSCO | 124.49 | 125.26 | 0.15 | 6 |
| BHP | 56.955 | 57.11 | 0.131 | 3 |
| MPC | 352.49 | 353.04 | 0.044 | 3 |
| AMAT | 326.23 | 326.57 | 0.018 | 1 |
| AMZN | 259.52 | 259.6 | 0.011 | 1 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.