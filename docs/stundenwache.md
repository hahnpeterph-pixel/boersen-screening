# Stundenwache

Stand: 2026-12-16 · 233 Werte mit Stundendaten · erstellt 2026-12-16 15:56 UTC

> **Sitzung noch nicht abgeschlossen.** 206 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 2, 3, 5, 6, 7, 8). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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

## Tief angetestet (10)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| DUK | 123.33 | 123.54 | 0.118 | 0 |
| UPS | 106.37 | 106.8 | 0.161 | 0 |
| SCCO | 131.81 | 133.305 | 0.31 | 0 |
| SAN | 9.866 | 9.96 | 0.338 | 0 |
| AXP | 286.05 | 288.53 | 0.362 | 0 |
| KO | 91.69 | 92.76 | 0.688 | 0 |
| UNH | 325.3 | 335.83 | 1.168 | 0 |
| MO | 72.69 | 74.73 | 1.199 | 0 |
| MNST | 42.64 | 43.98 | 1.243 | 0 |
| PG | 169.72 | 172.6 | 1.262 | 0 |

## Swing-Hoch ueberwunden (12)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| UL | 49.355 | 50.6 | 1.51 | 8 |
| SPCX | 140.76 | 147.945 | 1.17 | 2 |
| ORCL | 103.85 | 110.3114 | 1.077 | 2 |
| AVGO | 346.06 | 358.45 | 0.718 | 2 |
| WDC | 321.8 | 335.26 | 0.595 | 2 |
| AMT | 191.0 | 193.17 | 0.584 | 2 |
| DHR | 225.66 | 228.19 | 0.466 | 2 |
| ARM | 165.39 | 168.44 | 0.272 | 2 |
| MU | 774.8 | 786.27 | 0.204 | 2 |
| ASML | 1234.0 | 1239.2 | 0.113 | 3 |
| GEV | 747.92 | 750.46 | 0.064 | 2 |
| AMD | 438.98 | 439.25 | 0.009 | 2 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.