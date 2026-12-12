"""Build data/inflation-monthly.csv from the frozen Eurostat extract in archive/.

Run from the repo root: python3 scripts/build.py
Refresh the extract first with: python3 scripts/build.py --download
"""
import csv
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
D = ROOT / "data"
URL = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/PRC_HICP_MINR/"
       "M.RCH_A+I25.TOTAL+FOOD+NRG+IGD_NNRG+SERV+TOT_X_NRG_FOOD.?format=SDMX-CSV")
CATEGORIES = {
    "TOTAL": "All items",
    "TOT_X_NRG_FOOD": "Core (excluding energy and food)",
    "FOOD": "Food, alcohol and tobacco",
    "NRG": "Energy",
    "IGD_NNRG": "Non-energy industrial goods",
    "SERV": "Services",
}
FLAGS = {"b": "break in series", "d": "definition differs", "e": "estimated", "p": "provisional", "u": "low reliability"}


def geo_names():
    with open(A / "geo-codelist.tsv", encoding="utf-8") as f:
        names = dict(line.rstrip("\n").split("\t", 1) for line in f if "\t" in line)
    names.update({"XK": "Kosovo", "EA": "Euro area (changing composition)", "EU": "European Union (changing composition)"})
    return names


def main():
    if "--download" in sys.argv:
        urllib.request.urlretrieve(URL, A / "prc_hicp_minr-extract.csv")
    names = geo_names()
    rows = defaultdict(dict)
    with open(A / "prc_hicp_minr-extract.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            # US rows dropped: Eurostat's reuse notice excludes US data from its general permission
            if not r["OBS_VALUE"] or r["geo"] == "US":
                continue
            key = (r["geo"], r["TIME_PERIOD"], r["coicop18"])
            col = "annual_rate_pct" if r["unit"] == "RCH_A" else "index_2025"
            rows[key][col] = r["OBS_VALUE"]
            flag = FLAGS.get(r["OBS_FLAG"], r["OBS_FLAG"])
            if flag:
                rows[key].setdefault("flags", set()).add(flag)
    order = list(CATEGORIES)
    out = []
    for (geo, period, cat), v in sorted(rows.items(), key=lambda kv: (kv[0][0], kv[0][1], order.index(kv[0][2]))):
        out.append(dict(
            geo=geo, area=names.get(geo, geo), date=f"{period}-01", category=CATEGORIES[cat],
            annual_rate_pct=v.get("annual_rate_pct", ""), index_2025=v.get("index_2025", ""),
            flags="; ".join(sorted(v.get("flags", [])))))
    D.mkdir(exist_ok=True)
    with open(D / "inflation-monthly.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print("inflation-monthly.csv", len(out))
    with open(A / "euro-adoption.csv") as f, open(D / "euro-adoption.csv", "w", newline="") as g:
        g.write(f.read())


if __name__ == "__main__":
    main()
