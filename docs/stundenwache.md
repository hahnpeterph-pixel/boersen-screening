# Stundenwache

Stand: 2026-12-30 · 233 Werte mit Stundendaten · erstellt 2026-12-31 00:24 UTC

> **Sitzung noch nicht abgeschlossen.** 6 Werte haben weniger als 7 Stundenkerzen (erfasste Stunden: 2, 5, 6, 7, 8, 9). Bei diesen ist "Schluss" der Stand im Moment des Abrufs, nicht der Tagesschluss - die Urteile koennen sich bis Handelsende noch drehen.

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
| CRM | 153.9 | 152.93 | -0.203 | 3 |

## Tief zurueckerobert (1)

Im Tagesverlauf unter der Marke, am Ende darueber. Das ist der Fall, den die Tageskerze verschluckt.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| GEV | 805.01 | 806.675 | 0.056 | 6 |

## Tief angetestet (11)

Docht bis unter die Marke, kein Stundenschluss darunter.

| Wert | Marke | Schluss | Abstand (ATR) | Stunden dahinter |
|---|---|---|---|---|
| TMUS | 167.96 | 168.04 | 0.019 | 0 |
| CCEP | 115.3 | 115.34 | 0.021 | 0 |
| SHW | 336.87 | 337.12 | 0.03 | 0 |
| COF | 166.54 | 166.78 | 0.073 | 0 |
| HD | 323.9 | 324.35 | 0.08 | 0 |
| WFC | 78.335 | 78.47 | 0.087 | 0 |
| LOW | 215.015 | 215.45 | 0.099 | 0 |
| UPS | 114.085 | 114.43 | 0.16 | 0 |
| GOOGL | 279.87 | 281.82 | 0.246 | 0 |
| ETN | 327.94 | 331.15 | 0.337 | 0 |
| RTX | 207.395 | 209.26 | 0.501 | 0 |

## Swing-Hoch ueberwunden (46)

| Wert | Hoch | Schluss | Abstand (ATR) | Stunden darueber |
|---|---|---|---|---|
| PSX | 239.98 | 260.11 | 3.063 | 7 |
| CSCO | 124.49 | 137.33 | 2.9 | 7 |
| UL | 49.355 | 51.01 | 2.348 | 9 |
| BTI | 44.7 | 45.73 | 1.487 | 9 |
| ABT | 108.47 | 111.43 | 1.313 | 7 |
| FTNT | 204.5 | 214.79 | 1.238 | 7 |
| BBVA | 21.41 | 21.84 | 1.132 | 9 |
| CB | 358.27 | 364.2 | 1.119 | 7 |
| UBS | 37.56 | 38.26 | 1.072 | 9 |
| DXCM | 80.04 | 81.99 | 1.008 | 7 |
| PAYX | 111.28 | 114.26 | 0.981 | 7 |
| BNS | 79.51 | 80.54 | 0.981 | 7 |
| ADP | 315.32 | 321.375 | 0.963 | 6 |
| ZS | 293.87 | 304.55 | 0.854 | 7 |
| GSK | 18.975 | 19.235 | 0.811 | 9 |
| PANW | 506.91 | 522.9 | 0.78 | 7 |
| EQNR | 388.7 | 395.2 | 0.778 | 8 |
| NET | 400.31 | 417.02 | 0.766 | 7 |
| TTE | 79.57 | 80.71 | 0.758 | 9 |
| CPRT | 33.09 | 33.67 | 0.717 | 7 |
| SNY | 99.55 | 100.48 | 0.68 | 9 |
| SHEL | 38.43 | 38.925 | 0.662 | 9 |
| PGR | 229.28 | 231.64 | 0.618 | 7 |
| MCK | 1095.08 | 1105.24 | 0.541 | 7 |
| TSM | 2140.0 | 2175.0 | 0.524 | 4 |
| SNOW | 300.486 | 306.85 | 0.512 | 7 |
| PLTR | 209.55 | 212.81 | 0.451 | 6 |
| BP | 5.704 | 5.764 | 0.434 | 9 |
| DDOG | 198.0 | 202.43 | 0.424 | 7 |
| MAR | 405.34 | 408.375 | 0.404 | 7 |
| SMFG | 2973.0 | 2997.0 | 0.379 | 7 |
| MFG | 7559.0 | 7629.0 | 0.338 | 7 |
| TMO | 717.64 | 723.135 | 0.335 | 6 |
| MPC | 372.94 | 376.09 | 0.292 | 7 |
| BMO | 147.55 | 148.2 | 0.28 | 7 |
| MO | 76.8 | 77.225 | 0.269 | 7 |
| MRNA | 255.08 | 259.79 | 0.248 | 7 |
| AZN | 138.12 | 138.6 | 0.208 | 9 |
| WDAY | 167.94 | 168.64 | 0.159 | 7 |
| TRV | 384.42 | 385.45 | 0.157 | 7 |
| IBM | 284.37 | 285.54 | 0.154 | 4 |
| ANET | 231.83 | 233.26 | 0.152 | 7 |
| SAN | 10.748 | 10.776 | 0.144 | 9 |
| CDW | 188.86 | 189.69 | 0.139 | 6 |
| CNQ | 46.25 | 46.3 | 0.05 | 7 |
| VLO | 374.95 | 374.98 | 0.003 | 1 |

## Reihen unstimmig - kein Urteil (0)

Keine.

---

Alle Werte einzeln mit allen Rohzahlen: `stundenwache.csv`. Der Abstand zum eigenen Knock-out steht bewusst nicht hier - Positionsdaten bleiben ausserhalb des Repos.