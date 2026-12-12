# Stundenwache

Stand: 2026-12-11 · 233 Werte mit Stundendaten · erstellt 2026-12-12 15:08 UTC

> **Sitzung noch nicht abgeschlossen.** 2 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (1)

Schluss unter dem juengsten Swing-Tief. Die Sequenz ist gerissen.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| APH | 75.14 | 74.53 | -0.155 | 7 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (15)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| COST | 1048.02 | 1048.1899 | 0.009 | 0 |
| NOW | 75.48 | 75.54 | 0.015 | 0 |
| CB | 356.01 | 356.23 | 0.036 | 0 |
| DIS | 131.55 | 131.7 | 0.058 | 0 |
| BNY | 137.95 | 138.22 | 0.069 | 0 |
| PGR | 222.77 | 223.26 | 0.099 | 0 |
| ADP | 310.59 | 311.25 | 0.106 | 0 |
| TRV | 378.21 | 379.65 | 0.178 | 0 |
| BAC | 45.03 | 45.325 | 0.273 | 0 |
| GFS | 36.2 | 36.885 | 0.308 | 0 |
| MA | 656.56 | 661.45 | 0.381 | 0 |
| PLD | 124.32 | 125.29 | 0.423 | 0 |
| SCCO | 140.74 | 143.72 | 0.495 | 0 |
| AMT | 187.13 | 189.24 | 0.51 | 0 |
| MPC | 339.56 | 347.7 | 0.62 | 0 |

## Swing-Hoch ueberwunden (12)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| CHTR | 156.56 | 175.85 | 1.976 | 7 |
| UL | 49.355 | 50.885 | 1.736 | 9 |
| ABNB | 185.76 | 189.59 | 0.682 | 7 |
| META | 669.3 | 687.5 | 0.668 | 7 |
| VRSK | 206.66 | 210.995 | 0.653 | 7 |
| IBN | 1652.0 | 1677.2 | 0.629 | 4 |
| SPCX | 140.76 | 144.86 | 0.51 | 4 |
| SHOP | 157.27 | 161.45 | 0.461 | 1 |
| BKNG | 153.27 | 155.42 | 0.417 | 7 |
| APP | 438.21 | 448.33 | 0.375 | 7 |
| AVGO | 346.06 | 350.87 | 0.263 | 3 |
| PDD | 90.77 | 91.54 | 0.255 | 6 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.