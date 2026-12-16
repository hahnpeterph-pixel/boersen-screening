# Stundenwache

Stand: 2026-12-15 · 233 Werte mit Stundendaten · erstellt 2026-12-16 01:00 UTC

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

## Tief angetestet (26)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| ADI | 322.89 | 322.97 | 0.005 | 0 |
| MELI | 1394.0699 | 1394.455 | 0.008 | 0 |
| ENB | 45.815 | 45.83 | 0.018 | 0 |
| CAT | 528.29 | 528.76 | 0.023 | 0 |
| CSGP | 30.065 | 30.1 | 0.023 | 0 |
| EMR | 150.22 | 150.35 | 0.027 | 0 |
| LOW | 216.635 | 216.8 | 0.029 | 0 |
| MA | 639.73 | 640.11 | 0.03 | 0 |
| GE | 328.77 | 329.15 | 0.041 | 0 |
| COF | 163.66 | 163.96 | 0.062 | 0 |
| MS | 158.0 | 158.28 | 0.064 | 0 |
| DUK | 125.28 | 125.4 | 0.068 | 0 |
| BMO | 144.775 | 145.05 | 0.07 | 0 |
| CVS | 77.66 | 77.87 | 0.093 | 0 |
| V | 416.325 | 417.08 | 0.094 | 0 |
| GLW | 98.565 | 99.16 | 0.097 | 0 |
| CM | 99.965 | 100.28 | 0.114 | 0 |
| SPG | 219.63 | 220.1 | 0.116 | 0 |
| JPM | 289.29 | 290.44 | 0.158 | 0 |
| PG | 171.475 | 171.86 | 0.173 | 0 |
| DXCM | 76.1 | 76.74 | 0.182 | 0 |
| ACN | 225.37 | 227.83 | 0.224 | 0 |
| IBM | 262.31 | 265.72 | 0.308 | 0 |
| DHR | 220.2 | 222.02 | 0.337 | 0 |
| VZ | 47.315 | 47.815 | 0.467 | 0 |
| CDW | 166.28 | 170.25 | 0.509 | 0 |

## Swing-Hoch ueberwunden (7)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| UL | 49.355 | 50.92 | 1.871 | 9 |
| SHOP | 157.27 | 168.45 | 1.276 | 7 |
| SPCX | 140.76 | 149.24 | 1.209 | 7 |
| ORCL | 103.85 | 108.36 | 0.727 | 7 |
| IBN | 1652.0 | 1674.0 | 0.637 | 7 |
| AVGO | 346.06 | 349.88 | 0.215 | 7 |
| AMT | 191.0 | 191.58 | 0.156 | 4 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.