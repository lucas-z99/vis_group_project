#!/usr/bin/env python3
"""Build ours_data.js from the canonical food-program CSV."""
import csv
import json
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = HERE / "food_programs.csv"
OUT = ROOT / "ours_data.js"

TYPE_ORDER = ("food_bank", "meal_program", "food_delivery", "other_food_program")
REGION_ORDER = ("Toronto", "Peel", "York", "Durham", "Halton", "Other Ontario")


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

    payload = {"sites": sites, "meta": meta}
    text = "window.OURS_DATA = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"
    OUT.write_text(text, encoding="utf-8")
    print("wrote %s (%d bytes, %d sites, skipped %d)" % (OUT, OUT.stat().st_size, len(sites), len(skipped)))
    print("by type:", dict(meta["counts_by_type"]))
    print("by region:", dict(meta["counts_by_region"]))
    print("approx:", meta["approx_n"])


if __name__ == "__main__":
    main()
