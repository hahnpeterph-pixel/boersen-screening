# Tiefs, Volumen und Kaufregel-Check

_Erstellt 2026-12-15 12:22 UTC. Fenster: letzte 90 Kalendertage. Tiefs nach der Umkehr-Regel (tiefs_regel.py): ein Tief zaehlt, sobald eine spaetere Kerze das Hoch der Tiefkerze ueberschreitet. Solange es abwaerts geht, gilt das tiefste Tief der Strecke. Gerechnet wird auf abgeschlossenen Tageskerzen._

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
| Take-Two (TTWO) | 228,82 | 231,58 (20.08., Chart) | 183,86 (30.10.) | 0,2 x ATR | erfuellt | zu knapp | !! |
| Meta Platforms (META) | 518,85 | 524,52 (30.07., Chart) | 558,68 (20.11.) | 0,2 x ATR | erfuellt | zu knapp | !! |
| Micron (MU) | 859,80 | 915,18 (19.08., Chart) | 548,13 (25.11.) | 0,9 x ATR | erfuellt | zu knapp | !! |
| Microsoft (MSFT) | 348,28 | 477,15 (18.08., Chart) | 427,95 (14.12.) | 8,6 x ATR | erfuellt | OK | + |
| Microsoft II (MSFT) | 474,89 | 477,15 (18.08., Chart) | 427,95 (14.12.) | 0,2 x ATR | erfuellt | zu knapp | !! |
| Oracle (ORCL) | 112,72 | 137,44 (19.08., Chart) | 92,27 (07.12.) | 4,3 x ATR | erfuellt | OK | + |
| Gold (Spot) (XAUUSD=X) | 4.171,71 | KEINE KURSDATEN | | | - | k.A. | - |

_Legende: `+` erfuellt (ab 2,0 x ATR), `!` knapp, `!!` zu knapp (unter 1,0 x ATR), `X` Regelbruch._

### Ueberhitzung — Verkaufssignal bestehender Positionen

Nur fuer Positionen mit `typ: Bestand`. RSI(14) nach Wilder-Glaettung; ab 70 gilt der Basiswert als ueberkauft. Die Umkehrkerze (Schlusskurs unter Eroeffnung UND unter Vortageshoch UND unter Vortagestief) ist ein eigenstaendiges Warnsignal, unabhaengig vom RSI-Stand.

| Wert | RSI | Umkehrkerze | Urteil | |
|---|---|---|---|---|
| Take-Two (TTWO) | 42,6 | ja | VERKAUFSSIGNAL (Umkehrkerze) | X |
| Meta Platforms (META) | 54,5 | ja | VERKAUFSSIGNAL (Umkehrkerze) | X |
| Micron (MU) | 50,1 | nein | unauffaellig | + |
| Microsoft (MSFT) | 29,1 | ja | VERKAUFSSIGNAL (Umkehrkerze) | X |
| Microsoft II (MSFT) | 29,1 | ja | VERKAUFSSIGNAL (Umkehrkerze) | X |
| Oracle (ORCL) | 39,1 | nein | unauffaellig | + |
| Gold (Spot) (XAUUSD=X) | k.A. | k.A. | k.A. | - |

_Legende: `+` unauffaellig, `!` beobachten (ab 60 RSI), `!!` ueberkauft (ab 70 RSI), `X` Umkehrkerze — reines Warnsignal, kein automatischer Verkauf._

## Kaufsignal — bitte pruefen

- **NVIDIA**: hoeheres Hoch + Marke erreicht — CHART PRUEFEN. Kurs 123,62, Marke 209,00.
- **Applied Materials**: Marke erreicht — CHART PRUEFEN. Kurs 297,27, Marke 465,00.

## Verkaufssignal — bitte pruefen

- **Take-Two**: Umkehrkerze — VERKAUFSSIGNAL (Umkehrkerze).
- **Meta Platforms**: Umkehrkerze — VERKAUFSSIGNAL (Umkehrkerze).
- **Microsoft**: Umkehrkerze — VERKAUFSSIGNAL (Umkehrkerze).
- **Microsoft II**: Umkehrkerze — VERKAUFSSIGNAL (Umkehrkerze).

## Achtung

- **Take-Two**: Die KO-Schwelle 228,82 liegt nur 0,25 x ATR unter dem Tief 231,58 vom 20.08.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Take-Two**: Der Kurs 210,15 steht nur -1,66 x ATR ueber dem KO 228,82. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.
- **Meta Platforms**: Die KO-Schwelle 518,85 liegt nur 0,21 x ATR unter dem Tief 524,52 vom 30.07.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Micron**: Die KO-Schwelle 859,80 liegt nur 0,90 x ATR unter dem Tief 915,18 vom 19.08.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Micron**: Der Kurs 739,65 steht nur -1,96 x ATR ueber dem KO 859,80. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.
- **Microsoft II**: Die KO-Schwelle 474,89 liegt nur 0,15 x ATR unter dem Tief 477,15 vom 18.08.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Microsoft II**: Der Kurs 428,19 steht nur -3,12 x ATR ueber dem KO 474,89. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.
- **Oracle**: Der Kurs 98,60 steht nur -2,45 x ATR ueber dem KO 112,72. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.

## Ohne Befund

- **Gold (Spot)** (XAUUSD=X): keine Kursdaten von Yahoo. Der Wert wird uebersprungen, alle Angaben fehlen. Bei Edelmetallen liegt es am Spot-Ticker - der Future waere ein Ersatz, notiert aber hoeher (Contango), deshalb wird hier NICHT automatisch umgeschaltet: die KO-Pruefung wuerde sonst falsch rechnen.

### Kaufkandidaten — Umkehr abwarten

Umkehr = Hammer-Kerze ODER hoeheres Hoch als der Vortag. Die Spalte Schwelle ist wertspezifisch (Entscheidung 79): p75 des RSI an den historischen Tiefs dieses Wertes an genau der Tiefsposition, an der er heute steht, mit Fallzahl und Anteil der Abwaertsserien, die so weit kamen. Keine Mindestfallzahl, keine Pauschale, kein Pooling ueber Werte. Der RSI loest KEIN Urteil und keine Ampel aus - RSI und Schwelle nebeneinander sind die Einordnung, entschieden wird am Chart. Der KO-Vorschlag ist Tief minus 2,0 x ATR - die tatsaechliche Schwelle waehlst du erst nach der Kaufentscheidung in Trade Republic.

| Wert | Kurs | Marke | Abstand | Tief | ATR | RSI | Schwelle | KO-Vorschlag | Einsatz | Signal | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NVIDIA (NVDA) _Kandidat_ | 123,62 | 209,00 | -40,9 % | 123,54 | 8,44 | 31,1 | 51,2 (112 Faelle, 34,3 % der Serien) | 106,66 | **150,00 EUR** | hoeheres Hoch + Marke erreicht — CHART PRUEFEN | + |
| Applied Materials (AMAT) _Kandidat_ | 297,27 | 465,00 | -36,1 % | 296,29 | 20,59 | 39,4 | 38,8 (47 Faelle, 13,7 % der Serien) | 255,12 | **150,00 EUR** | Marke erreicht — CHART PRUEFEN | + |

_Legende: `+` Signal da, `!` Signal da aber RSI zu hoch, `-` warten._

### Positionsgroesse nach Regel 2

| Wert | Bezugstief | Puffer | Faktor | Einsatz | Hinweis |
|---|---|---|---|---|---|
| Take-Two (TTWO) | 231,58 (20.08., Chart) | 0,25 x ATR | 0,12 | **62,28 EUR** | kaufbar |
| Meta Platforms (META) | 524,52 (30.07., Chart) | 0,21 x ATR | 0,11 | **60,58 EUR** | kaufbar |
| Micron (MU) | 915,18 (19.08., Chart) | 0,90 x ATR | 0,45 | **95,09 EUR** | kaufbar |
| Microsoft (MSFT) | 477,15 (18.08., Chart) | 8,62 x ATR | 1,00 | **150,00 EUR** | kaufbar |
| Microsoft II (MSFT) | 477,15 (18.08., Chart) | 0,15 x ATR | 0,08 | **57,55 EUR** | kaufbar |
| Oracle (ORCL) | 137,44 (19.08., Chart) | 4,29 x ATR | 1,00 | **150,00 EUR** | kaufbar |

_Einsatz inklusive Ordergebuehr. Das tiefste Tief des Fensters steht in der Tabelle oben weiterhin zur Einordnung, geht aber nicht in die Bewertung ein._

### Empfohlene KO-Schwelle

Tief minus 2,0 x ATR. Die Hebelangabe ist das, was sich bei diesem KO rechnerisch ergibt - sie zeigt, welchen Hebel deine eigene Regel zulaesst.

| Wert | Kurs | ATR | nach Trendtief | Hebel | konservativ | Hebel |
|---|---|---|---|---|---|---|
| Take-Two (TTWO) | 210,15 | 11,24 | 187,30 | 9,2x | 161,38 | 4,3x |
| Meta Platforms (META) | 659,14 | 26,79 | 586,18 | 9,0x | 505,11 | 4,3x |
| Micron (MU) | 739,65 | 61,41 | 531,06 | 3,5x | 425,31 | 2,4x |
| Microsoft (MSFT) | 428,19 | 14,96 | 398,04 | 14,2x | 398,04 | 14,2x |
| Microsoft II (MSFT) | 428,19 | 14,96 | 398,04 | 14,2x | 398,04 | 14,2x |
| Oracle (ORCL) | 98,60 | 5,76 | 83,83 | 6,7x | 80,75 | 5,5x |

_'nach Trendtief' orientiert sich am juengsten Tief und laesst mehr Hebel zu. 'konservativ' orientiert sich am tiefsten Tief des Fensters und ueberlebt auch einen Rueckfall dorthin._

## Tiefs im Detail mit Volumen

| Wert | Datum | Tief | Volumen | rel. zu Ø 20 T | Tief -> KO |
|---|---|---|---|---|---|
| Take-Two (TTWO) | 14.12.2026 | 209,78 | 5,1 Mio. | 1,00x | -9,1 % |
| Take-Two (TTWO) | 03.12.2026 | 226,16 | 4,3 Mio. | 0,73x (duenn) | -1,2 % |
| Take-Two (TTWO) | 20.11.2026 | 200,01 | 10,6 Mio. | 2,35x (Kapitulation) | -14,4 % |
| Meta Platforms (META) | 09.12.2026 | 639,75 | 12,5 Mio. | 0,85x | 18,9 % |
| Meta Platforms (META) | 04.12.2026 | 622,45 | 13,6 Mio. | 0,87x | 16,6 % |
| Meta Platforms (META) | 20.11.2026 | 558,68 | 25,7 Mio. | 1,22x (erhoeht) | 7,1 % |
| Micron (MU) | 07.12.2026 | 653,88 | 31,0 Mio. | 0,85x | -31,5 % |
| Micron (MU) | 25.11.2026 | 548,13 | 53,0 Mio. | 1,47x (erhoeht) | -56,9 % |
| Micron (MU) | 20.11.2026 | 585,25 | 59,4 Mio. | 1,86x (Kapitulation) | -46,9 % |
| Microsoft (MSFT) | 14.12.2026 | 427,95 | 27,1 Mio. | 0,98x | 18,6 % |
| Microsoft (MSFT) | 04.12.2026 | 446,13 | 28,2 Mio. | 1,00x | 21,9 % |
| Microsoft (MSFT) | 25.11.2026 | 477,39 | 26,8 Mio. | 0,87x | 27,0 % |
| Microsoft II (MSFT) | 14.12.2026 | 427,95 | 27,1 Mio. | 0,98x | -11,0 % |
| Microsoft II (MSFT) | 04.12.2026 | 446,13 | 28,2 Mio. | 1,00x | -6,4 % |
| Microsoft II (MSFT) | 25.11.2026 | 477,39 | 26,8 Mio. | 0,87x | 0,5 % |
| Oracle (ORCL) | 11.12.2026 | 95,35 | 29,8 Mio. | 0,99x | -18,2 % |
| Oracle (ORCL) | 07.12.2026 | 92,27 | 39,0 Mio. | 1,29x (erhoeht) | -22,2 % |
| Oracle (ORCL) | 02.12.2026 | 104,28 | 24,4 Mio. | 0,65x (duenn) | -8,1 % |

## Fuer die Excel — Blatt 'Report'

_Diese Zeilen in die gelben Spalten uebertragen. Reihenfolge wie dort._

| Ticker | Kurs | ATR(14) | RSI | Chart-Tief | Datum Tief | Vol. rel. |
|---|---|---|---|---|---|---|
| TTWO | 210,15 | 11,24 | 42,6 | 231,58 | 2026-08-20 | 1,00 |
| META | 659,14 | 26,79 | 54,5 | 524,52 | 2026-07-30 | 0,85 |
| MU | 739,65 | 61,41 | 50,1 | 915,18 | 2026-08-19 | 0,85 |
| MSFT | 428,19 | 14,96 | 29,1 | 477,15 | 2026-08-18 | 0,98 |
| ORCL | 98,60 | 5,76 | 39,1 | 137,44 | 2026-08-19 | 0,99 |
| NVDA | 123,62 | 8,44 | 31,1 | 123,54 | 2026-12-14 | - |
| AMAT | 297,27 | 20,59 | 39,4 | 296,29 | 2026-12-10 | - |

---

_Automatisch erzeugt. Kursdaten von Yahoo Finance ueber yfinance. Volumen ist das Tagesvolumen der jeweiligen Referenzboerse; bei Spot- und Futures-Tickern liefert Yahoo keine brauchbaren Werte, dort steht n/a. Keine Anlageberatung._
