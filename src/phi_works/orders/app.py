"""CLI entrypoint for querying phi-WORKS/orders craft, tolerance, kinematic, and habitat specs."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from .catalog import load_shelf
from .harvester import plan_harvest
from .parametric import (
    HABITAT_SCALE_OF_PERMANENCE,
    ISO_FIT_CLASSES,
    ISO_METRIC_THREADS,
    LUMBER_DIMENSIONS,
    PERMACULTURE_ZONES,
    REULEAUX_PAIRS,
    nearest_preferred,
    render_fabrication_orders_svg,
)

__all__ = ["build_parser", "run"]


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the ``phi-works-orders`` CLI.

    Returns:
        Configured :class:`argparse.ArgumentParser`.
    """
    parser = argparse.ArgumentParser(
        prog="phi-works-orders",
        description=(
            "phi-WORKS Fabrication & Habitat Orders: threads, lumber, Renard, Reuleaux, Keyline."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=False)

    p_sum = sub.add_parser("summary", help="Show shelf coverage metrics.")
    p_sum.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_shelf = sub.add_parser("shelf", help="List cataloged craft, standard, and habitat works.")
    p_shelf.add_argument("--pillar", default=None, help="Filter by pillar key.")
    p_shelf.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_thr = sub.add_parser("thread", help="Show ISO metric coarse thread table or single size.")
    p_thr.add_argument("size", nargs="?", default=None, help="Thread designation (e.g. M6, M8).")
    p_thr.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_lum = sub.add_parser("lumber", help="Show NIST PS 20 nominal vs. actual lumber sections.")
    p_lum.add_argument("nominal", nargs="?", default=None, help="Nominal size (e.g. 2x4, 2x6).")
    p_lum.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_ren = sub.add_parser("renard", help="Snap a dimension to the nearest ISO 3 Renard number.")
    p_ren.add_argument("value", type=float, help="Target positive value.")
    p_ren.add_argument("--series", choices=("R5", "R10", "R20"), default="R10", help="Series key.")

    p_fit = sub.add_parser("fits", help="Show ISO 286 hole-basis preferred fit classes.")
    p_fit.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_kin = sub.add_parser("kinematics", help="Show Reuleaux's six lower kinematic pairs.")
    p_kin.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_hab = sub.add_parser("habitat", help="Show Yeomans Scale of Permanence & Permaculture Zones.")
    p_hab.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_plan = sub.add_parser("harvest-plan", help="Show rights-cleared public-domain harvest plan.")
    p_plan.add_argument("--slug", default=None, help="Filter by work slug.")
    p_plan.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_svg = sub.add_parser("render-svg", help="Render the Fabrication & Habitat Orders SVG plate.")
    p_svg.add_argument("--out", type=Path, required=True, help="Output SVG file path.")

    return parser


def run(argv: list[str] | None = None) -> int:
    """Execute the ``phi-works-orders`` CLI command.

    Args:
        argv: Optional command-line arguments list.

    Returns:
        POSIX exit status code (``0`` on success).
    """
    parser = build_parser()
    args = parser.parse_args(argv)
    command = args.command or "summary"
    shelf = load_shelf()

    if command == "summary":
        payload = shelf.summary()
        if getattr(args, "as_json", False):
            print(json.dumps(payload, indent=2))
        else:
            print(f"{shelf.imprint.title} ({shelf.imprint.org}/{shelf.imprint.repo})")
            print(
                f"Works: {payload['work_count']} | Plates: {payload['plate_count']} | "
                f"Harvestable: {payload['harvestable_count']}"
            )
            for key, count in payload["pillar_counts"].items():
                print(f"  - {key}: {count}")
        return 0

    if command == "shelf":
        works = shelf.by_pillar(args.pillar) if args.pillar else shelf.works
        if args.as_json:
            print(json.dumps([w.to_dict() for w in works], indent=2))
        else:
            for work in works:
                print(f"[{work.stage}] {work.slug} ({work.year}) — {work.title} [{work.author}]")
        return 0

    if command == "thread":
        items = (
            [ISO_METRIC_THREADS[args.size.upper()]]
            if args.size
            else list(ISO_METRIC_THREADS.values())
        )
        if args.as_json:
            print(json.dumps([item.to_dict() for item in items], indent=2))
        else:
            for item in items:
                print(
                    f"{item.designation}: pitch={float(item.pitch_mm)}mm, "
                    f"tap={float(item.tap_drill_mm)}mm, clr={float(item.close_clearance_mm)}mm"
                )
        return 0

    if command == "lumber":
        items = (
            [LUMBER_DIMENSIONS[args.nominal.lower()]]
            if args.nominal
            else list(LUMBER_DIMENSIONS.values())
        )
        if args.as_json:
            print(json.dumps([item.to_dict() for item in items], indent=2))
        else:
            for item in items:
                t_mm = float(item.actual_thickness_mm)
                w_mm = float(item.actual_width_mm)
                print(
                    f"{item.nominal}: {item.actual_thickness_in}\" x "
                    f"{item.actual_width_in}\" ({t_mm:.1f} x {w_mm:.1f} mm)"
                )
        return 0

    if command == "renard":
        snapped = nearest_preferred(args.value, series=args.series)
        print(f"{args.value} -> {snapped} ({args.series})")
        return 0

    if command == "fits":
        if args.as_json:
            print(json.dumps([asdict(f) for f in ISO_FIT_CLASSES], indent=2))
        else:
            for fit in ISO_FIT_CLASSES:
                print(f"{fit.code} ({fit.category}): {fit.name} — {fit.application}")
        return 0

    if command == "kinematics":
        if args.as_json:
            print(json.dumps([asdict(p) for p in REULEAUX_PAIRS], indent=2))
        else:
            for pair in REULEAUX_PAIRS:
                print(f"[{pair.symbol}] {pair.name} (DOF={pair.dof}): {pair.motion_description}")
        return 0

    if command == "habitat":
        if args.as_json:
            print(
                json.dumps(
                    {
                        "scale_of_permanence": [asdict(h) for h in HABITAT_SCALE_OF_PERMANENCE],
                        "permaculture_zones": [asdict(z) for z in PERMACULTURE_ZONES],
                    },
                    indent=2,
                )
            )
        else:
            for layer in HABITAT_SCALE_OF_PERMANENCE:
                print(f"{layer.rank}. {layer.layer} ({layer.timescale}) — {layer.stewardship_rule}")
        return 0

    if command == "harvest-plan":
        plan = plan_harvest(slug=args.slug)
        if args.as_json:
            print(json.dumps(plan, indent=2))
        else:
            for item in plan:
                print(f"{item['slug']} ({item['rights_status']}): {len(item['urls'])} archive URLs")
        return 0

    if command == "render-svg":
        svg_text = render_fabrication_orders_svg()
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(svg_text, encoding="utf-8")
        print(f"Wrote {args.out}")
        return 0

    return 1
