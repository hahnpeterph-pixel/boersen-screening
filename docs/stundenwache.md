# Stundenwache

Stand: 2026-12-16 · 233 Werte mit Stundendaten · erstellt 2026-12-17 11:34 UTC

> **Sitzung noch nicht abgeschlossen.** 20 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 4, 5, 6, 7). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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

## Tief angetestet (21)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| DE | 602.06 | 604.01 | 0.106 | 0 |
| ENB | 45.32 | 45.53 | 0.267 | 0 |
| CSX | 46.54 | 46.83 | 0.271 | 0 |
| ODFL | 160.07 | 162.36 | 0.391 | 0 |
| CNQ | 42.29 | 42.74 | 0.398 | 0 |
| CRM | 153.53 | 156.76 | 0.412 | 0 |
| FDX | 288.45 | 292.18 | 0.478 | 0 |
| LOW | 212.55 | 215.51 | 0.548 | 0 |
| EXC | 42.35 | 42.78 | 0.602 | 0 |
| PLD | 124.17 | 125.6 | 0.632 | 0 |
| PH | 897.07 | 912.03 | 0.658 | 0 |
| LIN | 481.61 | 487.84 | 0.667 | 0 |
| CB | 344.38 | 348.45 | 0.671 | 0 |
| MMM | 175.73 | 178.62 | 0.715 | 0 |
| CM | 99.07 | 101.19 | 0.764 | 0 |
| DXCM | 74.93 | 77.84 | 0.81 | 0 |
| KO | 91.69 | 93.105 | 0.902 | 0 |
| GILD | 151.1 | 155.18 | 1.004 | 0 |
| MO | 72.69 | 74.705 | 1.15 | 0 |
| MNST | 42.64 | 43.92 | 1.159 | 0 |
| SPGI | 432.66 | 448.13 | 1.435 | 0 |

## Swing-Hoch ueberwunden (24)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| ORCL | 103.85 | 112.42 | 1.4 | 7 |
| AMT | 191.0 | 195.54 | 1.163 | 7 |
| ASML | 1234.0 | 1287.4 | 1.159 | 4 |
| WDC | 321.8 | 347.82 | 1.136 | 7 |
| SPCX | 140.76 | 147.14 | 1.0 | 7 |
| DHR | 225.66 | 231.12 | 0.971 | 7 |
| AVGO | 346.06 | 359.73 | 0.782 | 7 |
| UL | 49.355 | 49.925 | 0.686 | 4 |
| STX | 547.0 | 567.87 | 0.523 | 5 |
| AMD | 438.98 | 453.9 | 0.496 | 5 |
| ARM | 165.39 | 170.73 | 0.47 | 5 |
| GEV | 747.92 | 766.86 | 0.467 | 7 |
| MU | 774.8 | 800.7552 | 0.456 | 7 |
| META | 669.3 | 678.3 | 0.35 | 4 |
| EQIX | 1025.6801 | 1034.29 | 0.315 | 4 |
| DELL | 315.34 | 322.68 | 0.303 | 3 |
| TSM | 2080.0 | 2100.0 | 0.276 | 4 |
| IBN | 1652.0 | 1660.0 | 0.236 | 5 |
| GLW | 104.53 | 105.57 | 0.174 | 3 |
| MRVL | 157.36 | 159.14 | 0.172 | 3 |
| ILMN | 223.47 | 224.74 | 0.123 | 1 |
| TJX | 139.53 | 139.84 | 0.08 | 1 |
| PLTR | 182.73 | 182.88 | 0.019 | 3 |
| ANET | 204.05 | 204.065 | 0.001 | 3 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.