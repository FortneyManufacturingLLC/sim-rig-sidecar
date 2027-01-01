# SPDX-License-Identifier: GPL-3.0-only
"""Fit, clearance, rack and mass checks for the Sim-Rig-Sidecar (concept v0.2)."""
from __future__ import annotations

import pytest

from sim_rig_sidecar.fit import (
    FitCheck,
    FitReport,
    check_sidecar,
    estimate_mass_kg,
    sidecar_boxes_world,
    slide_rail_bearing_mm,
    slide_rail_bolt_overlap_mm,
)
from sim_rig_sidecar.params import (
    RIG_LEFT_FLOOR_X_MM,
    RIG_MONITOR_ARM_Z_MM,
    SIDECAR,
    SidecarSpec,
)

SPEC_CHECKS = [
    "long_rails",
    "end_frames",
    "rack_19inch",
    "monitor_arm_clearance",
    "rig_gap",
    "pc_inside_at_top",
    "torrent_orientation",
    "pc_slides_out_front",
    "pc_slide_rails",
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
    assert dims["sidecar_frame"] == pytest.approx([660.4, 1381.76, 685.8])
    assert dims["sidecar_with_plexi"] == pytest.approx([666.4, 1384.76, 685.8])
    assert dims["sidecar_with_torrent"] == pytest.approx([666.4, 1384.76, 685.8])
    assert dims["world_min"] == pytest.approx([-734.4, 148.24, 0.0])
    assert dims["world_max"] == pytest.approx([-68.0, 1533.0, 685.8])
    assert dims["torrent_world"][0] == pytest.approx([-666.2, 909.8, 405.7])
    assert dims["torrent_world"][1] == pytest.approx([-136.2, 1453.8, 647.7])
    assert dims["pc_top_z"] == pytest.approx([647.7])
    assert dims["pc_top_below_frame_top"] == pytest.approx([38.1])
    assert dims["front_opening"] == pytest.approx([584.2, 609.6])
    assert dims["front_side_clearance"] == pytest.approx([27.1])
    assert dims["rack_to_pc_gap"] == pytest.approx([75.76])
    assert dims["clearance_to_arm"] == pytest.approx([372.3])  # 1020 - PC top 647.7
    assert dims["clearance_to_monitor_hardware"] == pytest.approx([264.2])  # 950 - frame top 685.8
    assert dims["gap_to_rig"] == pytest.approx([25.0])
    assert report["cut_list"] == {
        "1229.36": 4,
        "660.4": 6,
        "609.6": 4,
        "533.4": 4,
        "584.2": 2,
    }
    rack = report["rack"]
    assert rack["units"] == 12
    assert rack["hole_columns_mm"] == pytest.approx(465.1248)
    assert rack["u_space_mm"] == pytest.approx(533.4)
    assert rack["depth_mm"] == pytest.approx(609.6)
    assert rack["post_x_centres_mm"] == pytest.approx([97.638, 562.762])
    assert rack["post_section_mm"] == [38.1, 76.2]
    assert rack["flat_rail_height_mm"] == pytest.approx(38.1)
    assert rack["clear_between_posts_mm"] == pytest.approx(427.025)
    assert rack["z_bottom_u_mm"] == pytest.approx([38.1, 571.5])
    assert rack["rack_y_mm"] == pytest.approx([76.2, 685.8])
    assert rack["back_opening_mm"] == pytest.approx([584.2, 609.6])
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
    assert len(boxes) == 26
    names = [b[0] for b in boxes]
    assert names.count("long-rail-top-left") == 1
    assert sum(n.startswith("end-") and "horizontal" in n for n in names) == 4
    assert sum(n.startswith("end-") and "vertical" in n for n in names) == 4
    assert sum(n.startswith("rack-post-") for n in names) == 4
    assert sum(n.startswith("rack-top-rail-") for n in names) == 2
    assert sum(n.startswith("rack-bottom-rail-") for n in names) == 2
    assert sum(n.startswith("slide-rail-") for n in names) == 2
    assert "torrent" in names and "plexi-front-lower" in names
    for _, lo, hi in boxes:
        assert hi[2] <= 685.8 + 1e-6


def test_slide_rail_helpers():
    assert slide_rail_bearing_mm(SIDECAR) == pytest.approx((23.7, 23.7))
    assert slide_rail_bolt_overlap_mm(SIDECAR) == pytest.approx(1360.0 - 1305.56)


def test_rules_fail_when_violated():
    tight = check_sidecar(SidecarSpec(gap_to_rig_mm=5.0))
    assert {c.name for c in tight.errors} == {"rig_gap"}

    narrow = check_sidecar(SidecarSpec(width_mm=24.0 * 25.4))
    assert {"end_frames", "pc_slides_out_front"} <= {c.name for c in narrow.errors}

    short_rail = check_sidecar(SidecarSpec(long_rail_mm=1200.0))
    assert "long_rails" in {c.name for c in short_rail.errors}

    low_pc = check_sidecar(SidecarSpec(pc_top_below_top_mm=20.0))
    assert {c.name for c in low_pc.errors} == {"pc_inside_at_top", "pc_slides_out_front"}

    short_rack = check_sidecar(SidecarSpec(rack_units=6))
    assert {"end_frames", "rack_19inch"} <= {c.name for c in short_rack.errors}

    stub_rails = check_sidecar(SidecarSpec(slide_rail_len_mm=400.0))
    assert {c.name for c in stub_rails.errors} == {"pc_slide_rails"}

    tall_front = check_sidecar(SidecarSpec(plexi_front_z_mm=(40.0, 500.0)))
    assert {c.name for c in tall_front.errors} == {"pc_slides_out_front", "plexi_mounting"}


def test_spec_validation_raises():
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(long_rail_mm=-1.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(width_mm=50.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(rack_units=0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(slide_rail_thickness_mm=0.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(plexi_mm=0.0))


def test_mass_estimate_breakdown():
    mass = estimate_mass_kg(SIDECAR)
    assert set(mass) == {
        "extrusions_kg",
        "plexi_kg",
        "slide_rails_kg",
        "torrent_kg",
        "sidecar_kg",
        "total_kg",
    }
    assert mass["extrusions_kg"] == pytest.approx(74.96, abs=0.4)  # 14.62 m at ~5.13 kg/m
    assert mass["plexi_kg"] == pytest.approx(6.97, abs=0.2)
    assert mass["slide_rails_kg"] == pytest.approx(1.05, abs=0.05)
    assert mass["torrent_kg"] == pytest.approx(11.1)
    assert mass["sidecar_kg"] == pytest.approx(
        mass["extrusions_kg"] + mass["plexi_kg"] + mass["slide_rails_kg"], abs=0.03
    )
    assert mass["total_kg"] == pytest.approx(mass["sidecar_kg"] + mass["torrent_kg"], abs=0.03)
    assert mass["total_kg"] == pytest.approx(94.1, abs=0.5)
