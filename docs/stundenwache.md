# Stundenwache

Stand: 2026-12-10 · 233 Werte mit Stundendaten · erstellt 2026-12-11 07:43 UTC

> **Sitzung noch nicht abgeschlossen.** 5 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 4, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| APH | 75.14 | 73.26 | -0.441 | 5 |
| PGR | 228.04 | 227.33 | -0.14 | 4 |
| SNDK | 86.01 | 85.45 | -0.049 | 1 |
| GS | 791.25 | 790.245 | -0.036 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (26)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| SNOW | 279.25 | 279.39 | 0.007 | 0 |
| PLD | 124.45 | 124.49 | 0.017 | 0 |
| ODFL | 168.61 | 168.76 | 0.022 | 0 |
| HON | 227.07 | 227.24 | 0.025 | 0 |
| CVS | 81.95 | 82.04 | 0.038 | 0 |
| AXP | 301.74 | 302.09 | 0.046 | 0 |
| SPGI | 460.17 | 460.69 | 0.047 | 0 |
| ON | 61.42 | 61.64 | 0.05 | 0 |
| DHR | 221.85 | 222.18 | 0.053 | 0 |
| LIN | 507.37 | 508.03 | 0.065 | 0 |
| AMZN | 249.19 | 249.9 | 0.078 | 0 |
| BNY | 139.58 | 139.93 | 0.086 | 0 |
| NEE | 82.28 | 82.43 | 0.097 | 0 |
| SCHW | 92.2 | 92.45 | 0.102 | 0 |
| ACN | 238.42 | 240.05 | 0.149 | 0 |
| MDLZ | 65.17 | 65.37 | 0.16 | 0 |
| CNQ | 46.43 | 46.63 | 0.183 | 0 |
| SBUX | 103.72 | 104.2 | 0.186 | 0 |
| DIS | 131.79 | 132.44 | 0.238 | 0 |
| UPS | 108.45 | 109.22 | 0.264 | 0 |
| DUK | 128.59 | 129.09 | 0.276 | 0 |
| PYPL | 53.989 | 54.55 | 0.29 | 0 |
| MPC | 354.3 | 358.19 | 0.31 | 0 |
| XOM | 160.04 | 161.01 | 0.332 | 0 |
| MAR | 418.39 | 421.19 | 0.35 | 0 |
| KDP | 32.74 | 33.085 | 0.356 | 0 |

## Swing-Hoch ueberwunden (9)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| CSCO | 97.24 | 116.08 | 4.007 | 7 |
| FTNT | 139.03 | 171.365 | 3.145 | 7 |
| RIO | 58.06 | 61.21 | 1.959 | 9 |
| CHTR | 156.56 | 174.64 | 1.842 | 7 |
| UL | 49.355 | 50.44 | 1.222 | 9 |
| VRSK | 206.66 | 211.29 | 0.681 | 7 |
| IBN | 1652.0 | 1671.8 | 0.498 | 1 |
| SNPS | 433.8 | 442.205 | 0.378 | 7 |
| APP | 438.21 | 438.47 | 0.009 | 5 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.