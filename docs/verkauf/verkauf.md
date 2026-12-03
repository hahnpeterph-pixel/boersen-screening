# Verkaufs-Check - Stufe 1 (Stand 2026-12-03 09:49 UTC)

Parallellauf. Kauf = Pruefttag mit Tief >= 2 und RSI < 50, Einstieg Schluss. Entscheidungspunkt = Hoch seit Kauf hoechstens 3 Tage alt, Anstieg mind. 1 ATR. Ganz weg = Kurs faellt auf den Einstieg, bevor ein neues Hoch kommt; halb weg = die Haelfte des Anstiegs geht verloren, bevor ein neues Hoch kommt.

Werte: 232 · Kaeufe: 77365 · Entscheidungspunkte: 1329778

## Wie weit gelaufen - Rueckfallquote je Wert (Median ueber die Werte)

| Lauf-Stand | ganz weg 19-22 / ab 23 | halb weg 19-22 / ab 23 |
|---|---|---|
| frueh | 50 % / 50 % | 70 % / 73 % |
| mittel | 42 % / 41 % | 65 % / 65 % |
| weit | 27 % / 29 % | 49 % / 52 % |
| sehr weit | 12 % / 11 % | 26 % / 26 % |

## Schon weit gelaufen: Rueckfall nach bereits abgegebenem Anteil

| Schon abgegeben | ganz weg 19-22 / ab 23 | halb weg 19-22 / ab 23 |
|---|---|---|
| 0-10 % | 5 % / 4 % | 11 % / 10 % |
| 10-25 % | 13 % / 13 % | 31 % / 29 % |
| 25-40 % | 27 % / 26 % | 60 % / 60 % |
| ueber 40 % | 58 % / 59 % | 92 % / 92 % |

## Merkmale einzeln - nur wenn schon mind. der uebliche Anstieg gelaufen ist

Werte = mind. 10 Faelle mit UND ohne Merkmal in beiden Zeitraeumen. Verglichen wird nur bei gleicher bereits abgegebener Rueckgabe (0-10 / 10-25 / 25-40 / ueber 40 % des Anstiegs). Plus = Rueckfall in beiden Zeitraeumen mind. 8 Prozentpunkte HAEUFIGER mit Merkmal (spricht fuer Verkauf), Minus = seltener. Diff = Median ueber die Werte (bis 2022 / ab 2023).

### Gewinn ganz weg

| Merkmal | Werte | Plus | Minus | Diff |
|---|---|---|---|---|
| Rote Kerze | 227 | 3 | 1 | 1.1 / 0.3 |
| Rot + Volumen | 227 | 5 | 0 | 1.7 / 0.6 |
| Alarm 187 | 227 | 0 | 0 | -1.7 / -2.6 |
| Hoch heute | 227 | 0 | 0 | -0.1 / 0.6 |
| RSI hoch | 227 | 0 | 3 | -3.1 / -3.1 |
| Weit ueber EMA50 | 225 | 0 | 4 | -3.6 / -4.2 |
| Schneller Anstieg | 227 | 0 | 0 | 0.3 / -0.3 |
| Kauf mit 2+ Punkten | 227 | 0 | 0 | -0.2 / -0.4 |

### halber Gewinn weg

| Merkmal | Werte | Plus | Minus | Diff |
|---|---|---|---|---|
| Rote Kerze | 227 | 0 | 0 | 1.5 / 1.5 |
| Rot + Volumen | 227 | 6 | 0 | 2.2 / 1.3 |
| Alarm 187 | 227 | 0 | 0 | -0.6 / -0.8 |
| Hoch heute | 227 | 0 | 2 | -1.3 / -0.3 |
| RSI hoch | 227 | 2 | 13 | -5.0 / -5.9 |
| Weit ueber EMA50 | 225 | 0 | 23 | -4.6 / -6.4 |
| Schneller Anstieg | 227 | 0 | 0 | 0.3 / 0.7 |
| Kauf mit 2+ Punkten | 227 | 0 | 0 | -0.3 / -0.9 |

### Erklaerung der Merkmale

- **Rote Kerze**: Schluss unter Eroeffnung am Entscheidungstag
- **Rot + Volumen**: Rote Kerze mit ueberdurchschnittlichem Volumen (20-Tage-Schnitt)
- **Alarm 187**: Schluss > 3 ATR ueber Bezugstief, Hoch seit Kauf <= 3 Tage alt, rote Kerze
- **Hoch heute**: Das Hoch seit Kauf ist am Entscheidungstag selbst
- **RSI hoch**: RSI ueber dem RSI an 7 von 10 frueheren Hochs des Werts
- **Weit ueber EMA50**: Abstand zur EMA50 groesser als an 7 von 10 frueheren Hochs
- **Schneller Anstieg**: Anstieg je Tag mehr als 1,5x so schnell wie ueblich
- **Kauf mit 2+ Punkten**: Einstieg hatte mind. 2 Boden-Punkte

## Renditetest Verkaufsregeln

Kauf = Pruefttag mit Tief >= 2 und RSI < 50, Einstieg Schluss, KO = Bezugstief minus Puffer. Schein ohne Aufgeld, Spread, Gebuehren; Knock-out = -100 %. Hoechstens 126 Handelstage. Je Wert Mittelwert (mind. 10 Kaeufe), dann Median ueber die Werte. 'Je Monat' = Rendite je 21 Handelstage Haltedauer (Geld ist frueher wieder frei). 'Besser als 187' = Werte, bei denen die Regel in BEIDEN Zeitraeumen mehr bringt als der Ausstiegsalarm 187.

### Puffer 2 ATR

| Regel | Rendite 19-22 / ab 23 | Tage | je Monat | besser als 187 |
|---|---|---|---|---|
| halten | 52 / 60 % | 71 | 16 % | 149 / 227 |
| ruecksetzer_t | 10 / 9 % | 16 | 13 % | 21 / 227 |
| alarm187 | 18 / 23 % | 19 | 21 % | - |
| nachlauf25 | 13 / 16 % | 15 | 20 % | 25 / 227 |
| nachlauf33 | 14 / 18 % | 16 | 20 % | 37 / 227 |
| nachlauf40 | 15 / 20 % | 18 | 19 % | 44 / 227 |
| nachlauf33_frueh | 8 / 11 % | 8 | 22 % | 11 / 227 |

### Puffer 3 ATR

| Regel | Rendite 19-22 / ab 23 | Tage | je Monat | besser als 187 |
|---|---|---|---|---|
| halten | 47 / 64 % | 85 | 12 % | 153 / 227 |
| ruecksetzer_t | 8 / 8 % | 16 | 9 % | 20 / 227 |
| alarm187 | 18 / 25 % | 24 | 17 % | - |
| nachlauf25 | 12 / 17 % | 18 | 16 % | 14 / 227 |
| nachlauf33 | 13 / 17 % | 20 | 16 % | 24 / 227 |
| nachlauf40 | 13 / 18 % | 22 | 14 % | 29 / 227 |
| nachlauf33_frueh | 8 / 10 % | 10 | 18 % | 4 / 227 |

### Regeln

- **halten**: Halten bis Knock-out oder 126 Tage
- **ruecksetzer_t**: Verkauf beim Ruecksetzer um T ATR vom Hoch (Chance A)
- **alarm187**: Verkauf zum Schluss am ersten Tag mit Alarm 187
- **nachlauf25**: Nachlauf: ab ueblichem Anstieg Verkauf, wenn 25 % des Anstiegs weg
- **nachlauf33**: Nachlauf: ab ueblichem Anstieg Verkauf, wenn 33 % des Anstiegs weg
- **nachlauf40**: Nachlauf: ab ueblichem Anstieg Verkauf, wenn 40 % des Anstiegs weg
- **nachlauf33_frueh**: Nachlauf 33 %, aber schon ab halbem ueblichen Anstieg

## Lohnt Halten noch? (Erwartungswert ab heute)

Wie viel kam ab einem Tag in dieser Lage im Schnitt noch dazu, wenn man nach der heutigen Regel weiter haelt (Alarm 187, KO 2 ATR unter Bezugstief, max. 126 T). In ATR, je Wert gemittelt (mind. 20 Tage), Median ueber die Werte, 2019-22 / ab 23. In Klammern: Werte, bei denen es in BEIDEN Zeitraeumen negativ war.

| Gelaufen | schon abgegeben | Halten bringt noch |
|---|---|---|
| frueh | 0-10 % | -0.0 / - ATR (0/2) |
| frueh | 10-25 % | 0.5 / 0.3 ATR (0/0) |
| frueh | 25-40 % | 0.9 / - ATR (0/4) |
| frueh | 40-100 % | 0.8 / 1.6 ATR (1/3) |
| frueh | unter Einstieg | 0.5 / 1.2 ATR (0/6) |
| mittel | 0-10 % | 0.2 / 0.3 ATR (14/172) |
| mittel | 10-25 % | 0.3 / 0.4 ATR (15/214) |
| mittel | 25-40 % | 0.4 / 0.3 ATR (13/194) |
| mittel | 40-100 % | 0.5 / 0.6 ATR (13/227) |
| mittel | unter Einstieg | 0.5 / 0.5 ATR (25/219) |
| weit | 0-10 % | 0.1 / 0.3 ATR (21/185) |
| weit | 10-25 % | 0.3 / 0.3 ATR (18/204) |
| weit | 25-40 % | 0.4 / 0.5 ATR (13/174) |
| weit | 40-100 % | 0.5 / 0.7 ATR (18/224) |
| weit | unter Einstieg | 0.5 / 0.6 ATR (29/195) |
| sehr weit | 0-10 % | 0.0 / 0.1 ATR (41/207) |
| sehr weit | 10-25 % | 0.2 / 0.3 ATR (21/171) |
| sehr weit | 25-40 % | 0.4 / 0.6 ATR (16/121) |
| sehr weit | 40-100 % | 0.4 / 0.8 ATR (23/185) |
| sehr weit | unter Einstieg | 0.3 / 0.5 ATR (22/125) |
