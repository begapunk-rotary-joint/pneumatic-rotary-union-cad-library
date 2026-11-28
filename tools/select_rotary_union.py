#!/usr/bin/env python3
"""BEGAPUNK Pneumatic Rotary Union Selector CLI.

Filter all 23 published BEGAPUNK pneumatic rotary union models by passage count,
speed (RPM), operating pressure, through-bore diameter, seal series, media, or
integrated electrical leads.

Examples:
    python tools/select_rotary_union.py --passages 2 --rpm 150 --bore 16
    python tools/select_rotary_union.py --series clearance-seal --rpm 1200
    python tools/select_rotary_union.py --electrical
    python tools/select_rotary_union.py --media oil --json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

CATALOG_PATH = Path(__file__).resolve().parent.parent / "catalog" / "models.json"


def load_models() -> list[dict[str, Any]]:
    data = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    return data["models"]


def filter_models(
    models: list[dict[str, Any]],
    *,
    passages: int | None = None,
    min_passages: int | None = None,
    rpm: float | None = None,
    pressure_mpa: float | None = None,
    min_bore_mm: float | None = None,
    series: str | None = None,
    media: str | None = None,
    electrical: bool = False,
) -> list[dict[str, Any]]:
    results = []
    for m in models:
        if passages is not None and m["passages"] != passages:
            continue
        if min_passages is not None and m["passages"] < min_passages:
            continue
        if rpm is not None and m["maxRpm"] < rpm:
            continue
        if pressure_mpa is not None and m["maxPressureMPa"] < pressure_mpa:
            continue
        if min_bore_mm is not None:
            bore = m.get("throughBoreMm")
            if bore is None or bore < min_bore_mm:
                continue
        if series is not None and m["series"] != series:
            continue
        if media is not None and media.lower() not in [x.lower() for x in m["media"]]:
            continue
        if electrical and m.get("electricalLeads", 0) <= 0:
            continue
        results.append(m)
    return sorted(results, key=lambda x: (x["passages"], -x["maxRpm"], x["model"]))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Filter BEGAPUNK pneumatic rotary union models and locate matching 2D PDF / 3D STEP files."
    )
    parser.add_argument("--passages", type=int, help="Exact number of independent pneumatic passages (e.g. 1, 2, 3, 4, 8, 10, 12, 16)")
    parser.add_argument("--min-passages", type=int, help="Minimum number of independent pneumatic passages")
    parser.add_argument("--rpm", type=float, help="Required operating rotational speed in RPM")
    parser.add_argument("--pressure", type=float, help="Required operating pressure in MPa (1 MPa = 10 bar)")
    parser.add_argument("--bore", type=float, help="Minimum verified through-bore diameter in mm")
    parser.add_argument("--series", choices=["contact-seal", "clearance-seal"], help="Seal architecture")
    parser.add_argument("--media", choices=["air", "oil", "water"], help="Working medium listed on the drawing")
    parser.add_argument("--electrical", action="store_true", help="Require integrated electrical leads (pneumatic-electric hybrid)")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output matching models as JSON")
    args = parser.parse_args()

    matches = filter_models(
        load_models(),
        passages=args.passages,
        min_passages=args.min_passages,
        rpm=args.rpm,
        pressure_mpa=args.pressure,
        min_bore_mm=args.bore,
        series=args.series,
        media=args.media,
        electrical=args.electrical,
    )

    if args.as_json:
        print(json.dumps(matches, indent=2, ensure_ascii=False))
        return 0

    if not matches:
        print("No standard catalog model matches all constraints.")
        print("Request a custom engineering review: https://www.begapunk.com/contact.html")
        return 0

    print(f"Found {len(matches)} matching BEGAPUNK model(s):\n")
    for m in matches:
        bore_txt = f"Ø{m['throughBoreMm']} mm" if m.get("throughBoreMm") else "Solid / per drawing"
        elec_txt = f" + {m['electricalLeads']} leads" if m.get("electricalLeads") else ""
        print(f"- {m['model']} [{m['series']}]")
        print(f"  Passages: {m['passages']}{elec_txt} | Max Speed: {m['maxRpm']} RPM | Max Pressure: {m['maxPressureMPa']} MPa")
        print(f"  Envelope: {m['envelopeMm']} mm | Through-bore: {bore_txt} | Ports: {m['ports']}")
        print(f"  2D PDF:   {m['pdfPath']} | 3D STEP: {m['stepPath']}")
        print(f"  Webpage:  {m['productUrl']}\n")

    print("Note: Verify combined pressure/RPM/duty-cycle limits against the model PDF drawing.")
    print("Engineering review & RFQ: https://www.begapunk.com/contact.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
