# Stundenwache

Stand: 2026-12-21 · 233 Werte mit Stundendaten · erstellt 2026-12-22 01:18 UTC

> **Sitzung noch nicht abgeschlossen.** 11 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 1, 2, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| CCEP | 115.67 | 113.83 | -0.759 | 7 |
| MDT | 92.75 | 92.685 | -0.028 | 5 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (1)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| PFE | 25.42 | 26.095 | 0.961 | 0 |

## Swing-Hoch ueberwunden (56)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| AVGO | 346.06 | 399.99 | 3.041 | 7 |
| PLTR | 182.73 | 207.01 | 3.03 | 7 |
| ORCL | 103.85 | 120.99 | 2.672 | 7 |
| ARM | 165.39 | 197.21 | 2.667 | 7 |
| ANET | 204.05 | 230.63 | 2.369 | 7 |
| DHR | 225.66 | 238.39 | 2.204 | 7 |
| AMT | 191.0 | 199.105 | 2.176 | 7 |
| AMD | 438.98 | 504.94 | 2.101 | 7 |
| META | 669.3 | 722.3 | 2.044 | 7 |
| GM | 85.97 | 91.42 | 1.889 | 7 |
| CAT | 545.51 | 581.49 | 1.854 | 7 |
| GEV | 747.92 | 822.11 | 1.823 | 7 |
| SPCX | 140.76 | 151.78 | 1.726 | 7 |
| MRVL | 157.36 | 175.08 | 1.701 | 7 |
| AXON | 410.58 | 445.8 | 1.683 | 7 |
| DELL | 315.34 | 355.48 | 1.659 | 7 |
| GOOGL | 275.28 | 290.11 | 1.647 | 7 |
| TSM | 2080.0 | 2195.0 | 1.635 | 5 |
| AMZN | 259.52 | 269.495 | 1.44 | 7 |
| TM | 3469.0 | 3580.0 | 1.363 | 2 |
| ASML | 1234.0 | 1298.0 | 1.351 | 9 |
| ILMN | 223.47 | 237.82 | 1.343 | 7 |
| APP | 459.125 | 496.25 | 1.303 | 7 |
| CSCO | 124.49 | 131.49 | 1.277 | 7 |
| VZ | 48.82 | 50.17 | 1.241 | 7 |
| TXN | 284.67 | 299.12 | 1.181 | 7 |
| PSX | 239.98 | 248.61 | 1.177 | 7 |
| EMR | 157.27 | 162.6 | 1.11 | 7 |
| EQIX | 1025.6801 | 1054.61 | 1.046 | 7 |
| CEG | 269.375 | 280.7 | 1.003 | 7 |
| ISRG | 416.97 | 429.76 | 0.975 | 7 |
| UL | 49.355 | 50.14 | 0.964 | 9 |
| NVDA | 134.39 | 141.475 | 0.922 | 7 |
| MPC | 352.49 | 362.4 | 0.792 | 7 |
| FTNT | 186.37 | 195.145 | 0.741 | 7 |
| DDOG | 195.22 | 204.14 | 0.688 | 7 |
| TSLA | 379.02 | 391.4 | 0.679 | 7 |
| SONY | 4224.0 | 4292.0 | 0.677 | 2 |
| INTC | 57.61 | 59.24 | 0.468 | 5 |
| APH | 77.78 | 79.2 | 0.429 | 7 |
| NET | 386.98 | 397.69 | 0.391 | 7 |
| BHP | 56.955 | 57.34 | 0.323 | 2 |
| CPRT | 33.09 | 33.42 | 0.281 | 3 |
| TMO | 717.64 | 723.29 | 0.281 | 5 |
| GFS | 38.99 | 39.5 | 0.262 | 6 |
| UPS | 111.69 | 112.34 | 0.23 | 2 |
| CDNS | 319.83 | 322.29 | 0.195 | 7 |
| SHOP | 172.05 | 173.55 | 0.174 | 2 |
| NFLX | 62.71 | 63.055 | 0.171 | 6 |
| T | 23.48 | 23.57 | 0.138 | 7 |
| MELI | 1482.66 | 1488.84 | 0.127 | 3 |
| DXCM | 80.04 | 80.275 | 0.067 | 7 |
| IDXX | 718.74 | 719.26 | 0.033 | 5 |
| MDB | 277.21 | 277.39 | 0.011 | 4 |
| ETN | 336.89 | 337.0 | 0.008 | 1 |
| GE | 349.15 | 349.22 | 0.007 | 1 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.