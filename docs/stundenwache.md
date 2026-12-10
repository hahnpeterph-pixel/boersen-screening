# Stundenwache

Stand: 2026-12-10 · 233 Werte mit Stundendaten · erstellt 2026-12-10 20:44 UTC

> **Sitzung noch nicht abgeschlossen.** 2 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (3)

Schluss unter dem juengsten Swing-Tief. Die Sequenz ist gerissen.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| APH | 75.14 | 73.36 | -0.418 | 5 |
| PGR | 228.04 | 227.225 | -0.161 | 4 |
| COST | 1065.5699 | 1064.33 | -0.066 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (16)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| SAN | 10.522 | 10.522 | 0.0 | 0 |
| BLK | 1095.0 | 1095.1 | 0.003 | 0 |
| ODFL | 169.1 | 169.31 | 0.031 | 0 |
| CM | 104.95 | 105.04 | 0.031 | 0 |
| NEM | 108.015 | 108.18 | 0.036 | 0 |
| BMO | 153.73 | 154.02 | 0.071 | 0 |
| SNDK | 86.01 | 87.015 | 0.089 | 0 |
| MSTR | 63.48 | 64.4849 | 0.13 | 0 |
| GE | 334.71 | 336.835 | 0.22 | 0 |
| TD | 110.785 | 111.4 | 0.247 | 0 |
| LOW | 227.48 | 229.08 | 0.272 | 0 |
| BRK-B | 561.76 | 564.19 | 0.285 | 0 |
| MPC | 354.35 | 358.12 | 0.3 | 0 |
| CNQ | 46.435 | 46.83 | 0.362 | 0 |
| PCAR | 106.22 | 107.6 | 0.397 | 0 |
| DIS | 131.79 | 132.915 | 0.413 | 0 |

## Swing-Hoch ueberwunden (9)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| CSCO | 97.24 | 116.78 | 4.164 | 7 |
| FTNT | 139.03 | 171.52 | 3.16 | 7 |
| RIO | 58.06 | 61.21 | 1.959 | 9 |
| CHTR | 156.56 | 174.96 | 1.88 | 7 |
| UL | 49.355 | 50.44 | 1.226 | 9 |
| VRSK | 206.66 | 211.66 | 0.736 | 7 |
| SNPS | 433.8 | 442.85 | 0.407 | 7 |
| IBN | 1652.0 | 1660.0 | 0.196 | 7 |
| BHP | 58.54 | 58.57 | 0.022 | 6 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.