# Tiefs, Volumen und Kaufregel-Check

_Erstellt 2026-12-12 08:22 UTC. Fenster: letzte 90 Kalendertage. Tiefs nach der Umkehr-Regel (tiefs_regel.py): ein Tief zaehlt, sobald eine spaetere Kerze das Hoch der Tiefkerze ueberschreitet. Solange es abwaerts geht, gilt das tiefste Tief der Strecke. Gerechnet wird auf abgeschlossenen Tageskerzen._

## Kaufregel

Die Knock-out-Schwelle soll **unter** einem markanten Tief liegen, mit mindestens **2,0 x ATR(14)** Abstand. Die ATR ist die mittlere Tagesschwankung des Basiswerts - ein fester Prozentsatz taugt nicht, weil er bei ruhigen und bei volatilen Werten voellig Unterschiedliches bedeutet.

Massgeblich ist das **juengste** Tief. Das tiefste Tief des Fensters steht nur zur Einordnung mit dabei und geht nicht in das Urteil ein.

_Ist in `watchlist.json` ein `chart_tief` gesetzt, gilt dieses statt des automatisch gefundenen - im Report mit 'Chart' markiert. Der Chart schlaegt das Skript._

_Als juengstes Tief zaehlt auch das Tief des zuletzt abgeschlossenen Tages, sofern es unter den Vortagen liegt - im Report mit 'unbest.' markiert, weil die Bestaetigung durch Folgetage noch aussteht._

**Regel 1 (harte Sperre):** Der KO muss mindestens 1,00 unter dem Tief liegen - in der Waehrung des Basiswerts. Verhindert nur, dass der KO auf dem Tief klebt; als alleiniges Mass taugt sie nicht.

**Regel 2+3 (Positionsgroesse):** 50 EUR bei gerade noch erfuelltem Puffer, 150 EUR ab 2,0 x ATR, dazwischen linear. Bezugstief ist das **juengstes** Tief.

### Bestehende Positionen

| Wert | KO | juengstes Tief | tiefstes Tief | Abstand | Regel 1 | Urteil | |
|---|---|---|---|---|---|---|---|
| Take-Two (TTWO) | 228,82 | 231,58 (20.08., Chart) | 183,86 (30.10.) | 0,3 x ATR | erfuellt | zu knapp | !! |
| Meta Platforms (META) | 518,85 | 524,52 (30.07., Chart) | 558,68 (20.11.) | 0,2 x ATR | erfuellt | zu knapp | !! |
| Micron (MU) | 859,80 | 915,18 (19.08., Chart) | 548,13 (25.11.) | 0,8 x ATR | erfuellt | zu knapp | !! |
| Microsoft (MSFT) | 348,28 | 477,15 (18.08., Chart) | 435,70 (11.12.) | 8,2 x ATR | erfuellt | OK | + |
| Microsoft II (MSFT) | 474,89 | 477,15 (18.08., Chart) | 435,70 (11.12.) | 0,1 x ATR | erfuellt | zu knapp | !! |
| Oracle (ORCL) | 112,72 | 137,44 (19.08., Chart) | 92,27 (07.12.) | 3,8 x ATR | erfuellt | OK | + |
| Gold (Spot) (XAUUSD=X) | 4.171,71 | KEINE KURSDATEN | | | - | k.A. | - |

_Legende: `+` erfuellt (ab 2,0 x ATR), `!` knapp, `!!` zu knapp (unter 1,0 x ATR), `X` Regelbruch._

### Ueberhitzung — Verkaufssignal bestehender Positionen

Nur fuer Positionen mit `typ: Bestand`. RSI(14) nach Wilder-Glaettung; ab 70 gilt der Basiswert als ueberkauft. Die Umkehrkerze (Schlusskurs unter Eroeffnung UND unter Vortageshoch UND unter Vortagestief) ist ein eigenstaendiges Warnsignal, unabhaengig vom RSI-Stand.

| Wert | RSI | Umkehrkerze | Urteil | |
|---|---|---|---|---|
| Take-Two (TTWO) | 55,0 | nein | unauffaellig | + |
| Meta Platforms (META) | 62,5 | nein | beobachten | ! |
| Micron (MU) | 51,6 | nein | unauffaellig | + |
| Microsoft (MSFT) | 31,8 | nein | unauffaellig | + |
| Microsoft II (MSFT) | 31,8 | nein | unauffaellig | + |
| Oracle (ORCL) | 37,4 | nein | unauffaellig | + |
| Gold (Spot) (XAUUSD=X) | k.A. | k.A. | k.A. | - |

_Legende: `+` unauffaellig, `!` beobachten (ab 60 RSI), `!!` ueberkauft (ab 70 RSI), `X` Umkehrkerze — reines Warnsignal, kein automatischer Verkauf._

## Kaufsignal — bitte pruefen

- **NVIDIA**: Marke erreicht — CHART PRUEFEN. Kurs 127,53, Marke 209,00.
- **Applied Materials**: Marke erreicht — CHART PRUEFEN. Kurs 309,87, Marke 465,00.

## Achtung

- **Take-Two**: Die KO-Schwelle 228,82 liegt nur 0,26 x ATR unter dem Tief 231,58 vom 20.08.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Take-Two**: Der Kurs 231,96 steht nur 0,30 x ATR ueber dem KO 228,82. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.
- **Meta Platforms**: Die KO-Schwelle 518,85 liegt nur 0,21 x ATR unter dem Tief 524,52 vom 30.07.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Micron**: Die KO-Schwelle 859,80 liegt nur 0,84 x ATR unter dem Tief 915,18 vom 19.08.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Micron**: Der Kurs 756,75 steht nur -1,57 x ATR ueber dem KO 859,80. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.
- **Microsoft II**: Die KO-Schwelle 474,89 liegt nur 0,14 x ATR unter dem Tief 477,15 vom 18.08.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Microsoft II**: Der Kurs 439,91 steht nur -2,24 x ATR ueber dem KO 474,89. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.
- **Oracle**: Der Kurs 97,18 steht nur -2,37 x ATR ueber dem KO 112,72. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.

## Ohne Befund

- **Gold (Spot)** (XAUUSD=X): keine Kursdaten von Yahoo. Der Wert wird uebersprungen, alle Angaben fehlen. Bei Edelmetallen liegt es am Spot-Ticker - der Future waere ein Ersatz, notiert aber hoeher (Contango), deshalb wird hier NICHT automatisch umgeschaltet: die KO-Pruefung wuerde sonst falsch rechnen.

### Kaufkandidaten — Umkehr abwarten

Umkehr = Hammer-Kerze ODER hoeheres Hoch als der Vortag. Die Spalte Schwelle ist wertspezifisch (Entscheidung 79): p75 des RSI an den historischen Tiefs dieses Wertes an genau der Tiefsposition, an der er heute steht, mit Fallzahl und Anteil der Abwaertsserien, die so weit kamen. Keine Mindestfallzahl, keine Pauschale, kein Pooling ueber Werte. Der RSI loest KEIN Urteil und keine Ampel aus - RSI und Schwelle nebeneinander sind die Einordnung, entschieden wird am Chart. Der KO-Vorschlag ist Tief minus 2,0 x ATR - die tatsaechliche Schwelle waehlst du erst nach der Kaufentscheidung in Trade Republic.

| Wert | Kurs | Marke | Abstand | Tief | ATR | RSI | Schwelle | KO-Vorschlag | Einsatz | Signal | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NVIDIA (NVDA) _Kandidat_ | 127,53 | 209,00 | -39,0 % | 123,88 | 11,29 | 32,6 | 51,2 (112 Faelle, 34,3 % der Serien) | 101,31 | **150,00 EUR** | Marke erreicht — CHART PRUEFEN | + |
| Applied Materials (AMAT) _Kandidat_ | 309,87 | 465,00 | -33,4 % | 296,29 | 23,12 | 41,9 | 38,8 (47 Faelle, 13,7 % der Serien) | 250,05 | **150,00 EUR** | Marke erreicht — CHART PRUEFEN | + |

_Legende: `+` Signal da, `!` Signal da aber RSI zu hoch, `-` warten._

### Positionsgroesse nach Regel 2

| Wert | Bezugstief | Puffer | Faktor | Einsatz | Hinweis |
|---|---|---|---|---|---|
| Take-Two (TTWO) | 231,58 (20.08., Chart) | 0,26 x ATR | 0,13 | **63,17 EUR** | kaufbar |
| Meta Platforms (META) | 524,52 (30.07., Chart) | 0,21 x ATR | 0,10 | **60,41 EUR** | kaufbar |
| Micron (MU) | 915,18 (19.08., Chart) | 0,84 x ATR | 0,42 | **92,24 EUR** | kaufbar |
| Microsoft (MSFT) | 477,15 (18.08., Chart) | 8,24 x ATR | 1,00 | **150,00 EUR** | kaufbar |
| Microsoft II (MSFT) | 477,15 (18.08., Chart) | 0,14 x ATR | 0,07 | **57,23 EUR** | kaufbar |
| Oracle (ORCL) | 137,44 (19.08., Chart) | 3,77 x ATR | 1,00 | **150,00 EUR** | kaufbar |

_Einsatz inklusive Ordergebuehr. Das tiefste Tief des Fensters steht in der Tabelle oben weiterhin zur Einordnung, geht aber nicht in die Bewertung ein._

### Empfohlene KO-Schwelle

Tief minus 2,0 x ATR. Die Hebelangabe ist das, was sich bei diesem KO rechnerisch ergibt - sie zeigt, welchen Hebel deine eigene Regel zulaesst.

| Wert | Kurs | ATR | nach Trendtief | Hebel | konservativ | Hebel |
|---|---|---|---|---|---|---|
| Take-Two (TTWO) | 231,96 | 10,48 | 203,44 | 8,1x | 162,90 | 3,4x |
| Meta Platforms (META) | 687,34 | 27,23 | 585,30 | 6,7x | 504,23 | 3,8x |
| Micron (MU) | 756,75 | 65,56 | 522,76 | 3,2x | 417,01 | 2,2x |
| Microsoft (MSFT) | 439,91 | 15,64 | 404,42 | 12,4x | 404,42 | 12,4x |
| Microsoft II (MSFT) | 439,91 | 15,64 | 404,42 | 12,4x | 404,42 | 12,4x |
| Oracle (ORCL) | 97,18 | 6,56 | 82,23 | 6,5x | 79,15 | 5,4x |

_'nach Trendtief' orientiert sich am juengsten Tief und laesst mehr Hebel zu. 'konservativ' orientiert sich am tiefsten Tief des Fensters und ueberlebt auch einen Rueckfall dorthin._

## Tiefs im Detail mit Volumen

| Wert | Datum | Tief | Volumen | rel. zu Ø 20 T | Tief -> KO |
|---|---|---|---|---|---|
| Take-Two (TTWO) | 10.12.2026 | 224,40 | 3,8 Mio. | 0,74x (duenn) | -2,0 % |
| Take-Two (TTWO) | 03.12.2026 | 226,16 | 4,3 Mio. | 0,73x (duenn) | -1,2 % |
| Take-Two (TTWO) | 20.11.2026 | 200,01 | 10,6 Mio. | 2,35x (Kapitulation) | -14,4 % |
| Meta Platforms (META) | 09.12.2026 | 639,75 | 12,5 Mio. | 0,85x | 18,9 % |
| Meta Platforms (META) | 04.12.2026 | 622,45 | 13,6 Mio. | 0,87x | 16,6 % |
| Meta Platforms (META) | 20.11.2026 | 558,68 | 25,7 Mio. | 1,22x (erhoeht) | 7,1 % |
| Micron (MU) | 07.12.2026 | 653,88 | 31,0 Mio. | 0,85x | -31,5 % |
| Micron (MU) | 25.11.2026 | 548,13 | 53,0 Mio. | 1,47x (erhoeht) | -56,9 % |
| Micron (MU) | 20.11.2026 | 585,25 | 59,4 Mio. | 1,86x (Kapitulation) | -46,9 % |
| Microsoft (MSFT) | 11.12.2026 | 435,70 | 26,9 Mio. | 0,99x | 20,1 % |
| Microsoft (MSFT) | 04.12.2026 | 446,13 | 28,2 Mio. | 1,00x | 21,9 % |
| Microsoft (MSFT) | 25.11.2026 | 477,39 | 26,8 Mio. | 0,87x | 27,0 % |
| Microsoft II (MSFT) | 11.12.2026 | 435,70 | 26,9 Mio. | 0,99x | -9,0 % |
| Microsoft II (MSFT) | 04.12.2026 | 446,13 | 28,2 Mio. | 1,00x | -6,4 % |
| Microsoft II (MSFT) | 25.11.2026 | 477,39 | 26,8 Mio. | 0,87x | 0,5 % |
| Oracle (ORCL) | 11.12.2026 | 95,35 | 29,6 Mio. | 0,98x | -18,2 % |
| Oracle (ORCL) | 07.12.2026 | 92,27 | 39,0 Mio. | 1,29x (erhoeht) | -22,2 % |
| Oracle (ORCL) | 02.12.2026 | 104,28 | 24,4 Mio. | 0,65x (duenn) | -8,1 % |

## Fuer die Excel — Blatt 'Report'

_Diese Zeilen in die gelben Spalten uebertragen. Reihenfolge wie dort._

| Ticker | Kurs | ATR(14) | RSI | Chart-Tief | Datum Tief | Vol. rel. |
|---|---|---|---|---|---|---|
| TTWO | 231,96 | 10,48 | 55,0 | 231,58 | 2026-08-20 | 0,74 |
| META | 687,34 | 27,23 | 62,5 | 524,52 | 2026-07-30 | 0,85 |
| MU | 756,75 | 65,56 | 51,6 | 915,18 | 2026-08-19 | 0,85 |
| MSFT | 439,91 | 15,64 | 31,8 | 477,15 | 2026-08-18 | 0,99 |
| ORCL | 97,18 | 6,56 | 37,4 | 137,44 | 2026-08-19 | 0,98 |
| NVDA | 127,53 | 11,29 | 32,6 | 123,88 | 2026-12-11 | - |
| AMAT | 309,87 | 23,12 | 41,9 | 296,29 | 2026-12-10 | - |

---

_Automatisch erzeugt. Kursdaten von Yahoo Finance ueber yfinance. Volumen ist das Tagesvolumen der jeweiligen Referenzboerse; bei Spot- und Futures-Tickern liefert Yahoo keine brauchbaren Werte, dort steht n/a. Keine Anlageberatung._
