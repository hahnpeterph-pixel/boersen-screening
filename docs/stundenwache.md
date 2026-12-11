# Stundenwache

Stand: 2026-12-11 · 233 Werte mit Stundendaten · erstellt 2026-12-11 21:51 UTC

> **Sitzung noch nicht abgeschlossen.** 5 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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

## Tief angetestet (24)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| NOW | 75.48 | 75.54 | 0.015 | 0 |
| PG | 172.99 | 173.03 | 0.017 | 0 |
| CCEP | 117.265 | 117.305 | 0.017 | 0 |
| USB | 52.44 | 52.4701 | 0.021 | 0 |
| PM | 179.29 | 179.41 | 0.026 | 0 |
| NET | 308.57 | 309.33 | 0.029 | 0 |
| CEG | 225.44 | 225.83 | 0.034 | 0 |
| NEE | 79.975 | 80.03 | 0.034 | 0 |
| CB | 356.02 | 356.23 | 0.034 | 0 |
| AXP | 300.2 | 300.5 | 0.043 | 0 |
| SBUX | 102.59 | 102.73 | 0.056 | 0 |
| BLK | 1084.96 | 1086.98 | 0.068 | 0 |
| CVX | 198.095 | 198.42 | 0.074 | 0 |
| CL | 96.41 | 96.59 | 0.09 | 0 |
| BNS | 79.42 | 79.64 | 0.122 | 0 |
| UNH | 339.9 | 341.65 | 0.166 | 0 |
| BMO | 149.13 | 150.03 | 0.22 | 0 |
| GS | 786.11 | 792.35 | 0.247 | 0 |
| ORCL | 95.525 | 97.2 | 0.256 | 0 |
| IBM | 272.4015 | 275.52 | 0.283 | 0 |
| WELL | 249.93 | 251.32 | 0.284 | 0 |
| UBER | 59.81 | 60.38 | 0.288 | 0 |
| DHR | 220.69 | 222.41 | 0.293 | 0 |
| SPG | 226.05 | 227.9 | 0.477 | 0 |

## Swing-Hoch ueberwunden (12)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| CHTR | 156.56 | 175.85 | 1.976 | 7 |
| UL | 49.355 | 50.885 | 1.736 | 9 |
| ABNB | 185.76 | 189.59 | 0.682 | 7 |
| META | 669.3 | 687.5 | 0.669 | 7 |
| VRSK | 206.66 | 210.995 | 0.653 | 7 |
| IBN | 1652.0 | 1677.2 | 0.631 | 4 |
| SPCX | 140.76 | 144.86 | 0.515 | 4 |
| SHOP | 157.27 | 161.45 | 0.463 | 1 |
| BKNG | 153.27 | 155.42 | 0.417 | 7 |
| APP | 438.21 | 448.33 | 0.375 | 7 |
| AVGO | 346.06 | 350.87 | 0.263 | 3 |
| PDD | 90.77 | 91.54 | 0.255 | 6 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.