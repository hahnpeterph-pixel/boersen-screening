# Stundenwache

Stand: 2026-12-15 · 233 Werte mit Stundendaten · erstellt 2026-12-15 14:39 UTC

> **Sitzung noch nicht abgeschlossen.** 206 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 1, 2, 5, 6, 7). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| GE | 335.31 | 334.425 | -0.099 | 1 |
| C | 105.46 | 105.43 | -0.01 | 1 |

## Tief zurueckerobert (0)

Keine.

## Tief angetestet (9)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| TMO | 665.355 | 665.74 | 0.022 | 0 |
| GEHC | 76.29 | 76.345 | 0.028 | 0 |
| ADBE | 199.92 | 200.455 | 0.063 | 0 |
| MRNA | 225.72 | 226.825 | 0.07 | 0 |
| CRWD | 222.16 | 223.345 | 0.072 | 0 |
| LULU | 92.7033 | 93.096 | 0.085 | 0 |
| MRK | 135.93 | 136.285 | 0.111 | 0 |
| CTAS | 218.245 | 218.96 | 0.152 | 0 |
| GM | 80.94 | 81.78 | 0.305 | 0 |

## Swing-Hoch ueberwunden (11)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| UL | 49.355 | 51.12 | 2.175 | 7 |
| CHTR | 156.56 | 175.365 | 2.022 | 1 |
| SHOP | 157.27 | 168.64 | 1.333 | 1 |
| SPCX | 140.76 | 148.505 | 1.122 | 1 |
| MCD | 284.02 | 288.145 | 0.871 | 1 |
| VRSK | 206.66 | 211.23 | 0.765 | 1 |
| IBN | 1652.0 | 1674.0 | 0.636 | 7 |
| AVGO | 346.06 | 356.23 | 0.571 | 1 |
| ORCL | 103.85 | 106.9 | 0.497 | 1 |
| AMT | 191.0 | 191.52 | 0.14 | 1 |
| ABNB | 185.76 | 186.07 | 0.056 | 1 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.