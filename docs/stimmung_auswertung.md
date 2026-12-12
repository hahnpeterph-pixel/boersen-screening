# Stimmung und Tiefs – Auswertung

Stand: 12.12.2026 08:14 UTC. Grundlage: puffer_je_tief.csv.gz, nur Tiefs mit mindestens 63 beobachteten Tagen. Haelt = KO faellt in 63 Tagen nicht (benoetigt_atr <= Puffer), wie in heute.py.

Lesart: Zuerst je Wert verglichen (unruhig gegen ruhig bzw. Angst gegen Gier), nur Werte mit je mindestens 10 Faellen in beiden Lagen. Die Gesamtzeile ist nur zur Orientierung.

## US-Werte gegen VIX

90356 Tiefs, 231 Werte, Zeitraum 01/2011 bis 09/2026.

| Lage | Faelle | haelt 1,5 ATR | haelt 2 ATR | haelt 3 ATR | Median benoetigt |
|---|---|---|---|---|---|
| ruhig | 36523 | 41 % | 47 % | 58 % | 2,26 ATR |
| normal | 32772 | 45 % | 51 % | 63 % | 1,90 ATR |
| unruhig | 21061 | 54 % | 61 % | 73 % | 1,24 ATR |

**Je Wert (unruhig gegen ruhig), 228 Werte vergleichbar:**

| Puffer | Median Unterschied haelt | Werte schlechter | Werte besser |
|---|---|---|---|
| 1,00 ATR | +11,7 Pp | 19 | 205 |
| 1,50 ATR | +12,4 Pp | 19 | 205 |
| 2,00 ATR | +13,8 Pp | 14 | 211 |
| 2,50 ATR | +14,1 Pp | 15 | 209 |
| 3,00 ATR | +14,4 Pp | 11 | 214 |
| 4,00 ATR | +15,0 Pp | 11 | 214 |
| 5,00 ATR | +13,2 Pp | 12 | 213 |
| 7,00 ATR | +10,0 Pp | 11 | 213 |
| 10,00 ATR | +5,8 Pp | 7 | 202 |

Benoetigter Puffer (unruhig minus ruhig), Median ueber die Werte: -1,02 ATR.

Staerkste Unterschiede bei 2 ATR (haelt ruhig → unruhig):

- APP: 56 % (50) → 34 % (47)
- LMT: 59 % (172) → 47 % (106)
- SPOT: 51 % (74) → 42 % (79)
- ADBE: 52 % (189) → 42 % (85)
- NOW: 59 % (178) → 52 % (91)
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

89929 Tiefs, 231 Werte, Zeitraum 01/2011 bis 09/2026.

| Lage | Faelle | haelt 1,5 ATR | haelt 2 ATR | haelt 3 ATR | Median benoetigt |
|---|---|---|---|---|---|
| Angst | 40217 | 49 % | 55 % | 66 % | 1,61 ATR |
| neutral | 13236 | 43 % | 49 % | 60 % | 2,08 ATR |
| Gier | 36476 | 43 % | 49 % | 61 % | 2,07 ATR |

**Je Wert (Angst gegen Gier), 228 Werte vergleichbar:**

| Puffer | Median Unterschied haelt | Werte schlechter | Werte besser |
|---|---|---|---|
| 1,00 ATR | +5,0 Pp | 36 | 180 |
| 1,50 ATR | +5,8 Pp | 45 | 175 |
| 2,00 ATR | +5,8 Pp | 40 | 182 |
| 2,50 ATR | +5,5 Pp | 43 | 174 |
| 3,00 ATR | +5,6 Pp | 43 | 176 |
| 4,00 ATR | +4,4 Pp | 45 | 174 |
| 5,00 ATR | +3,5 Pp | 52 | 163 |
| 7,00 ATR | +2,0 Pp | 71 | 144 |
| 10,00 ATR | +1,2 Pp | 69 | 130 |

Benoetigter Puffer (Angst minus Gier), Median ueber die Werte: -0,42 ATR.

Staerkste Unterschiede bei 2 ATR (haelt Gier → Angst):

- APP: 69 % (58) → 39 % (84)
- ARM: 67 % (21) → 42 % (38)
- CRWD: 68 % (69) → 52 % (71)
- CEG: 65 % (46) → 51 % (57)
- CMCSA: 56 % (170) → 45 % (190)
- COST: 44 % (176) → 67 % (182)
- UPS: 34 % (161) → 57 % (192)
- GFS: 23 % (44) → 51 % (57)

Je Wert, Tief-Position (1, 2, 3+) und Lage: docs/stimmung_halten.csv (fuer die Kaufvorlage: "Bei heutiger Lage hielt Tief N dieses Werts x %").
