"""Demonstrate phi-WORKS/orders threads, lumber, Renard numbers, habitat zones, and SVG export."""

from __future__ import annotations

import json
from pathlib import Path

from phi_works.orders import (
    HABITAT_SCALE_OF_PERMANENCE,
    ISO_METRIC_THREADS,
    LUMBER_DIMENSIONS,
    load_shelf,
    nearest_preferred,
    render_fabrication_orders_svg,
)


def main() -> None:
    """Run the fabrication & habitat orders demo and generate its SVG plate."""
    shelf = load_shelf()
    print("=== phi-WORKS Orders Shelf Summary ===")
    print(json.dumps(shelf.summary(), indent=2))

    print("\n=== ISO Metric Thread Example (M8) ===")
    print(json.dumps(ISO_METRIC_THREADS["M8"].to_dict(), indent=2))

    print("\n=== NIST PS 20 Dressed Lumber Example (2x6) ===")
    print(json.dumps(LUMBER_DIMENSIONS["2x6"].to_dict(), indent=2))

    print(f"\n=== Renard R10 Snap ===\n  17.3 mm -> {nearest_preferred(17.3, 'R10')} mm")
    print(f"\n=== Yeomans Scale of Permanence ({len(HABITAT_SCALE_OF_PERMANENCE)} layers) ===")
    for layer in HABITAT_SCALE_OF_PERMANENCE[:4]:
        print(f"  {layer.rank}. {layer.layer}: {layer.stewardship_rule}")

    repo_root = Path(__file__).resolve().parents[1]
    svg_path = repo_root / "docsrc" / "_static" / "images" / "fabrication_habitat_orders.svg"
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(render_fabrication_orders_svg(), encoding="utf-8")
    print(f"\nGenerated SVG plate: {svg_path}")


if __name__ == "__main__":
    main()
