# Stundenwache

Stand: 2026-12-16 · 233 Werte mit Stundendaten · erstellt 2026-12-17 02:23 UTC

> **Sitzung noch nicht abgeschlossen.** 11 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 1, 2, 3, 4, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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

## Tief angetestet (33)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| DE | 602.06 | 604.01 | 0.106 | 0 |
| MRK | 133.81 | 134.18 | 0.118 | 0 |
| NKE | 33.33 | 33.59 | 0.24 | 0 |
| BKNG | 144.7 | 146.105 | 0.267 | 0 |
| ENB | 45.32 | 45.53 | 0.267 | 0 |
| CSX | 46.535 | 46.83 | 0.276 | 0 |
| CTSH | 56.98 | 57.7 | 0.323 | 0 |
| JNJ | 251.34 | 253.4 | 0.347 | 0 |
| HD | 325.59 | 328.37 | 0.381 | 0 |
| MCD | 277.02 | 278.965 | 0.395 | 0 |
| CNQ | 42.29 | 42.74 | 0.398 | 0 |
| CRM | 153.525 | 156.76 | 0.412 | 0 |
| TTWO | 197.54 | 201.63 | 0.414 | 0 |
| FDX | 288.45 | 292.18 | 0.478 | 0 |
| INTU | 264.46 | 269.86 | 0.497 | 0 |
| JPM | 288.09 | 291.68 | 0.517 | 0 |
| LOW | 212.55 | 215.51 | 0.548 | 0 |
| LULU | 87.81 | 90.485 | 0.569 | 0 |
| AMZN | 245.56 | 250.09 | 0.62 | 0 |
| PLD | 124.17 | 125.6 | 0.632 | 0 |
| PH | 897.07 | 912.03 | 0.658 | 0 |
| CB | 344.38 | 348.45 | 0.671 | 0 |
| CMCSA | 24.945 | 25.57 | 0.675 | 0 |
| FAST | 50.41 | 51.215 | 0.735 | 0 |
| CM | 99.07 | 101.19 | 0.764 | 0 |
| CTAS | 213.87 | 217.63 | 0.77 | 0 |
| COST | 997.06 | 1013.16 | 0.831 | 0 |
| KO | 91.69 | 93.105 | 0.902 | 0 |
| DIS | 123.5905 | 126.22 | 1.015 | 0 |
| GEHC | 75.06 | 77.165 | 1.038 | 0 |
| MO | 72.69 | 74.705 | 1.15 | 0 |
| MNST | 42.64 | 43.92 | 1.159 | 0 |
| SPGI | 432.66 | 448.13 | 1.435 | 0 |

## Swing-Hoch ueberwunden (22)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| UL | 49.355 | 50.67 | 1.595 | 9 |
| ORCL | 103.85 | 112.42 | 1.4 | 7 |
| AMT | 191.0 | 195.54 | 1.163 | 7 |
| WDC | 321.8 | 347.82 | 1.136 | 7 |
| SPCX | 140.76 | 147.14 | 1.0 | 7 |
| DHR | 225.66 | 231.12 | 0.971 | 7 |
| AVGO | 346.06 | 359.73 | 0.782 | 7 |
| STX | 547.0 | 568.23 | 0.532 | 4 |
| AMD | 438.98 | 453.9 | 0.496 | 5 |
| ARM | 165.39 | 170.73 | 0.47 | 5 |
| GEV | 747.92 | 766.86 | 0.467 | 7 |
| MU | 774.8 | 800.7552 | 0.456 | 7 |
| META | 669.3 | 678.3 | 0.35 | 4 |
| EQIX | 1025.6801 | 1034.29 | 0.315 | 4 |
| DELL | 315.34 | 322.68 | 0.303 | 3 |
| GLW | 104.53 | 105.57 | 0.174 | 3 |
| MRVL | 157.36 | 159.14 | 0.172 | 3 |
| TSM | 2080.0 | 2090.0 | 0.139 | 2 |
| ILMN | 223.47 | 224.74 | 0.123 | 1 |
| TJX | 139.53 | 139.84 | 0.08 | 1 |
| PLTR | 182.73 | 182.88 | 0.019 | 3 |
| ANET | 204.05 | 204.065 | 0.001 | 3 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.