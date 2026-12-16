"""Tageskerzen (Open/High/Low/Close) der Indizes S&P 500, Nasdaq-100, Dow Jones, DAX.

Zweck (Peter 16.12.2026): Trefferquote der stock3-Index-Pfeile (Paulus) pruefen -
dafuer braucht man Tageshoch und Tagestief, nicht nur den Schluss.
Schreibt docs/kerzen/index_tag.csv (Spalten: ticker, zeit, o, h, l, c). Eigene Datei,
damit die Aktien-Kerzen (tag.csv.gz) unberuehrt bleiben.
Aufruf: python indexkerzen.py
"""
import os
import sys

import pandas as pd
import yfinance as yf

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, "docs", "kerzen", "index_tag.csv")
INDIZES = ["^GSPC", "^NDX", "^DJI", "^GDAXI"]
AB = "2026-01-01"


def main() -> int:
    teile = []
    for t in INDIZES:
        try:
            x = yf.download(t, start=AB, interval="1d", auto_adjust=False, progress=False)
        except Exception as exc:  # noqa: BLE001
            print(f"  ! {t}: {exc}")
            continue
        if isinstance(x.columns, pd.MultiIndex):
            x = x.droplevel(1, axis=1)
        x = x.dropna(subset=["Open", "High", "Low", "Close"])
        if not len(x):
            print(f"  ! {t}: keine Kerzen")
            continue
        idx = x.index.tz_localize(None) if x.index.tz is not None else x.index
        teile.append(pd.DataFrame({
            "ticker": t, "zeit": idx.strftime("%Y-%m-%d"),
            "o": x["Open"].round(2).values, "h": x["High"].round(2).values,
            "l": x["Low"].round(2).values, "c": x["Close"].round(2).values}))
        print(f"  {t}: {len(x)} Tage bis {idx[-1].strftime('%Y-%m-%d')}")
    if not teile:
        print("keine Daten erhalten")
        return 1
    df = pd.concat(teile, ignore_index=True).sort_values(["ticker", "zeit"])
    os.makedirs(os.path.dirname(ZIEL), exist_ok=True)
    df.to_csv(ZIEL, index=False)
    print(f"geschrieben: {ZIEL} ({len(df)} Zeilen)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
