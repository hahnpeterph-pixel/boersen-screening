# Stimmung und Tiefs – Auswertung

Stand: 02.01.2027 06:14 UTC. Grundlage: puffer_je_tief.csv.gz, nur Tiefs mit mindestens 63 beobachteten Tagen. Haelt = KO faellt in 63 Tagen nicht (benoetigt_atr <= Puffer), wie in heute.py.

Lesart: Zuerst je Wert verglichen (unruhig gegen ruhig bzw. Angst gegen Gier), nur Werte mit je mindestens 10 Faellen in beiden Lagen. Die Gesamtzeile ist nur zur Orientierung.

## US-Werte gegen VIX

92381 Tiefs, 235 Werte, Zeitraum 01/2011 bis 10/2026.

| Lage | Faelle | haelt 1,5 ATR | haelt 2 ATR | haelt 3 ATR | Median benoetigt |
|---|---|---|---|---|---|
| ruhig | 37424 | 41 % | 47 % | 58 % | 2,26 ATR |
| normal | 33531 | 45 % | 51 % | 63 % | 1,90 ATR |
| unruhig | 21426 | 54 % | 61 % | 73 % | 1,23 ATR |

**Je Wert (unruhig gegen ruhig), 232 Werte vergleichbar:**

| Puffer | Median Unterschied haelt | Werte schlechter | Werte besser |
|---|---|---|---|
| 1,00 ATR | +11,9 Pp | 18 | 208 |
| 1,50 ATR | +12,6 Pp | 18 | 210 |
| 2,00 ATR | +14,0 Pp | 14 | 215 |
| 2,50 ATR | +14,2 Pp | 15 | 213 |
| 3,00 ATR | +14,7 Pp | 11 | 219 |
| 4,00 ATR | +15,1 Pp | 12 | 218 |
| 5,00 ATR | +13,4 Pp | 11 | 219 |
| 7,00 ATR | +10,0 Pp | 10 | 218 |
| 10,00 ATR | +5,7 Pp | 7 | 205 |

Benoetigter Puffer (unruhig minus ruhig), Median ueber die Werte: -1,02 ATR.

Staerkste Unterschiede bei 2 ATR (haelt ruhig → unruhig):

- APP: 55 % (51) → 34 % (47)
- LMT: 58 % (173) → 47 % (106)
- SPOT: 52 % (75) → 42 % (79)
- ADBE: 52 % (189) → 42 % (85)
- NOW: 59 % (179) → 52 % (91)
- UPS: 31 % (153) → 65 % (113)
- GE: 32 % (153) → 66 % (107)
- GFS: 10 % (39) → 52 % (33)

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

91945 Tiefs, 235 Werte, Zeitraum 01/2011 bis 10/2026.

| Lage | Faelle | haelt 1,5 ATR | haelt 2 ATR | haelt 3 ATR | Median benoetigt |
|---|---|---|---|---|---|
| Angst | 41291 | 48 % | 55 % | 66 % | 1,61 ATR |
| neutral | 13496 | 43 % | 49 % | 60 % | 2,08 ATR |
| Gier | 37158 | 43 % | 49 % | 61 % | 2,07 ATR |

**Je Wert (Angst gegen Gier), 232 Werte vergleichbar:**

| Puffer | Median Unterschied haelt | Werte schlechter | Werte besser |
|---|---|---|---|
| 1,00 ATR | +4,9 Pp | 39 | 181 |
| 1,50 ATR | +5,7 Pp | 48 | 178 |
| 2,00 ATR | +5,9 Pp | 44 | 184 |
| 2,50 ATR | +5,6 Pp | 44 | 172 |
| 3,00 ATR | +5,3 Pp | 45 | 176 |
| 4,00 ATR | +4,3 Pp | 48 | 174 |
| 5,00 ATR | +3,3 Pp | 52 | 162 |
| 7,00 ATR | +2,0 Pp | 72 | 146 |
| 10,00 ATR | +1,3 Pp | 66 | 133 |

Benoetigter Puffer (Angst minus Gier), Median ueber die Werte: -0,42 ATR.

Staerkste Unterschiede bei 2 ATR (haelt Gier → Angst):

- APP: 69 % (58) → 39 % (85)
- ARM: 67 % (21) → 41 % (39)
- CRWD: 68 % (69) → 51 % (73)
- CEG: 65 % (46) → 48 % (60)
- CMCSA: 56 % (170) → 45 % (192)
- COST: 44 % (176) → 67 % (183)
- UPS: 34 % (161) → 57 % (192)
- GFS: 23 % (44) → 49 % (59)

Je Wert, Tief-Position (1, 2, 3+) und Lage: docs/stimmung_halten.csv (fuer die Kaufvorlage: "Bei heutiger Lage hielt Tief N dieses Werts x %").
