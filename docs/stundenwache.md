# Stundenwache

Stand: 2026-12-09 · 233 Werte mit Stundendaten · erstellt 2026-12-09 18:49 UTC

> **Sitzung noch nicht abgeschlossen.** 206 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| NEE | 84.595 | 84.58 | -0.01 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (4)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| LLY | 1406.79 | 1415.86 | 0.243 | 0 |
| TTE | 80.53 | 80.88 | 0.268 | 0 |
| TRV | 404.01 | 406.74 | 0.376 | 0 |
| VLO | 340.43 | 345.0785 | 0.424 | 0 |

## Swing-Hoch ueberwunden (23)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| CSCO | 97.24 | 119.77 | 4.878 | 5 |
| FTNT | 139.03 | 177.52 | 3.843 | 5 |
| IBM | 248.94 | 284.36 | 3.433 | 5 |
| CHTR | 156.56 | 180.98 | 2.535 | 5 |
| RIO | 58.06 | 61.81 | 2.35 | 9 |
| UL | 49.355 | 50.86 | 1.671 | 9 |
| REGN | 1013.73 | 1055.3 | 1.51 | 5 |
| AXON | 371.63 | 402.22 | 1.368 | 5 |
| GSK | 19.525 | 19.99 | 1.131 | 9 |
| CMCSA | 26.19 | 27.105 | 1.096 | 5 |
| CCEP | 118.8 | 121.195 | 1.021 | 5 |
| SPOT | 636.04 | 649.67 | 0.716 | 5 |
| VRSK | 206.66 | 210.755 | 0.622 | 5 |
| SNPS | 433.8 | 447.1 | 0.593 | 5 |
| CSGP | 33.22 | 34.085 | 0.557 | 5 |
| ABNB | 185.76 | 188.72 | 0.518 | 5 |
| DIS | 131.64 | 132.68 | 0.374 | 5 |
| PLTR | 184.885 | 187.89 | 0.322 | 5 |
| CDW | 180.43 | 182.715 | 0.282 | 5 |
| BKNG | 153.27 | 154.73 | 0.28 | 5 |
| IBN | 1652.0 | 1659.8 | 0.191 | 7 |
| GE | 341.97 | 343.58 | 0.165 | 5 |
| V | 438.12 | 439.39 | 0.151 | 5 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.