# Stundenwache

Stand: 2026-12-31 · 233 Werte mit Stundendaten · erstellt 2027-01-01 02:50 UTC

> **Sitzung noch nicht abgeschlossen.** 18 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 2, 4, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| HSBC | 12.154 | 12.1488 | -0.022 | 3 |

## Tief zurueckerobert (1)

Im Tagesverlauf unter der Marke, am Ende darueber. Das ist der Fall, den die Tageskerze verschluckt.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| DXCM | 80.95 | 81.9 | 0.509 | 1 |

## Tief angetestet (26)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| ODFL | 168.3 | 168.55 | 0.068 | 0 |
| KO | 93.12 | 93.24 | 0.101 | 0 |
| HON | 226.76 | 227.26 | 0.105 | 0 |
| SNPS | 403.54 | 405.36 | 0.105 | 0 |
| PLD | 127.53 | 127.79 | 0.109 | 0 |
| BNY | 138.35 | 138.675 | 0.139 | 0 |
| CDNS | 266.4 | 268.15 | 0.15 | 0 |
| AMGN | 468.83 | 470.28 | 0.172 | 0 |
| EQIX | 1045.53 | 1049.24 | 0.177 | 0 |
| XEL | 78.35 | 78.57 | 0.186 | 0 |
| NEE | 82.01 | 82.24 | 0.189 | 0 |
| CSX | 48.98 | 49.15 | 0.217 | 0 |
| TMUS | 167.8 | 168.79 | 0.249 | 0 |
| SPGI | 464.76 | 466.77 | 0.252 | 0 |
| MDT | 92.19 | 92.62 | 0.261 | 0 |
| ROST | 194.31 | 195.43 | 0.276 | 0 |
| MCHP | 64.31 | 65.06 | 0.299 | 0 |
| PDD | 85.75 | 86.45 | 0.3 | 0 |
| KDP | 32.81 | 33.02 | 0.302 | 0 |
| PANW | 507.78 | 513.98 | 0.303 | 0 |
| C | 109.1 | 109.69 | 0.314 | 0 |
| ORLY | 88.08 | 88.66 | 0.33 | 0 |
| CMCSA | 27.05 | 27.28 | 0.372 | 0 |
| GD | 377.53 | 380.33 | 0.467 | 0 |
| WDAY | 165.23 | 167.457 | 0.538 | 0 |
| CTSH | 60.7 | 61.59 | 0.549 | 0 |

## Swing-Hoch ueberwunden (21)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| PSX | 239.98 | 260.29 | 3.158 | 7 |
| UL | 49.355 | 50.8501 | 2.121 | 4 |
| CPRT | 33.09 | 33.94 | 1.206 | 7 |
| SNOW | 300.486 | 312.84 | 1.138 | 7 |
| BTI | 44.7 | 45.47 | 1.112 | 4 |
| SHEL | 38.43 | 39.236 | 1.078 | 4 |
| UBS | 37.56 | 38.26 | 1.072 | 9 |
| BP | 5.704 | 5.835 | 0.948 | 4 |
| PAYX | 111.28 | 113.9 | 0.902 | 7 |
| EQNR | 388.7 | 395.2 | 0.778 | 8 |
| ABT | 108.47 | 110.0 | 0.704 | 7 |
| GSK | 18.975 | 19.195 | 0.686 | 4 |
| MPC | 372.94 | 379.21 | 0.589 | 7 |
| SCCO | 143.74 | 145.935 | 0.479 | 7 |
| CNQ | 46.25 | 46.63 | 0.393 | 7 |
| SMFG | 2973.0 | 2997.0 | 0.379 | 7 |
| MFG | 7559.0 | 7629.0 | 0.338 | 7 |
| VLO | 374.95 | 378.54 | 0.329 | 7 |
| DDOG | 198.0 | 200.7 | 0.253 | 6 |
| AZN | 138.12 | 138.48 | 0.156 | 4 |
| TSM | 2140.0 | 2150.0 | 0.151 | 5 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.