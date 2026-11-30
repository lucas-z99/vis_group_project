#!/usr/bin/env python3
"""Build ours_data.js from the canonical food-program CSV and poverty tables."""
import csv
import json
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = HERE / "food_programs.csv"
NBHD_SRC = HERE / "toronto_nbhd158_poverty_census2021.csv"
CD_SRC = HERE / "ontario_cd_poverty_census2021.csv"
OUT = ROOT / "ours_data.js"

TYPE_ORDER = ("food_bank", "meal_program", "food_delivery", "other_food_program")
REGION_ORDER = ("Toronto", "Peel", "York", "Durham", "Halton", "Other Ontario")

# Rounded 5-class breaks near quintiles of neighbourhood + non-Toronto CD rates.
# Classes: <9, 9–11, 11–13, 13–16, ≥16 (% LIM-AT).
POVERTY_BREAKS = [9, 11, 13, 16]
POVERTY_COLORS = ["#f2f0f7", "#cbc9e2", "#9e9ac8", "#756bb1", "#54278f"]
TORONTO_CDUID = "3520"


def _num(v):
    if v is None or v == "":
        return None
    try:
        x = float(v)
    except ValueError:
        return None
    if x != x:  # NaN
        return None
    if x == int(x):
        return int(x)
    return x


def load_poverty():
    nbhd = {}
    with NBHD_SRC.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            code = str(int(row["AREA_SHORT_CODE"]))
            nbhd[code] = {
                "name": (row.get("AREA_NAME") or "").strip(),
                "med_total": _num(row.get("median_hh_total_income_2020")),
                "med_aftertax": _num(row.get("median_hh_aftertax_income_2020")),
                "lim_count": _num(row.get("lim_at_count")),
                "lim_pct": _num(row.get("lim_at_pct")),
            }

    cd = {}
    with CD_SRC.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cduid = (row.get("CDUID") or "").strip()
            cd[cduid] = {
                "name": (row.get("GEO") or "").strip(),
                "gta_region": (row.get("gta_region") or "").strip() or None,
                "households": _num(row.get("households_2021")),
                "med_total": _num(row.get("median_hh_total_income_2020")),
                "med_aftertax": _num(row.get("median_hh_aftertax_income_2020")),
                "lim_universe": _num(row.get("lim_universe")),
                "lim_count": _num(row.get("lim_at_count")),
                "lim_pct": _num(row.get("lim_at_pct")),
            }

    meta = {
        "generated": date.today().isoformat(),
        "measure": "Prevalence of low income, LIM-AT, % of people in private households",
        "census": "Census 2021",
        "income_year": 2020,
        "note": "Income figures are for 2020 and were boosted by pandemic benefits (CERB). This is the newest small-area data.",
        "breaks": POVERTY_BREAKS,
        "colors": POVERTY_COLORS,
        "labels": ["< 9%", "9–11%", "11–13%", "13–16%", "≥ 16%"],
        "toronto_cduid": TORONTO_CDUID,
        "n_nbhd": len(nbhd),
        "n_cd": len(cd),
        "sources": [
            {
                "name": "City of Toronto Neighbourhood Profiles 2021",
                "url": "https://open.toronto.ca/dataset/neighbourhood-profiles/",
                "licence": "Open Government Licence – Toronto",
                "file": "data_src/toronto_nbhd158_poverty_census2021.csv",
            },
            {
                "name": "Statistics Canada tables 98-10-0057-01 and 98-10-0103-01",
                "url": "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810005701",
                "licence": "Statistics Canada Open Licence",
                "file": "data_src/ontario_cd_poverty_census2021.csv",
            },
        ],
        "notes_file": "data_src/SOURCES_income.md",
    }
    return {"nbhd": nbhd, "cd": cd, "meta": meta}


def main():
    with SRC.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    sites = []
    skipped = []
    source_tokens = Counter()
    for row in rows:
        lat, lon = row.get("lat") or "", row.get("lon") or ""
        if not lat or not lon or row.get("geocode") == "failed":
            skipped.append({
                "id": row.get("id"),
                "name": row.get("name"),
                "reason": row.get("geocode") or "missing coordinates",
            })
            continue
        sources = (row.get("sources") or "").strip()
        for tok in sources.split(";"):
            tok = tok.strip()
            if tok:
                source_tokens[tok] += 1
        sites.append({
            "id": "fp" + str(row["id"]),
            "name": (row.get("name") or "").strip(),
            "type": (row.get("type") or "").strip(),
            "lat": float(lat),
            "lon": float(lon),
            "region": (row.get("region") or "").strip(),
            "address": (row.get("address") or "").strip(),
            "source": sources,
            "approx": (row.get("geocode") or "") == "town_centroid",
        })

    by_type = Counter(s["type"] for s in sites)
    by_region = Counter(s["region"] for s in sites)
    type_counts = {k: by_type[k] for k in TYPE_ORDER if k in by_type}
    type_counts.update({k: n for k, n in sorted(by_type.items()) if k not in TYPE_ORDER})
    region_counts = {k: by_region[k] for k in REGION_ORDER if k in by_region}
    region_counts.update({k: n for k, n in sorted(by_region.items()) if k not in REGION_ORDER})

    extra = ""
    if skipped:
        extra = ": " + "; ".join("%s (%s)" % (s["name"], s["reason"]) for s in skipped)

    meta = {
        "generated": date.today().isoformat(),
        "source_file": "data_src/food_programs.csv",
        "source_name": "VIS P Data Guy filtered food-program list (excl. school programs and Good Food Box)",
        "n": len(sites),
        "n_source_rows": len(rows),
        "excluded": "%d unlocated site(s) with failed or missing coordinates%s" % (len(skipped), extra),
        "approx": "approx=true when geocode is town_centroid (placed at town centre)",
        "farms": (
            "skipped; no Ontario-wide farm point dataset on the box. "
            "York Region Food Network 2024 asset map has 61 Agriculture-sector records "
            "(York only; farms, farm stores, farmers markets) that were dropped from this food-program list."
        ),
        "counts_by_type": type_counts,
        "counts_by_region": region_counts,
        "approx_n": sum(1 for s in sites if s["approx"]),
        "sources": dict(source_tokens.most_common()),
    }

    poverty = load_poverty()
    payload = {"sites": sites, "meta": meta, "poverty": poverty}
    text = "window.OURS_DATA = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"
    OUT.write_text(text, encoding="utf-8")
    print("wrote %s (%d bytes, %d sites, skipped %d)" % (OUT, OUT.stat().st_size, len(sites), len(skipped)))
    print("by type:", dict(meta["counts_by_type"]))
    print("by region:", dict(meta["counts_by_region"]))
    print("approx:", meta["approx_n"])
    print("poverty nbhd:", poverty["meta"]["n_nbhd"], "cd:", poverty["meta"]["n_cd"], "breaks:", poverty["meta"]["breaks"])


if __name__ == "__main__":
    main()
