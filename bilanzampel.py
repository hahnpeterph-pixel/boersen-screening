"""bilanzampel.py V1.1 (29.11.2026; V1.1: Klartext bei operativem Verlust, Peter: Dotcom-Warnzeichen "als feste Kriterien" ins Screening; gewaehlt:
"Nur Warnampel", "Woechentlich", alle vier Kriterien).

Zweck: Warnt vor dem Risiko eines ploetzlichen Kurseinbruchs (KO-Gefahr bei Zahlen oder Finanzierungs-News),
NICHT vor schlechten Kaufchancen. Die Ampel veraendert kein Ranking und keinen Filter - sie ist reine Info.

Vier Kriterien nach den Mustern der Dotcom-Krise 2000-2002 (Quartalsbilanzen von Yahoo, Umsatz/Cashflow
als Summe der letzten 4 Quartale = TTM):
  1. Schulden zu Umsatz      (Telekom-Muster, heute z. B. CoreWeave)  gelb ab 1,5x, rot ab 3,0x
  2. Investitionen > Cashflow (Geldverbrennung)                         gelb: Free Cashflow negativ,
                                                                        rot: Investitionen > 1,5x operativer
                                                                        Cashflow oder operativer Cashflow <= 0
  3. Lager & Forderungen      (Cisco-Muster: wachsen schneller als     gelb ab +25 Prozentpunkte, rot ab +50
                               der Umsatz, Vergleich zum Vorjahresquartal) Prozentpunkte ueber dem Umsatzwachstum;
                               Lager nur, wenn es mind. 5 % vom Umsatz ist
  4. Zinslast                 (operativer Gewinn / Zinsaufwand)        gelb unter 4x, rot unter 2x
Banken/Versicherer (Financial Services): Kriterien 1, 3 und 4 entfallen (Schulden sind dort Geschaeftsmodell).
Versorger und Immobilien: Kriterium 1 entfaellt (branchenueblich hoch), Zinslast zaehlt.

Gesamtampel: rot, wenn ein Kriterium rot ist; gelb, wenn eines gelb ist; gruen sonst;
grau, wenn weniger als 2 Kriterien auswertbar waren (dann bewusst KEIN gruen).

Nicht kostenlos verfuegbar und deshalb nicht enthalten: Kosten der Pleite-Versicherung (CDS),
Schulden ausserhalb der Bilanz (z. B. Meta/Hyperion), Kundenfinanzierung durch Lieferanten.

Laeuft woechentlich in der Kette "Anstoss Wochenendkette" VOR dem abschliessenden Screening.
Ausgabe: docs/bilanzampel.csv, docs/bilanzampel.md, docs/bilanzampel_log.txt.
"""
from __future__ import annotations

import json
import os
import sys
import time
import traceback
from datetime import datetime, timezone

import pandas as pd

DOCS = "docs"
CSV_AUS = os.path.join(DOCS, "bilanzampel.csv")
MD_AUS = os.path.join(DOCS, "bilanzampel.md")
LOG = os.path.join(DOCS, "bilanzampel_log.txt")

SCHULDEN_GELB, SCHULDEN_ROT = 1.5, 3.0
CAPEX_ROT = 1.5
WACHSTUM_GELB, WACHSTUM_ROT = 25.0, 50.0
LAGER_MIN_ANTEIL = 0.05
ZINS_GELB, ZINS_ROT = 4.0, 2.0

OHNE_SCHULDEN = {"Financial Services", "Utilities", "Real Estate"}
OHNE_ZINS_UND_LAGER = {"Financial Services"}

STUFE = {"gruen": 0, "gelb": 1, "rot": 2}

ZEILEN = {
    "umsatz": ["Total Revenue", "Operating Revenue"],
    "ebit": ["EBIT", "Operating Income"],
    "zins": ["Interest Expense", "Interest Expense Non Operating"],
    "schulden": ["Total Debt"],
    "lager": ["Inventory"],
    "forderungen": ["Accounts Receivable", "Receivables", "Gross Accounts Receivable"],
    "ocf": ["Operating Cash Flow", "Cash Flow From Continuing Operating Activities"],
    "capex": ["Capital Expenditure"],
}


def ticker_liste() -> list[str]:
    u = json.load(open("universe.json", encoding="utf-8"))
    out = []
    for k, v in u.items():
        if k.startswith("_") or k in ("COMMODITIES", "CRYPTO", "benchmarks"):
            continue
        for x in v:
            t = x if isinstance(x, str) else (x.get("ticker") or x.get("symbol") if isinstance(x, dict) else None)
            if t and t not in out:
                out.append(t)
    return out


def sektoren() -> dict[str, str]:
    pfad = os.path.join(DOCS, "analysten.csv")
    if not os.path.exists(pfad):
        return {}
    a = pd.read_csv(pfad, usecols=["ticker", "sektor"]).dropna()
    return dict(zip(a.ticker, a.sektor))


def reihe(df: pd.DataFrame | None, schluessel: str) -> pd.Series | None:
    """Zeile als Zeitreihe, neuestes Quartal zuerst, ohne Luecken."""
    if df is None or df.empty:
        return None
    for name in ZEILEN[schluessel]:
        if name in df.index:
            s = pd.to_numeric(df.loc[name], errors="coerce").dropna()
            if len(s):
                return s.sort_index(ascending=False)
    return None


def ttm(s: pd.Series | None) -> float | None:
    """Summe der letzten 4 Quartale - nur, wenn sie lueckenlos sind (hoechstens gut ein Jahr Spanne)."""
    if s is None or len(s) < 4:
        return None
    if (s.index[0] - s.index[3]).days > 300:
        return None
    return float(s.iloc[:4].sum())


def vorjahr_wachstum(s: pd.Series | None) -> float | None:
    """Neuestes Quartal gegen das Quartal ein Jahr davor (Index 4), in Prozent."""
    if s is None or len(s) < 5 or not s.iloc[4]:
        return None
    return (float(s.iloc[0]) / float(s.iloc[4]) - 1) * 100


def bewerte(daten: dict, sektor: str) -> dict:
    erg = {}
    gruende = []
    umsatz = ttm(daten.get("umsatz"))

    # 1. Schulden zu Umsatz
    k1 = None
    s = daten.get("schulden")
    if sektor not in OHNE_SCHULDEN and s is not None and umsatz and umsatz > 0:
        k1 = float(s.iloc[0]) / umsatz
        erg["schulden_zu_umsatz"] = round(k1, 2)
        a = "rot" if k1 >= SCHULDEN_ROT else "gelb" if k1 >= SCHULDEN_GELB else "gruen"
        erg["k_schulden"] = a
        if a != "gruen":
            gruende.append(f"Schulden {k1:.1f}x Umsatz".replace(".", ","))

    # 2. Investitionen > Cashflow
    ocf, capex = ttm(daten.get("ocf")), ttm(daten.get("capex"))
    if ocf is not None and capex is not None:
        inv = abs(capex)
        fcf = ocf - inv
        erg["free_cashflow_ttm"] = round(fcf)
        erg["capex_zu_ocf"] = round(inv / ocf, 2) if ocf > 0 else None
        if ocf <= 0 or inv > CAPEX_ROT * ocf:
            a = "rot"
        elif fcf < 0:
            a = "gelb"
        else:
            a = "gruen"
        erg["k_cashflow"] = a
        if a != "gruen":
            gruende.append("operativer Cashflow negativ" if ocf <= 0
                           else f"Investitionen {inv / ocf:.1f}x Cashflow".replace(".", ","))

    # 3. Lager & Forderungen gegen Umsatzwachstum
    if sektor not in OHNE_ZINS_UND_LAGER:
        w_umsatz = vorjahr_wachstum(daten.get("umsatz"))
        if w_umsatz is not None:
            schlechteste, text = None, None
            for key, label in (("lager", "Lager"), ("forderungen", "Forderungen")):
                r = daten.get(key)
                w = vorjahr_wachstum(r)
                if w is None:
                    continue
                if key == "lager" and umsatz and float(r.iloc[0]) < LAGER_MIN_ANTEIL * umsatz:
                    continue
                erg[f"{key}_wachstum_pct"] = round(w, 1)
                abstand = w - w_umsatz
                if schlechteste is None or abstand > schlechteste:
                    schlechteste = abstand
                    text = f"{label} +{w:.0f} % bei Umsatz {w_umsatz:+.0f} %"
            erg["umsatz_wachstum_pct"] = round(w_umsatz, 1)
            if schlechteste is not None:
                a = "rot" if schlechteste >= WACHSTUM_ROT else "gelb" if schlechteste >= WACHSTUM_GELB else "gruen"
                erg["k_lager_forderungen"] = a
                if a != "gruen":
                    gruende.append(text)

    # 4. Zinslast
    if sektor not in OHNE_ZINS_UND_LAGER:
        ebit, zins = ttm(daten.get("ebit")), ttm(daten.get("zins"))
        if ebit is not None and zins is not None and abs(zins) > 0:
            deckung = ebit / abs(zins)
            erg["zinsdeckung"] = round(deckung, 1)
            a = "rot" if deckung < ZINS_ROT else "gelb" if deckung < ZINS_GELB else "gruen"
            erg["k_zinslast"] = a
            if a != "gruen":
                gruende.append("operativer Verlust - Zinsen nicht gedeckt" if deckung < 0
                               else f"Gewinn deckt Zinsen nur {deckung:.1f}x".replace(".", ","))

    kriterien = [v for k, v in erg.items() if k.startswith("k_")]
    if sektor in OHNE_ZINS_UND_LAGER:
        erg.update(bilanz_ampel="grau", bilanz_grund="Bank/Versicherer - Kriterien passen nicht",
                   kriterien_auswertbar=len(kriterien))
        return erg
    if len(kriterien) < 2:
        ampel = "grau"
    else:
        ampel = max(kriterien, key=lambda x: STUFE[x])
    erg["bilanz_ampel"] = ampel
    erg["bilanz_grund"] = "; ".join(gruende) if gruende else ("zu wenig Daten" if ampel == "grau" else "")
    erg["kriterien_auswertbar"] = len(kriterien)
    return erg


def abrufen(t: str) -> tuple[dict, str | None]:
    import yfinance as yf
    letzter_fehler = None
    for versuch in range(3):
        try:
            tk = yf.Ticker(t)
            gv = tk.quarterly_income_stmt
            bil = tk.quarterly_balance_sheet
            cf = tk.quarterly_cashflow
            daten = {
                "umsatz": reihe(gv, "umsatz"), "ebit": reihe(gv, "ebit"), "zins": reihe(gv, "zins"),
                "schulden": reihe(bil, "schulden"), "lager": reihe(bil, "lager"),
                "forderungen": reihe(bil, "forderungen"),
                "ocf": reihe(cf, "ocf"), "capex": reihe(cf, "capex"),
            }
            stand = None
            for df in (bil, gv):
                if df is not None and not df.empty:
                    stand = str(max(df.columns).date())
                    break
            if stand is None and versuch < 2:
                time.sleep(3)
                continue
            return daten, stand
        except Exception as e:  # noqa: BLE001
            letzter_fehler = repr(e)
            time.sleep(3)
    raise RuntimeError(letzter_fehler or "keine Daten")


def schreibe_md(df: pd.DataFrame, jetzt: str) -> None:
    zeilen = [f"# Bilanz-Ampel (Dotcom-Warnzeichen)", "",
              f"Stand: {jetzt} UTC · woechentlich · reine Info, veraendert kein Ranking.", "",
              "Kriterien: Schulden zu Umsatz · Investitionen > Cashflow · Lager & Forderungen gegen Umsatz · Zinslast.",
              ""]
    zaehl = df.bilanz_ampel.value_counts().to_dict()
    zeilen.append("Verteilung: " + " · ".join(f"{k} {zaehl.get(k, 0)}" for k in ("rot", "gelb", "gruen", "grau")))
    for stufe in ("rot", "gelb"):
        teil = df[df.bilanz_ampel == stufe].sort_values("ticker")
        zeilen += ["", f"## {stufe.capitalize()} ({len(teil)})", "", "| Wert | Grund | Bilanz vom |", "|---|---|---|"]
        for r in teil.itertuples():
            zeilen.append(f"| {r.ticker} | {r.bilanz_grund} | {r.bilanz_stand or ''} |")
    grau = df[df.bilanz_ampel == "grau"].ticker.tolist()
    zeilen += ["", f"## Grau – zu wenig Daten ({len(grau)})", "", ", ".join(grau) if grau else "keine"]
    with open(MD_AUS, "w", encoding="utf-8") as f:
        f.write("\n".join(zeilen) + "\n")


def main() -> None:
    os.makedirs(DOCS, exist_ok=True)
    jetzt = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    sek = sektoren()
    rows, log = [], [f"Lauf {jetzt} UTC"]
    for t in ticker_liste():
        sektor = sek.get(t, "")
        try:
            daten, stand = abrufen(t)
            erg = bewerte(daten, sektor)
        except Exception as e:  # noqa: BLE001
            log.append(f"{t}: FEHLER {e}")
            erg, stand = {"bilanz_ampel": "grau", "bilanz_grund": "Abruf fehlgeschlagen", "kriterien_auswertbar": 0}, None
        rows.append({"ticker": t, "sektor": sektor, "bilanz_stand": stand, "abruf": jetzt, **erg})
        time.sleep(0.4)
    df = pd.DataFrame(rows)
    spalten = ["ticker", "sektor", "bilanz_ampel", "bilanz_grund", "bilanz_stand", "abruf", "kriterien_auswertbar",
               "k_schulden", "k_cashflow", "k_lager_forderungen", "k_zinslast", "schulden_zu_umsatz",
               "free_cashflow_ttm", "capex_zu_ocf", "umsatz_wachstum_pct", "lager_wachstum_pct",
               "forderungen_wachstum_pct", "zinsdeckung"]
    df = df.reindex(columns=spalten)
    # Sicherung: Liefert Yahoo fast nichts, die Vorwoche NICHT ueberschreiben (sonst stuende alles auf grau).
    if (df.bilanz_ampel != "grau").sum() < 0.5 * len(df) and os.path.exists(CSV_AUS):
        log.append(f"ABBRUCH: nur {(df.bilanz_ampel != 'grau').sum()} von {len(df)} Werten auswertbar - "
                   "Vorwochenstand bleibt stehen.")
        open(LOG, "w", encoding="utf-8").write("\n".join(log) + "\n")
        print(log[-1])
        sys.exit(0)
    df.to_csv(CSV_AUS, index=False)
    schreibe_md(df, jetzt)
    log.append("Verteilung: " + df.bilanz_ampel.value_counts().to_dict().__repr__())
    open(LOG, "w", encoding="utf-8").write("\n".join(log) + "\n")
    print(log[-1])


if __name__ == "__main__":
    try:
        main()
    except Exception:  # noqa: BLE001
        os.makedirs(DOCS, exist_ok=True)
        open(LOG, "a", encoding="utf-8").write(traceback.format_exc())
        raise
