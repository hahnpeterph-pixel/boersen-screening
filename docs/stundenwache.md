# Stundenwache

Stand: 2026-12-14 · 233 Werte mit Stundendaten · erstellt 2026-12-15 12:23 UTC

> **Sitzung noch nicht abgeschlossen.** 20 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 5, 6, 7). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

Marken sind das juengste Swing-Tief und das juengste Swing-Hoch aus `tiefs_regel.py`, also dieselben wie im Tagesbericht. Geprueft wird nur, was der letzte Handelstag auf Stundenbasis damit gemacht hat.

Lesart der Urteile:

- **gebrochen** - eine Stundenkerze hat jenseits der Marke geschlossen
- **zurueckerobert** - im Tagesverlauf drunter gewesen, am Ende darueber geschlossen. Auf der Tageskerze nicht erkennbar.
- **angetestet** - nur mit dem Docht beruehrt, kein Schluss dahinter
- **unklar** - Stunden- und Tagesreihe passen nicht zusammen, siehe unten

## Tief gebrochen (2)

Schluss unter dem juengsten Swing-Tief. Die Sequenz ist gerissen.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| BP | 5.336 | 5.324 | -0.098 | 1 |
| EQNR | 361.3 | 361.1 | -0.022 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (13)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| NEM | 103.43 | 103.44 | 0.002 | 0 |
| TTE | 74.32 | 74.33 | 0.006 | 0 |
| HON | 224.08 | 224.17 | 0.014 | 0 |
| SHEL | 35.195 | 35.205 | 0.014 | 0 |
| BLK | 1071.47 | 1072.0 | 0.019 | 0 |
| FDX | 293.83 | 294.145 | 0.04 | 0 |
| SYK | 292.37 | 292.87 | 0.05 | 0 |
| ROP | 456.12 | 456.98 | 0.069 | 0 |
| CNQ | 44.03 | 44.13 | 0.087 | 0 |
| SAN | 10.112 | 10.154 | 0.145 | 0 |
| PG | 172.36 | 172.715 | 0.149 | 0 |
| PAYX | 108.57 | 109.29 | 0.25 | 0 |
| KO | 92.89 | 93.425 | 0.325 | 0 |

## Swing-Hoch ueberwunden (9)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| UL | 49.355 | 51.27 | 2.36 | 5 |
| CHTR | 156.56 | 174.6 | 1.84 | 7 |
| SPCX | 140.76 | 146.86 | 0.826 | 7 |
| VRSK | 206.66 | 211.84 | 0.812 | 7 |
| SHOP | 157.27 | 164.18 | 0.796 | 7 |
| MCD | 284.02 | 287.52 | 0.698 | 7 |
| IBN | 1652.0 | 1674.0 | 0.636 | 7 |
| AVGO | 346.06 | 348.11 | 0.113 | 7 |
| ABNB | 185.76 | 185.78 | 0.004 | 7 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.