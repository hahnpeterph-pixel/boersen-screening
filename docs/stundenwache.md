# Stundenwache

Stand: 2026-12-31 · 233 Werte mit Stundendaten · erstellt 2027-01-01 00:09 UTC

> **Sitzung noch nicht abgeschlossen.** 21 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 2, 4, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (16)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| MA | 663.055 | 663.94 | 0.085 | 0 |
| SPG | 218.105 | 218.42 | 0.091 | 0 |
| AVGO | 385.26 | 386.71 | 0.094 | 0 |
| PLD | 127.53 | 127.79 | 0.109 | 0 |
| MO | 76.2909 | 76.56 | 0.174 | 0 |
| DUK | 126.75 | 127.05 | 0.178 | 0 |
| CM | 102.34 | 102.63 | 0.189 | 0 |
| TD | 108.06 | 108.345 | 0.194 | 0 |
| PGR | 229.425 | 230.21 | 0.219 | 0 |
| DE | 612.68 | 615.72 | 0.244 | 0 |
| JNJ | 256.03 | 257.0 | 0.245 | 0 |
| APH | 75.38 | 76.03 | 0.278 | 0 |
| TXN | 280.66 | 283.75 | 0.289 | 0 |
| RY | 178.84 | 179.63 | 0.366 | 0 |
| MSFT | 452.99 | 456.99 | 0.391 | 0 |
| GD | 377.615 | 380.33 | 0.453 | 0 |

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