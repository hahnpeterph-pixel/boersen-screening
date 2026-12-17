# Stundenwache

Stand: 2026-12-16 · 233 Werte mit Stundendaten · erstellt 2026-12-17 00:53 UTC

> **Sitzung noch nicht abgeschlossen.** 11 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 1, 2, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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

## Tief angetestet (15)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| GE | 320.09 | 320.2 | 0.012 | 0 |
| NKE | 33.33 | 33.59 | 0.24 | 0 |
| TSLA | 358.955 | 363.44 | 0.247 | 0 |
| DUK | 123.33 | 123.91 | 0.325 | 0 |
| MSTR | 51.66 | 53.67 | 0.344 | 0 |
| CNQ | 42.29 | 42.74 | 0.398 | 0 |
| SCCO | 131.81 | 133.89 | 0.431 | 0 |
| NOW | 74.25 | 75.902 | 0.456 | 0 |
| UPS | 106.37 | 107.65 | 0.472 | 0 |
| PLD | 124.17 | 125.6 | 0.632 | 0 |
| KO | 91.69 | 93.105 | 0.902 | 0 |
| MO | 72.69 | 74.705 | 1.15 | 0 |
| MNST | 42.64 | 43.92 | 1.159 | 0 |
| PG | 169.72 | 172.78 | 1.247 | 0 |
| UNH | 325.3 | 338.82 | 1.472 | 0 |

## Swing-Hoch ueberwunden (21)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| UL | 49.355 | 50.67 | 1.595 | 9 |
| ORCL | 103.85 | 112.42 | 1.4 | 7 |
| AMT | 191.0 | 195.54 | 1.163 | 7 |
| WDC | 321.8 | 347.82 | 1.136 | 7 |
| SPCX | 140.76 | 147.14 | 1.0 | 7 |
| DHR | 225.66 | 231.12 | 0.972 | 7 |
| AVGO | 346.06 | 359.73 | 0.782 | 7 |
| STX | 547.0 | 568.23 | 0.532 | 4 |
| AMD | 438.98 | 453.9 | 0.496 | 5 |
| ARM | 165.39 | 170.73 | 0.47 | 5 |
| GEV | 747.92 | 766.86 | 0.467 | 7 |
| MU | 774.8 | 800.7552 | 0.456 | 7 |
| META | 669.3 | 678.3 | 0.35 | 4 |
| EQIX | 1025.6801 | 1034.29 | 0.316 | 4 |
| DELL | 315.34 | 322.68 | 0.303 | 3 |
| GLW | 104.53 | 105.57 | 0.174 | 3 |
| MRVL | 157.36 | 159.14 | 0.172 | 3 |
| ILMN | 223.47 | 224.74 | 0.123 | 1 |
| TJX | 139.53 | 139.84 | 0.081 | 1 |
| PLTR | 182.73 | 182.88 | 0.019 | 3 |
| ANET | 204.05 | 204.065 | 0.001 | 3 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.