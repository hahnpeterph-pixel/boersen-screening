# Stimmung und Tiefs – Auswertung

Stand: 19.12.2026 05:16 UTC. Grundlage: puffer_je_tief.csv.gz, nur Tiefs mit mindestens 63 beobachteten Tagen. Haelt = KO faellt in 63 Tagen nicht (benoetigt_atr <= Puffer), wie in heute.py.

Lesart: Zuerst je Wert verglichen (unruhig gegen ruhig bzw. Angst gegen Gier), nur Werte mit je mindestens 10 Faellen in beiden Lagen. Die Gesamtzeile ist nur zur Orientierung.

## US-Werte gegen VIX

92187 Tiefs, 235 Werte, Zeitraum 01/2011 bis 10/2026.

| Lage | Faelle | haelt 1,5 ATR | haelt 2 ATR | haelt 3 ATR | Median benoetigt |
|---|---|---|---|---|---|
| ruhig | 37298 | 41 % | 47 % | 58 % | 2,26 ATR |
| normal | 33464 | 45 % | 51 % | 63 % | 1,90 ATR |
| unruhig | 21425 | 54 % | 61 % | 73 % | 1,23 ATR |

**Je Wert (unruhig gegen ruhig), 232 Werte vergleichbar:**

| Puffer | Median Unterschied haelt | Werte schlechter | Werte besser |
|---|---|---|---|
| 1,00 ATR | +11,7 Pp | 19 | 209 |
| 1,50 ATR | +12,5 Pp | 18 | 209 |
| 2,00 ATR | +14,0 Pp | 14 | 215 |
| 2,50 ATR | +14,2 Pp | 15 | 213 |
| 3,00 ATR | +14,4 Pp | 11 | 218 |
| 4,00 ATR | +15,0 Pp | 11 | 218 |
| 5,00 ATR | +13,4 Pp | 11 | 218 |
| 7,00 ATR | +10,0 Pp | 10 | 217 |
| 10,00 ATR | +5,7 Pp | 7 | 205 |

Benoetigter Puffer (unruhig minus ruhig), Median ueber die Werte: -1,03 ATR.

Staerkste Unterschiede bei 2 ATR (haelt ruhig → unruhig):

- APP: 56 % (50) → 34 % (47)
- LMT: 58 % (173) → 47 % (106)
- SPOT: 51 % (74) → 42 % (79)
- ADBE: 52 % (189) → 42 % (85)
- NOW: 59 % (179) → 52 % (91)
- UPS: 31 % (153) → 65 % (113)
- GE: 32 % (153) → 66 % (107)
- GFS: 11 % (38) → 52 % (33)

## Deutsche Werte gegen gemessene DAX-Schwankung (kein VDAX-NEW verfuegbar)

0 Tiefs, 0 Werte, Zeitraum – bis –.

| Lage | Faelle | haelt 1,5 ATR | haelt 2 ATR | haelt 3 ATR | Median benoetigt |
|---|---|---|---|---|---|
| ruhig | 0 | – % | – % | – % | – ATR |
| normal | 0 | – % | – % | – % | – ATR |
| unruhig | 0 | – % | – % | – % | – ATR |

**Je Wert (unruhig gegen ruhig), 0 Werte vergleichbar:**

Zu wenige Faelle je Wert fuer einen Vergleich.

## US-Werte gegen Fear & Greed

91751 Tiefs, 235 Werte, Zeitraum 01/2011 bis 10/2026.

| Lage | Faelle | haelt 1,5 ATR | haelt 2 ATR | haelt 3 ATR | Median benoetigt |
|---|---|---|---|---|---|
| Angst | 41098 | 48 % | 55 % | 66 % | 1,61 ATR |
| neutral | 13496 | 43 % | 49 % | 60 % | 2,08 ATR |
| Gier | 37157 | 43 % | 49 % | 61 % | 2,07 ATR |

**Je Wert (Angst gegen Gier), 232 Werte vergleichbar:**

| Puffer | Median Unterschied haelt | Werte schlechter | Werte besser |
|---|---|---|---|
| 1,00 ATR | +4,9 Pp | 37 | 182 |
| 1,50 ATR | +5,7 Pp | 46 | 178 |
| 2,00 ATR | +5,8 Pp | 41 | 185 |
| 2,50 ATR | +5,5 Pp | 43 | 175 |
| 3,00 ATR | +5,5 Pp | 42 | 177 |
| 4,00 ATR | +4,3 Pp | 46 | 175 |
| 5,00 ATR | +3,5 Pp | 52 | 163 |
| 7,00 ATR | +2,0 Pp | 74 | 146 |
| 10,00 ATR | +1,3 Pp | 68 | 133 |

Benoetigter Puffer (Angst minus Gier), Median ueber die Werte: -0,43 ATR.

Staerkste Unterschiede bei 2 ATR (haelt Gier → Angst):

- APP: 69 % (58) → 39 % (84)
- ARM: 67 % (21) → 41 % (39)
- CRWD: 68 % (69) → 52 % (71)
- CEG: 65 % (46) → 50 % (58)
- CMCSA: 56 % (170) → 45 % (191)
- COST: 44 % (176) → 67 % (183)
- UPS: 34 % (161) → 57 % (192)
- GFS: 23 % (44) → 50 % (58)

Je Wert, Tief-Position (1, 2, 3+) und Lage: docs/stimmung_halten.csv (fuer die Kaufvorlage: "Bei heutiger Lage hielt Tief N dieses Werts x %").
