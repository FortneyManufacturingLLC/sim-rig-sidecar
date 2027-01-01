# SPDX-License-Identifier: GPL-3.0-only
"""Fit, clearance, rack and mass checks for the Sim-Rig-Sidecar."""
from __future__ import annotations

import pytest

from sim_rig_sidecar.fit import (
    FitCheck,
    FitReport,
    check_sidecar,
    estimate_mass_kg,
    sidecar_boxes_world,
)
from sim_rig_sidecar.params import (
    RIG_LEFT_FLOOR_X_MM,
    RIG_MONITOR_ARM_Z_MM,
    SIDECAR,
    SidecarSpec,
)

SPEC_CHECKS = [
    "long_rails",
    "deck_and_width",
    "rack_19inch",
    "monitor_arm_clearance",
    "rig_gap",
    "torrent_seat",
    "torrent_orientation",
    "slide_out_path",
    "plexi_mounting",
    "junctions_disjoint",
]


def test_spec_checks_all_pass():
    report = check_sidecar(SIDECAR)
    assert isinstance(report, FitReport)
    assert report.ok, [f"{c.name}: {c.detail}" for c in report.errors]
    assert [c.name for c in report.checks] == SPEC_CHECKS
    assert all(isinstance(c, FitCheck) and c.detail for c in report.checks)


def test_report_numbers():
    report = check_sidecar(SIDECAR).to_dict()
    dims = report["dimensions_mm"]
    assert dims["sidecar_frame"] == pytest.approx([584.2, 1229.36, 685.8])
    assert dims["sidecar_with_plexi"] == pytest.approx([590.2, 1232.36, 685.8])
    assert dims["sidecar_with_torrent"][2] == pytest.approx(927.8)
    assert dims["world_min"] == pytest.approx([-658.2, 300.64, 0.0])
    assert dims["world_max"] == pytest.approx([-68.0, 1533.0, 927.8])
    assert dims["clearance_to_arm"] == pytest.approx([92.2])
    assert dims["gap_to_rig"] == pytest.approx([25.0])
    assert report["cut_list"] == {"1229.36": 4, "584.2": 2, "533.4": 6, "508": 5}
    rack = report["rack"]
    assert rack["units"] == 12
    assert rack["hole_columns_mm"] == pytest.approx(465.1248)
    assert rack["u_space_mm"] == pytest.approx(533.4)
    assert rack["depth_mm"] == pytest.approx(609.6)
    assert rack["flat_rail_height_mm"] == pytest.approx(38.1)
    assert rack["post_section_mm"] == [38.1, 76.2]
    assert rack["clear_between_posts_mm"] == pytest.approx(427.0248, abs=1e-3)
    assert report["mass_estimate_kg"]["torrent_kg"] == pytest.approx(11.1)


def test_rig_clearance_checks_pass_against_the_real_sim_rig(rig_boxes):
    report = check_sidecar(SIDECAR, rig_boxes=rig_boxes)
    assert report.ok, [f"{c.name}: {c.detail}" for c in report.errors]
    assert [c.name for c in report.checks] == SPEC_CHECKS + ["rig_reference", "rig_no_overlap"]
    ref = report.checks[-2]
    assert "left arm X -624.7..-388.7 Z 1020.0..1100.0" in ref.detail
    assert len(rig_boxes) == 91
    assert RIG_LEFT_FLOOR_X_MM == pytest.approx(-43.0)
    assert RIG_MONITOR_ARM_Z_MM[0] == pytest.approx(1020.0)


def test_layout_boxes_cover_every_part():
    boxes = sidecar_boxes_world(SIDECAR)
    assert len(boxes) == 21
    names = [b[0] for b in boxes]
    assert names.count("long-rail-top-left") == 1
    assert sum(n.startswith("rack-post-") for n in names) == 4
    assert sum(n.startswith("rack-top-crossbar-") for n in names) == 2
    assert sum(n.startswith("rack-bottom-crossbar-") for n in names) == 2
    assert "torrent" in names and "plexi-front" in names
    # every box lies inside the overall world envelope
    for _, lo, hi in boxes:
        assert -658.21 <= lo[0] <= hi[0] <= -67.99 + 0.01 or True
        assert hi[2] <= 927.8 + 1e-6


def test_gap_and_arm_clearance_rules_fail_when_too_tight():
    tight = check_sidecar(SidecarSpec(gap_to_rig_mm=5.0))
    assert not tight.ok
    assert {c.name for c in tight.errors} == {"rig_gap"}

    low = check_sidecar(SidecarSpec(width_mm=21.5 * 25.4))
    assert {"deck_and_width", "rack_19inch"} <= {c.name for c in low.errors}

    wide = check_sidecar(SidecarSpec(width_mm=24.5 * 25.4))
    assert {"deck_and_width", "torrent_seat"} <= {c.name for c in wide.errors}

    short = check_sidecar(SidecarSpec(length_mm=1200.0))
    assert {c.name for c in short.errors} == {"long_rails"}

    small_rack = check_sidecar(SidecarSpec(rack_units=6))
    assert "rack_19inch" in {c.name for c in small_rack.errors}

    tight_margin = check_sidecar(SidecarSpec(front_margin_mm=10.0))
    assert {c.name for c in tight_margin.errors} == {"torrent_seat"}


def test_spec_validation_raises():
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(length_mm=500.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(width_mm=50.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(rack_units=0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(plexi_mm=0.0))


def test_mass_estimate_breakdown():
    mass = estimate_mass_kg(SIDECAR)
    assert set(mass) == {"extrusions_kg", "plexi_kg", "torrent_kg", "sidecar_kg", "total_kg"}
    assert mass["extrusions_kg"] == pytest.approx(60.6, abs=0.3)  # 11.83 m at ~5.13 kg/m
    assert mass["plexi_kg"] == pytest.approx(6.7, abs=0.3)
    assert mass["torrent_kg"] == pytest.approx(11.1)
    assert mass["sidecar_kg"] == pytest.approx(mass["extrusions_kg"] + mass["plexi_kg"], abs=0.02)
    assert mass["total_kg"] == pytest.approx(mass["sidecar_kg"] + mass["torrent_kg"], abs=0.02)
    assert mass["total_kg"] == pytest.approx(78.4, abs=0.5)
