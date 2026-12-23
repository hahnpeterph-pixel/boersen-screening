# Stundenwache

Stand: 2026-12-22 · 233 Werte mit Stundendaten · erstellt 2026-12-23 02:19 UTC

> **Sitzung noch nicht abgeschlossen.** 11 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 1, 2, 3, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (4)

Schluss unter dem juengsten Swing-Tief. Die Sequenz ist gerissen.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| GLW | 108.5 | 106.99 | -0.275 | 7 |
| STX | 591.5 | 587.05 | -0.113 | 6 |
| WDC | 352.76 | 351.57 | -0.052 | 7 |
| MS | 167.46 | 167.26 | -0.049 | 6 |

## Tief zurueckerobert (2)

Im Tagesverlauf unter der Marke, am Ende darueber. Das ist der Fall, den die Tageskerze verschluckt.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| SNDK | 85.82 | 86.38 | 0.063 | 4 |
| COF | 168.8 | 169.78 | 0.214 | 3 |

## Tief angetestet (2)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| LOW | 215.08 | 216.63 | 0.282 | 0 |
| TJX | 136.23 | 137.48 | 0.337 | 0 |

## Swing-Hoch ueberwunden (47)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| AMT | 191.0 | 200.59 | 2.519 | 7 |
| META | 669.3 | 732.19 | 2.458 | 7 |
| ANET | 204.05 | 226.36 | 2.121 | 7 |
| DHR | 225.66 | 237.48 | 2.089 | 7 |
| AMZN | 259.52 | 272.81 | 1.975 | 7 |
| PSX | 239.98 | 251.285 | 1.607 | 7 |
| UL | 49.355 | 50.64 | 1.567 | 9 |
| VZ | 48.82 | 50.42 | 1.536 | 7 |
| SPCX | 140.76 | 150.32 | 1.453 | 7 |
| DELL | 315.34 | 348.68 | 1.422 | 7 |
| APP | 459.125 | 497.74 | 1.416 | 7 |
| GEV | 747.92 | 799.67 | 1.296 | 7 |
| TM | 3469.0 | 3573.0 | 1.24 | 3 |
| MPC | 352.49 | 367.15 | 1.222 | 7 |
| ISRG | 416.97 | 431.73 | 1.145 | 7 |
| CSCO | 124.49 | 130.62 | 1.105 | 7 |
| EQIX | 1025.6801 | 1054.42 | 1.077 | 7 |
| GM | 85.97 | 89.29 | 1.053 | 7 |
| EMR | 157.27 | 161.93 | 1.042 | 7 |
| BHP | 56.955 | 58.13 | 1.025 | 3 |
| AXON | 410.58 | 431.89 | 1.003 | 7 |
| FTNT | 186.37 | 196.79 | 0.892 | 7 |
| T | 23.48 | 23.95 | 0.791 | 7 |
| MELI | 1482.66 | 1509.51 | 0.55 | 7 |
| UPS | 111.69 | 113.22 | 0.539 | 7 |
| MDB | 277.21 | 282.625 | 0.45 | 5 |
| CPRT | 33.09 | 33.6 | 0.445 | 7 |
| SHOP | 172.05 | 175.98 | 0.445 | 7 |
| DUK | 126.08 | 126.87 | 0.44 | 7 |
| IDXX | 718.74 | 724.725 | 0.387 | 7 |
| MSTR | 59.42 | 61.505 | 0.384 | 3 |
| SAN | 10.458 | 10.544 | 0.369 | 9 |
| VLO | 361.61 | 365.74 | 0.352 | 7 |
| RY | 180.16 | 181.14 | 0.281 | 5 |
| NFLX | 62.71 | 63.22 | 0.255 | 7 |
| BTI | 44.7 | 44.88 | 0.217 | 9 |
| CM | 103.82 | 104.33 | 0.19 | 5 |
| FDX | 304.36 | 305.63 | 0.169 | 3 |
| ABT | 105.58 | 105.99 | 0.148 | 7 |
| BBVA | 21.41 | 21.47 | 0.126 | 6 |
| CB | 358.27 | 359.04 | 0.123 | 7 |
| WELL | 258.03 | 258.57 | 0.108 | 5 |
| DXCM | 80.04 | 80.34 | 0.086 | 7 |
| WMT | 122.77 | 122.93 | 0.067 | 1 |
| NET | 386.98 | 388.37 | 0.05 | 4 |
| ORLY | 88.04 | 88.15 | 0.049 | 2 |
| TMO | 717.64 | 717.83 | 0.009 | 6 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.