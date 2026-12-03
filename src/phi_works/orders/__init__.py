"""Classic fabrication, joinery, tolerance, kinematic, and ecological habitat orders."""

from __future__ import annotations

from .catalog import (
    DEFAULT_SHELF_PATH,
    DrawingPlateSpec,
    ImprintMeta,
    OrderWork,
    PillarSpec,
    ShelfCatalog,
    load_shelf,
)
from .harvester import MirrorRecord, harvest_work, load_provenance, plan_harvest
from .parametric import (
    HABITAT_SCALE_OF_PERMANENCE,
    ISO_FIT_CLASSES,
    ISO_METRIC_THREADS,
    LUMBER_DIMENSIONS,
    PERMACULTURE_ZONES,
    RENARD_SERIES,
    REULEAUX_PAIRS,
    HabitatLayerSpec,
    ISOFitClassSpec,
    ISOMetricThreadSpec,
    LumberSpec,
    PermacultureZoneSpec,
    ReuleauxPairSpec,
    inches_to_mm,
    nearest_preferred,
    render_fabrication_orders_svg,
)

__version__ = "0.1.0"

__all__ = [
    "DEFAULT_SHELF_PATH",
    "HABITAT_SCALE_OF_PERMANENCE",
    "ISO_FIT_CLASSES",
    "ISO_METRIC_THREADS",
    "LUMBER_DIMENSIONS",
    "PERMACULTURE_ZONES",
    "RENARD_SERIES",
    "REULEAUX_PAIRS",
    "DrawingPlateSpec",
    "HabitatLayerSpec",
    "ISOFitClassSpec",
    "ISOMetricThreadSpec",
    "ImprintMeta",
    "LumberSpec",
    "MirrorRecord",
    "OrderWork",
    "PermacultureZoneSpec",
    "PillarSpec",
    "ReuleauxPairSpec",
    "ShelfCatalog",
    "__version__",
    "harvest_work",
    "inches_to_mm",
    "load_provenance",
    "load_shelf",
    "nearest_preferred",
    "plan_harvest",
    "render_fabrication_orders_svg",
]
