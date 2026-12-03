"""Exact engineering, tolerance, thread, lumber, kinematic, and habitat order engines."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Any
from xml.sax.saxutils import escape

__all__ = [
    "HABITAT_SCALE_OF_PERMANENCE",
    "ISO_FIT_CLASSES",
    "ISO_METRIC_THREADS",
    "LUMBER_DIMENSIONS",
    "PERMACULTURE_ZONES",
    "RENARD_SERIES",
    "REULEAUX_PAIRS",
    "HabitatLayerSpec",
    "ISOFitClassSpec",
    "ISOMetricThreadSpec",
    "LumberSpec",
    "PermacultureZoneSpec",
    "ReuleauxPairSpec",
    "inches_to_mm",
    "nearest_preferred",
    "render_fabrication_orders_svg",
]

MM_PER_INCH: Fraction = Fraction(127, 5)  # Exact international inch = 25.4 mm


@dataclass(frozen=True, slots=True)
class ISOMetricThreadSpec:
    """ISO 261 / ISO 68-1 metric coarse screw thread specification in exact rational mm."""

    designation: str
    major_mm: Fraction
    pitch_mm: Fraction
    tap_drill_mm: Fraction
    close_clearance_mm: Fraction
    medium_clearance_mm: Fraction
    hex_flats_mm: Fraction

    def to_dict(self) -> dict[str, Any]:
        """Serialize metric thread descriptor to JSON-compatible dictionary.

        Returns:
            Dictionary with exact rational strings and decimal millimeter readouts.
        """
        return {
            "designation": self.designation,
            "major_mm": float(self.major_mm),
            "pitch_mm": float(self.pitch_mm),
            "tap_drill_mm": float(self.tap_drill_mm),
            "close_clearance_mm": float(self.close_clearance_mm),
            "medium_clearance_mm": float(self.medium_clearance_mm),
            "hex_flats_mm": float(self.hex_flats_mm),
        }


@dataclass(frozen=True, slots=True)
class LumberSpec:
    """NIST PS 20 American Softwood Lumber nominal vs. exact actual dressed section."""

    nominal: str
    actual_thickness_in: Fraction
    actual_width_in: Fraction

    @property
    def actual_thickness_mm(self) -> Fraction:
        """Exact dressed thickness in millimeters."""
        return inches_to_mm(self.actual_thickness_in)

    @property
    def actual_width_mm(self) -> Fraction:
        """Exact dressed width in millimeters."""
        return inches_to_mm(self.actual_width_in)

    def to_dict(self) -> dict[str, Any]:
        """Serialize lumber dimensions in both exact inches and millimeters.

        Returns:
            Dictionary containing nominal name, exact fractional inches, and mm values.
        """
        return {
            "nominal": self.nominal,
            "actual_in": f"{self.actual_thickness_in} x {self.actual_width_in}",
            "actual_thickness_mm": float(self.actual_thickness_mm),
            "actual_width_mm": float(self.actual_width_mm),
        }


@dataclass(frozen=True, slots=True)
class ISOFitClassSpec:
    """ISO 286 hole-basis preferred engineering fit class."""

    code: str
    category: str
    name: str
    application: str


@dataclass(frozen=True, slots=True)
class ReuleauxPairSpec:
    """One of Franz Reuleaux's six lower kinematic pairs (1875)."""

    symbol: str
    name: str
    dof: int
    motion_description: str
    workshop_example: str


@dataclass(frozen=True, slots=True)
class HabitatLayerSpec:
    """One level of P. A. Yeomans's Keyline Scale of Permanence (1954)."""

    rank: int
    layer: str
    timescale: str
    brand_6s_analog: str
    stewardship_rule: str


@dataclass(frozen=True, slots=True)
class PermacultureZoneSpec:
    """One concentric stewardship zone (Zone 0–5) from Mollison & Holmgren."""

    zone: int
    name: str
    visit_frequency: str
    elements: str


# ISO 3 Charles Renard (1877) Preferred Number series (rounded canonical decade values).
RENARD_SERIES: dict[str, tuple[Fraction, ...]] = {
    "R5": (
        Fraction(10, 10),
        Fraction(16, 10),
        Fraction(25, 10),
        Fraction(40, 10),
        Fraction(63, 10),
        Fraction(100, 10),
    ),
    "R10": (
        Fraction(100, 100),
        Fraction(125, 100),
        Fraction(160, 100),
        Fraction(200, 100),
        Fraction(250, 100),
        Fraction(315, 100),
        Fraction(400, 100),
        Fraction(500, 100),
        Fraction(630, 100),
        Fraction(800, 100),
        Fraction(1000, 100),
    ),
    "R20": (
        Fraction(100, 100),
        Fraction(112, 100),
        Fraction(125, 100),
        Fraction(140, 100),
        Fraction(160, 100),
        Fraction(180, 100),
        Fraction(200, 100),
        Fraction(224, 100),
        Fraction(250, 100),
        Fraction(280, 100),
        Fraction(315, 100),
        Fraction(355, 100),
        Fraction(400, 100),
        Fraction(450, 100),
        Fraction(500, 100),
        Fraction(560, 100),
        Fraction(630, 100),
        Fraction(710, 100),
        Fraction(800, 100),
        Fraction(900, 100),
        Fraction(1000, 100),
    ),
}


ISO_METRIC_THREADS: dict[str, ISOMetricThreadSpec] = {
    "M3": ISOMetricThreadSpec(
        "M3", Fraction(3), Fraction(1, 2), Fraction(5, 2),
        Fraction(16, 5), Fraction(17, 5), Fraction(11, 2),
    ),
    "M4": ISOMetricThreadSpec(
        "M4", Fraction(4), Fraction(7, 10), Fraction(33, 10),
        Fraction(43, 10), Fraction(9, 2), Fraction(7),
    ),
    "M5": ISOMetricThreadSpec(
        "M5", Fraction(5), Fraction(4, 5), Fraction(21, 5),
        Fraction(53, 10), Fraction(11, 2), Fraction(8),
    ),
    "M6": ISOMetricThreadSpec(
        "M6", Fraction(6), Fraction(1), Fraction(5),
        Fraction(32, 5), Fraction(33, 5), Fraction(10),
    ),
    "M8": ISOMetricThreadSpec(
        "M8", Fraction(8), Fraction(5, 4), Fraction(34, 5),
        Fraction(42, 5), Fraction(9), Fraction(13),
    ),
    "M10": ISOMetricThreadSpec(
        "M10", Fraction(10), Fraction(3, 2), Fraction(17, 2),
        Fraction(21, 2), Fraction(11), Fraction(16),
    ),
    "M12": ISOMetricThreadSpec(
        "M12", Fraction(12), Fraction(7, 4), Fraction(51, 5),
        Fraction(13), Fraction(27, 2), Fraction(18),
    ),
    "M16": ISOMetricThreadSpec(
        "M16", Fraction(16), Fraction(2), Fraction(14),
        Fraction(17), Fraction(35, 2), Fraction(24),
    ),
    "M20": ISOMetricThreadSpec(
        "M20", Fraction(20), Fraction(5, 2), Fraction(35, 2),
        Fraction(21), Fraction(22), Fraction(30),
    ),
}


LUMBER_DIMENSIONS: dict[str, LumberSpec] = {
    "1x4": LumberSpec("1x4", Fraction(3, 4), Fraction(7, 2)),
    "1x6": LumberSpec("1x6", Fraction(3, 4), Fraction(11, 2)),
    "2x4": LumberSpec("2x4", Fraction(3, 2), Fraction(7, 2)),
    "2x6": LumberSpec("2x6", Fraction(3, 2), Fraction(11, 2)),
    "2x8": LumberSpec("2x8", Fraction(3, 2), Fraction(29, 4)),
    "2x10": LumberSpec("2x10", Fraction(3, 2), Fraction(37, 4)),
    "2x12": LumberSpec("2x12", Fraction(3, 2), Fraction(45, 4)),
    "4x4": LumberSpec("4x4", Fraction(7, 2), Fraction(7, 2)),
    "4x6": LumberSpec("4x6", Fraction(7, 2), Fraction(11, 2)),
    "6x6": LumberSpec("6x6", Fraction(11, 2), Fraction(11, 2)),
}


ISO_FIT_CLASSES: tuple[ISOFitClassSpec, ...] = (
    ISOFitClassSpec("H7/f7", "Clearance", "Close Running Fit", "Precision shafts & bearings"),
    ISOFitClassSpec("H7/g6", "Clearance", "Sliding Fit", "Spigots, guide pins, tool slides"),
    ISOFitClassSpec("H7/h6", "Clearance", "Locational Clearance", "Snug dowel & jig alignment"),
    ISOFitClassSpec("H7/k6", "Transition", "Locational Transition", "Keyed hubs & pulleys"),
    ISOFitClassSpec("H7/p6", "Interference", "Locational Press Fit", "Permanent bronze bushings"),
)


REULEAUX_PAIRS: tuple[ReuleauxPairSpec, ...] = (
    ReuleauxPairSpec("R", "Revolute (Turning)", 1, "Pure rotation about 1 axis", "Door hinge"),
    ReuleauxPairSpec(
        "P", "Prismatic (Sliding)", 1, "Pure translation along 1 axis", "Drawer slide"
    ),
    ReuleauxPairSpec("H", "Helical (Screw)", 1, "Coupled rotation & pitch advance", "Bench vise"),
    ReuleauxPairSpec(
        "C", "Cylindrical", 2, "Independent rotation & axial slide", "Drill press quill"
    ),
    ReuleauxPairSpec(
        "S", "Spherical (Ball)", 3, "3-axis rotation around fixed center", "Ball joint"
    ),
    ReuleauxPairSpec(
        "E", "Planar (Flat)", 3, "2 translations + 1 rotation on plane", "Surface plate"
    ),
)


HABITAT_SCALE_OF_PERMANENCE: tuple[HabitatLayerSpec, ...] = (
    HabitatLayerSpec(1, "Climate", "Centuries–Millennia", "Site", "Design with sun, wind, frost"),
    HabitatLayerSpec(2, "Landform", "Geologic", "Site", "Read ridges, valleys, and keypoints"),
    HabitatLayerSpec(
        3, "Water", "Generations", "Site / Vessels", "Slow, spread, sink along contour"
    ),
    HabitatLayerSpec(
        4, "Access / Roads", "Decades–Centuries", "Site", "Place on ridges & contours"
    ),
    HabitatLayerSpec(
        5, "Trees & Forests", "Decades", "Skin / Lungs", "Windbreaks, canopy & timber"
    ),
    HabitatLayerSpec(6, "Buildings", "50–200 Years", "Structure / Skin", "Anchor to water & sun"),
    HabitatLayerSpec(7, "Subdivisions / Fences", "Years–Decades", "Space Plan", "Paddocks & beds"),
    HabitatLayerSpec(8, "Soil", "Seasonal–Annual", "Stuff / Metabolism", "Build living humus fast"),
)


PERMACULTURE_ZONES: tuple[PermacultureZoneSpec, ...] = (
    PermacultureZoneSpec(
        0, "Home & Workshop", "Continuous", "Dwelling, studio, passive solar core"
    ),
    PermacultureZoneSpec(
        1, "Kitchen Garden & Greenhouse", "Daily", "Herbs, propagate benches, compost"
    ),
    PermacultureZoneSpec(
        2, "Food Forest & Small Livestock", "Frequent", "Berries, poultry, mulch beds"
    ),
    PermacultureZoneSpec(3, "Main Crop & Orchard", "Seasonal", "Nut/fruit trees, grazing, storage"),
    PermacultureZoneSpec(
        4, "Semi-Wild Timber & Forage", "Occasional", "Coppice woodlot, mushrooms"
    ),
    PermacultureZoneSpec(5, "Wilderness Sanctuary", "Observe Only", "Native ecology & seed bank"),
)


def inches_to_mm(inches: Fraction) -> Fraction:
    """Convert an exact fractional inch measure to exact millimeters (``1 in = 25.4 mm``).

    Args:
        inches: Length in inches as an exact :class:`fractions.Fraction`.

    Returns:
        Exact length in millimeters.
    """
    return inches * MM_PER_INCH


def nearest_preferred(value: float, series: str = "R10") -> float:
    """Snap a positive dimension to the nearest ISO 3 Renard preferred number across decades.

    Args:
        value: Positive target measurement (e.g. ``17.3``).
        series: Renard series key (``"R5"``, ``"R10"``, or ``"R20"``).

    Returns:
        Nearest preferred value scaled to the matching decade.

    Raises:
        ValueError: If ``value <= 0`` or ``series`` is unknown.
    """
    if value <= 0:
        raise ValueError(f"value must be positive, got {value}")
    if series not in RENARD_SERIES:
        raise ValueError(f"Unknown Renard series {series!r}; choose from R5, R10, R20")
    scale = 1.0
    normalized = float(value)
    while normalized >= 10.0:
        normalized /= 10.0
        scale *= 10.0
    while normalized < 1.0:
        normalized *= 10.0
        scale /= 10.0
    candidates = [float(item) for item in RENARD_SERIES[series]]
    best = min(candidates, key=lambda c: abs(c - normalized))
    return round(best * scale, 6)


def render_fabrication_orders_svg() -> str:
    """Render a standalone theme-safe SVG of Renard series, lumber sections, and Habitat zones.

    Returns:
        XML-valid SVG document string.
    """
    width = 960
    height = 500
    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        'aria-label="Fabrication and Habitat Orders: Renard R10, Lumber, and Permaculture Zones">',
        "  <style>",
        "    .svg-bg { fill: #f8f6f1; }",
        "    .panel { fill: #efeae0; stroke: #2e6f40; stroke-width: 1.3; rx: 8; }",
        "    .bar { fill: #2b5b84; stroke: #1d2430; stroke-width: 1.1; }",
        "    .nom { fill: none; stroke: #8b3a3a; stroke-width: 1.2; stroke-dasharray: 4 3; }",
        "    .act { fill: #cbbca6; stroke: #1d2430; stroke-width: 1.4; }",
        "    .zone { fill: #2e6f40; fill-opacity: 0.14; stroke: #2e6f40; stroke-width: 1.3; }",
        "    .title { font-family: Georgia, serif; fill: #1d2430; font-size: 18px; "
        "font-weight: bold; }",
        "    .head { font-family: Georgia, serif; fill: #1d2430; font-size: 13.5px; "
        "font-weight: bold; }",
        "    .txt { font-family: monospace; fill: #1d2430; font-size: 10.5px; }",
        "    .sub { font-family: monospace; fill: #4a5568; font-size: 10px; }",
        "    @media (prefers-color-scheme: dark) {",
        "      .svg-bg { fill: #12151c; }",
        "      .panel { fill: #1a1f2b; stroke: #58b874; }",
        "      .bar { fill: #63a4ff; stroke: #f0eadc; }",
        "      .nom { stroke: #e58888; }",
        "      .act { fill: #3b352c; stroke: #f0eadc; }",
        "      .zone { fill: #58b874; fill-opacity: 0.16; stroke: #58b874; }",
        "      .title, .head, .txt { fill: #f0eadc; }",
        "      .sub { fill: #a7b3c6; }",
        "    }",
        "  </style>",
        f'  <rect class="svg-bg" x="0" y="0" width="{width}" height="{height}"/>',
        '  <text class="title" x="480" y="34" text-anchor="middle">'
        "phi-WORKS — Fabrication, Dimensional &amp; Ecological Habitat Orders</text>",
        '  <text class="sub" x="480" y="54" text-anchor="middle">'
        "Renard ISO 3 Preferred Numbers · NIST PS 20 Dressed Lumber · "
        "Yeomans Scale of Permanence &amp; Zones 0–5</text>",
        # Panel 1: Renard R10 Geometric Scale
        '  <g id="renard-r10">',
        '    <rect class="panel" x="28" y="76" width="286" height="394"/>',
        '    <text class="head" x="171" y="104" text-anchor="middle">'
        "1. Renard R10 Preferred Numbers</text>",
        '    <text class="sub" x="171" y="122" text-anchor="middle">'
        "ISO 3 Geometric Decade (×10^(1/10) ≈ 1.259)</text>",
    ]
    for idx, val in enumerate(RENARD_SERIES["R10"]):
        y = 142 + idx * 27
        bar_w = float(val) * 19.5
        lines.append(f'    <text class="txt" x="44" y="{y + 13}">{float(val):4.2f}</text>')
        lines.append(
            f'    <rect class="bar" x="88" y="{y}" width="{bar_w:.1f}" height="16" rx="2"/>'
        )
    lines.append(
        '    <text class="sub" x="171" y="454" text-anchor="middle">'
        "Unifies stock, drills, tolerances &amp; fasteners</text>"
    )
    lines.append("  </g>")

    # Panel 2: Dressed Lumber Nominal vs Actual
    lines.extend(
        [
            '  <g id="lumber-ps20">',
            '    <rect class="panel" x="337" y="76" width="286" height="394"/>',
            '    <text class="head" x="480" y="104" text-anchor="middle">'
            "2. Lumber Nominal vs. Actual</text>",
            '    <text class="sub" x="480" y="122" text-anchor="middle">'
            "NIST PS 20 Exact Dressed Sections (in / mm)</text>",
        ]
    )
    lumber_samples = [("2x4", 2, 4, 154), ("2x6", 2, 6, 252), ("4x4", 4, 4, 354)]
    px_per_in = 22.0
    for key, nom_t, nom_w, y0 in lumber_samples:
        spec = LUMBER_DIMENSIONS[key]
        x0 = 368.0
        lines.append(
            f'    <rect class="nom" x="{x0:.1f}" y="{y0}" '
            f'width="{nom_w * px_per_in:.1f}" height="{nom_t * px_per_in:.1f}"/>'
        )
        lines.append(
            f'    <rect class="act" x="{x0:.1f}" y="{y0}" '
            f'width="{float(spec.actual_width_in) * px_per_in:.1f}" '
            f'height="{float(spec.actual_thickness_in) * px_per_in:.1f}"/>'
        )
        lines.append(
            f'    <text class="txt" x="{x0 + nom_w * px_per_in + 12:.1f}" y="{y0 + 18}">'
            f"{escape(key)}: {spec.actual_thickness_in}&quot; × {spec.actual_width_in}&quot;</text>"
        )
        lines.append(
            f'    <text class="sub" x="{x0 + nom_w * px_per_in + 12:.1f}" y="{y0 + 34}">'
            f"{float(spec.actual_thickness_mm):.1f} × "
            f"{float(spec.actual_width_mm):.1f} mm</text>"
        )
    lines.append(
        '    <text class="sub" x="480" y="454" text-anchor="middle">'
        "Dashed = Nominal · Solid = Exact FreeCAD/BIM</text>"
    )
    lines.append("  </g>")

    # Panel 3: Permaculture Zones 0-5 & Yeomans Scale
    lines.extend(
        [
            '  <g id="habitat-zones">',
            '    <rect class="panel" x="646" y="76" width="286" height="394"/>',
            '    <text class="head" x="789" y="104" text-anchor="middle">'
            "3. Habitat Zones 0–5 &amp; Keyline</text>",
            '    <text class="sub" x="789" y="122" text-anchor="middle">'
            "Mollison Zones ↔ Yeomans Scale of Permanence</text>",
        ]
    )
    cx = 789.0
    cy = 274.0
    for zone_num in range(5, -1, -1):
        radius = 22.0 + zone_num * 21.0
        lines.append(f'    <circle class="zone" cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}"/>')
        label_y = cy - radius + 13.0 if zone_num > 0 else cy + 4.0
        lines.append(
            f'    <text class="txt" x="{cx:.1f}" y="{label_y:.1f}" '
            f'text-anchor="middle">Z{zone_num}</text>'
        )
    lines.extend(
        [
            '    <text class="sub" x="789" y="424" text-anchor="middle">'
            "1.Climate → 2.Landform → 3.Water → 4.Access</text>",
            '    <text class="sub" x="789" y="442" text-anchor="middle">'
            "5.Trees → 6.Buildings → 7.Fences → 8.Soil</text>",
            "  </g>",
            "</svg>",
        ]
    )
    return "\n".join(lines) + "\n"
