# Tiefs, Volumen und Kaufregel-Check

_Erstellt 2026-12-23 02:18 UTC. Fenster: letzte 90 Kalendertage. Tiefs nach der Umkehr-Regel (tiefs_regel.py): ein Tief zaehlt, sobald eine spaetere Kerze das Hoch der Tiefkerze ueberschreitet. Solange es abwaerts geht, gilt das tiefste Tief der Strecke. Gerechnet wird auf abgeschlossenen Tageskerzen._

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
| Micron (MU) | 859,80 | 915,18 (19.08., Chart) | 548,13 (25.11.) | 0,9 x ATR | erfuellt | zu knapp | !! |
| Microsoft (MSFT) | 348,28 | 477,15 (18.08., Chart) | 418,67 (16.12.) | 8,7 x ATR | erfuellt | OK | + |
| Microsoft II (MSFT) | 474,89 | 477,15 (18.08., Chart) | 418,67 (16.12.) | 0,2 x ATR | erfuellt | zu knapp | !! |
| Oracle (ORCL) | 112,72 | 137,44 (19.08., Chart) | 92,27 (07.12.) | 3,9 x ATR | erfuellt | OK | + |
| Gold (Spot) (XAUUSD=X) | 4.171,71 | KEINE KURSDATEN | | | - | k.A. | - |

_Legende: `+` erfuellt (ab 2,0 x ATR), `!` knapp, `!!` zu knapp (unter 1,0 x ATR), `X` Regelbruch._

### Ueberhitzung — Verkaufssignal bestehender Positionen

Nur fuer Positionen mit `typ: Bestand`. RSI(14) nach Wilder-Glaettung; ab 70 gilt der Basiswert als ueberkauft. Die Umkehrkerze (Schlusskurs unter Eroeffnung UND unter Vortageshoch UND unter Vortagestief) ist ein eigenstaendiges Warnsignal, unabhaengig vom RSI-Stand.

| Wert | RSI | Umkehrkerze | Urteil | |
|---|---|---|---|---|
| Take-Two (TTWO) | 46,0 | nein | unauffaellig | + |
| Meta Platforms (META) | 68,1 | nein | beobachten | ! |
| Micron (MU) | 51,4 | nein | unauffaellig | + |
| Microsoft (MSFT) | 46,1 | nein | unauffaellig | + |
| Microsoft II (MSFT) | 46,1 | nein | unauffaellig | + |
| Oracle (ORCL) | 56,3 | nein | unauffaellig | + |
| Gold (Spot) (XAUUSD=X) | k.A. | k.A. | k.A. | - |

_Legende: `+` unauffaellig, `!` beobachten (ab 60 RSI), `!!` ueberkauft (ab 70 RSI), `X` Umkehrkerze — reines Warnsignal, kein automatischer Verkauf._

## Kaufsignal — bitte pruefen

- **NVIDIA**: Marke erreicht — CHART PRUEFEN. Kurs 134,91, Marke 209,00.
- **Applied Materials**: Marke erreicht — CHART PRUEFEN. Kurs 300,09, Marke 465,00.

## Achtung

- **Take-Two**: Die KO-Schwelle 228,82 liegt nur 0,28 x ATR unter dem Tief 231,58 vom 20.08.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Take-Two**: Der Kurs 212,27 steht nur -1,70 x ATR ueber dem KO 228,82. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.
- **Meta Platforms**: Die KO-Schwelle 518,85 liegt nur 0,22 x ATR unter dem Tief 524,52 vom 30.07.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Micron**: Die KO-Schwelle 859,80 liegt nur 0,93 x ATR unter dem Tief 915,18 vom 19.08.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Micron**: Der Kurs 773,92 steht nur -1,43 x ATR ueber dem KO 859,80. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.
- **Microsoft II**: Die KO-Schwelle 474,89 liegt nur 0,15 x ATR unter dem Tief 477,15 vom 18.08.2026. Nach Regel 2 bedeutet das reduzierten Einsatz, kein Ausschluss.
- **Microsoft II**: Der Kurs 458,90 steht nur -1,08 x ATR ueber dem KO 474,89. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.
- **Oracle**: Der Kurs 118,04 steht nur 0,83 x ATR ueber dem KO 112,72. Eine Tagesschwankung reicht rechnerisch fuer den Totalverlust.

## Ohne Befund

- **Gold (Spot)** (XAUUSD=X): keine Kursdaten von Yahoo. Der Wert wird uebersprungen, alle Angaben fehlen. Bei Edelmetallen liegt es am Spot-Ticker - der Future waere ein Ersatz, notiert aber hoeher (Contango), deshalb wird hier NICHT automatisch umgeschaltet: die KO-Pruefung wuerde sonst falsch rechnen.

### Kaufkandidaten — Umkehr abwarten

Umkehr = Hammer-Kerze ODER hoeheres Hoch als der Vortag. Die Spalte Schwelle ist wertspezifisch (Entscheidung 79): p75 des RSI an den historischen Tiefs dieses Wertes an genau der Tiefsposition, an der er heute steht, mit Fallzahl und Anteil der Abwaertsserien, die so weit kamen. Keine Mindestfallzahl, keine Pauschale, kein Pooling ueber Werte. Der RSI loest KEIN Urteil und keine Ampel aus - RSI und Schwelle nebeneinander sind die Einordnung, entschieden wird am Chart. Der KO-Vorschlag ist Tief minus 2,0 x ATR - die tatsaechliche Schwelle waehlst du erst nach der Kaufentscheidung in Trade Republic.

| Wert | Kurs | Marke | Abstand | Tief | ATR | RSI | Schwelle | KO-Vorschlag | Einsatz | Signal | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NVIDIA (NVDA) _Kandidat_ | 134,91 | 209,00 | -35,4 % | 133,89 | 7,69 | 42,5 | k.A. (noch nie) | 118,51 | **150,00 EUR** | Marke erreicht — CHART PRUEFEN | + |
| Applied Materials (AMAT) _Kandidat_ | 300,09 | 465,00 | -35,5 % | 292,58 | 19,25 | 42,1 | 38,8 (47 Faelle, 13,7 % der Serien) | 254,08 | **150,00 EUR** | Marke erreicht — CHART PRUEFEN | + |

_Legende: `+` Signal da, `!` Signal da aber RSI zu hoch, `-` warten._

### Positionsgroesse nach Regel 2

| Wert | Bezugstief | Puffer | Faktor | Einsatz | Hinweis |
|---|---|---|---|---|---|
| Take-Two (TTWO) | 231,58 (20.08., Chart) | 0,28 x ATR | 0,14 | **64,20 EUR** | kaufbar |
| Meta Platforms (META) | 524,52 (30.07., Chart) | 0,22 x ATR | 0,11 | **61,08 EUR** | kaufbar |
| Micron (MU) | 915,18 (19.08., Chart) | 0,93 x ATR | 0,46 | **96,26 EUR** | kaufbar |
| Microsoft (MSFT) | 477,15 (18.08., Chart) | 8,68 x ATR | 1,00 | **150,00 EUR** | kaufbar |
| Microsoft II (MSFT) | 477,15 (18.08., Chart) | 0,15 x ATR | 0,08 | **57,61 EUR** | kaufbar |
| Oracle (ORCL) | 137,44 (19.08., Chart) | 3,86 x ATR | 1,00 | **150,00 EUR** | kaufbar |

_Einsatz inklusive Ordergebuehr. Das tiefste Tief des Fensters steht in der Tabelle oben weiterhin zur Einordnung, geht aber nicht in die Bewertung ein._

### Empfohlene KO-Schwelle

Tief minus 2,0 x ATR. Die Hebelangabe ist das, was sich bei diesem KO rechnerisch ergibt - sie zeigt, welchen Hebel deine eigene Regel zulaesst.

| Wert | Kurs | ATR | nach Trendtief | Hebel | konservativ | Hebel |
|---|---|---|---|---|---|---|
| Take-Two (TTWO) | 212,27 | 9,72 | 178,11 | 6,2x | 164,43 | 4,4x |
| Meta Platforms (META) | 732,19 | 25,59 | 588,57 | 5,1x | 507,50 | 3,3x |
| Micron (MU) | 773,92 | 59,86 | 628,12 | 5,3x | 428,40 | 2,2x |
| Microsoft (MSFT) | 458,90 | 14,84 | 425,67 | 13,8x | 388,99 | 6,6x |
| Microsoft II (MSFT) | 458,90 | 14,84 | 425,67 | 13,8x | 388,99 | 6,6x |
| Oracle (ORCL) | 118,04 | 6,41 | 103,32 | 8,0x | 79,45 | 3,1x |

_'nach Trendtief' orientiert sich am juengsten Tief und laesst mehr Hebel zu. 'konservativ' orientiert sich am tiefsten Tief des Fensters und ueberlebt auch einen Rueckfall dorthin._

## Tiefs im Detail mit Volumen

| Wert | Datum | Tief | Volumen | rel. zu Ø 20 T | Tief -> KO |
|---|---|---|---|---|---|
| Take-Two (TTWO) | 16.12.2026 | 197,54 | 4,0 Mio. | 0,79x (duenn) | -15,8 % |
| Take-Two (TTWO) | 03.12.2026 | 226,16 | 4,3 Mio. | 0,73x (duenn) | -1,2 % |
| Take-Two (TTWO) | 20.11.2026 | 200,01 | 10,6 Mio. | 2,35x (Kapitulation) | -14,4 % |
| Meta Platforms (META) | 09.12.2026 | 639,75 | 12,5 Mio. | 0,85x | 18,9 % |
| Meta Platforms (META) | 04.12.2026 | 622,45 | 13,6 Mio. | 0,87x | 16,6 % |
| Meta Platforms (META) | 20.11.2026 | 558,68 | 25,7 Mio. | 1,22x (erhoeht) | 7,1 % |
| Micron (MU) | 22.12.2026 | 747,85 | 54,5 Mio. | 1,31x (erhoeht) | -15,0 % |
| Micron (MU) | 07.12.2026 | 653,88 | 31,0 Mio. | 0,85x | -31,5 % |
| Micron (MU) | 25.11.2026 | 548,13 | 53,0 Mio. | 1,47x (erhoeht) | -56,9 % |
| Microsoft (MSFT) | 22.12.2026 | 455,35 | 17,2 Mio. | 0,59x (duenn) | 23,5 % |
| Microsoft (MSFT) | 16.12.2026 | 418,67 | 31,1 Mio. | 1,13x | 16,8 % |
| Microsoft (MSFT) | 04.12.2026 | 446,13 | 28,2 Mio. | 1,00x | 21,9 % |
| Microsoft II (MSFT) | 22.12.2026 | 455,35 | 17,2 Mio. | 0,59x (duenn) | -4,3 % |
| Microsoft II (MSFT) | 16.12.2026 | 418,67 | 31,1 Mio. | 1,13x | -13,4 % |
| Microsoft II (MSFT) | 04.12.2026 | 446,13 | 28,2 Mio. | 1,00x | -6,4 % |
| Oracle (ORCL) | 22.12.2026 | 116,13 | 20,3 Mio. | 0,51x (duenn) | 2,9 % |
| Oracle (ORCL) | 11.12.2026 | 95,35 | 29,8 Mio. | 0,99x | -18,2 % |
| Oracle (ORCL) | 07.12.2026 | 92,27 | 39,0 Mio. | 1,29x (erhoeht) | -22,2 % |

## Fuer die Excel — Blatt 'Report'

_Diese Zeilen in die gelben Spalten uebertragen. Reihenfolge wie dort._

| Ticker | Kurs | ATR(14) | RSI | Chart-Tief | Datum Tief | Vol. rel. |
|---|---|---|---|---|---|---|
| TTWO | 212,27 | 9,72 | 46,0 | 231,58 | 2026-08-20 | 0,79 |
| META | 732,19 | 25,59 | 68,1 | 524,52 | 2026-07-30 | 0,85 |
| MU | 773,92 | 59,86 | 51,4 | 915,18 | 2026-08-19 | 1,31 |
| MSFT | 458,90 | 14,84 | 46,1 | 477,15 | 2026-08-18 | 0,59 |
| ORCL | 118,04 | 6,41 | 56,3 | 137,44 | 2026-08-19 | 0,51 |
| NVDA | 134,91 | 7,69 | 42,5 | 133,89 | 2026-12-22 | - |
| AMAT | 300,09 | 19,25 | 42,1 | 292,58 | 2026-12-22 | - |

---

_Automatisch erzeugt. Kursdaten von Yahoo Finance ueber yfinance. Volumen ist das Tagesvolumen der jeweiligen Referenzboerse; bei Spot- und Futures-Tickern liefert Yahoo keine brauchbaren Werte, dort steht n/a. Keine Anlageberatung._
