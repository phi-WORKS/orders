"""Unit tests for phi_works.orders craft shelf, Renard series, threads, lumber, and habitat."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from fractions import Fraction

import pytest

from phi_works.orders import (
    HABITAT_SCALE_OF_PERMANENCE,
    ISO_FIT_CLASSES,
    ISO_METRIC_THREADS,
    LUMBER_DIMENSIONS,
    PERMACULTURE_ZONES,
    REULEAUX_PAIRS,
    inches_to_mm,
    load_shelf,
    nearest_preferred,
    plan_harvest,
    render_fabrication_orders_svg,
)
from phi_works.orders.app import run


def test_shelf_loads_and_validates() -> None:
    """Verify resources/shelf.json loads with valid pillars, stages, and harvestable works."""
    shelf = load_shelf()
    summary = shelf.summary()
    assert shelf.imprint.org == "phi-WORKS"
    assert summary["work_count"] >= 16
    assert summary["plate_count"] >= 16
    assert shelf.get("roubo-art-du-menuisier") is not None
    assert shelf.get("reuleaux-kinematics-of-machinery") is not None


def test_threads_lumber_and_renard_exact() -> None:
    """Verify exact rational millimeter conversions, metric threads, and Renard snapping."""
    assert inches_to_mm(Fraction(1, 1)) == Fraction(127, 5)
    two_by_four = LUMBER_DIMENSIONS["2x4"]
    assert two_by_four.actual_thickness_in == Fraction(3, 2)
    assert two_by_four.actual_width_in == Fraction(7, 2)
    assert two_by_four.actual_thickness_mm == Fraction(381, 10)
    assert ISO_METRIC_THREADS["M6"].pitch_mm == Fraction(1, 1)
    assert ISO_METRIC_THREADS["M6"].tap_drill_mm == Fraction(5, 1)
    assert nearest_preferred(17.3, "R10") == 16.0
    assert nearest_preferred(24.0, "R5") == 25.0
    with pytest.raises(ValueError):
        nearest_preferred(-2.0)


def test_fits_kinematics_habitat_svg_and_cli() -> None:
    """Verify ISO fits, Reuleaux 6 pairs, Yeomans/Permaculture tables, valid SVG, and CLI."""
    assert len(ISO_FIT_CLASSES) == 5
    assert len(REULEAUX_PAIRS) == 6
    assert len(HABITAT_SCALE_OF_PERMANENCE) == 8
    assert len(PERMACULTURE_ZONES) == 6
    svg = render_fabrication_orders_svg()
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert 'id="renard-r10"' in svg
    assert 'id="habitat-zones"' in svg
    assert len(plan_harvest()) >= 8
    assert run(["summary", "--json"]) == 0
    assert run(["thread", "M8", "--json"]) == 0
    assert run(["lumber", "2x4", "--json"]) == 0
    assert run(["habitat", "--json"]) == 0
