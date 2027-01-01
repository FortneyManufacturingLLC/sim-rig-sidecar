# SPDX-License-Identifier: GPL-3.0-only
"""Fit, clearance, motion-envelope, rack and mass checks for the Sim-Rig-Sidecar (concept v0.4)."""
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
    RIG_CHASSIS_LEFT_X_MM,
    RIG_FLOOR_Z_MM,
    RIG_FRONT_Y_MM,
    RIG_MONITOR_ARM_Z_MM,
    RIG_STATIC_PLATFORM_LEFT_X_MM,
    RIG_SWEPT_LEFT_X_MM,
    SIDECAR,
    SidecarSpec,
)

SPEC_CHECKS = [
    "long_rails",
    "end_frames",
    "rack_19inch",
    "rack_rails",
    "monitor_clearance",
    "rig_motion_clearance",
    "pc_inside_at_top",
    "torrent_orientation",
    "pc_slides_out_front",
    "pc_slide_rails",
    "plexi_mounting",
    "junctions_disjoint",
]


def _errors(spec: SidecarSpec) -> set[str]:
    return {c.name for c in check_sidecar(spec).errors}


def test_spec_checks_all_pass():
    report = check_sidecar(SIDECAR)
    assert isinstance(report, FitReport)
    assert report.ok, [f"{c.name}: {c.detail}" for c in report.errors]
    assert [c.name for c in report.checks] == SPEC_CHECKS
    assert all(isinstance(c, FitCheck) and c.detail for c in report.checks)


def test_report_numbers():
    report = check_sidecar(SIDECAR).to_dict()
    dims = report["dimensions_mm"]
    assert dims["sidecar_frame"] == pytest.approx([596.9, 1381.76, 685.8])
    assert dims["sidecar_with_plexi"] == pytest.approx([602.9, 1384.76, 685.8])
    assert dims["sidecar_with_torrent"] == pytest.approx([602.9, 1384.76, 685.8])
    assert dims["world_min"] == pytest.approx([-938.4, 148.24, -220.0])
    assert dims["world_max"] == pytest.approx([-335.5, 1533.0, 465.8])
    assert dims["torrent_world"][0] == pytest.approx([-893.95, 986.0, 185.7])
    assert dims["torrent_world"][1] == pytest.approx([-379.95, 1530.0, 427.7])
    assert dims["pc_top_z"] == pytest.approx([647.7])
    assert dims["pc_top_below_frame_top"] == pytest.approx([38.1])
    assert dims["pc_across"] == pytest.approx([514.0])  # feet removed
    assert dims["front_opening"] == pytest.approx([520.7, 609.6])
    assert dims["front_side_clearance"] == pytest.approx([3.35])
    assert dims["rack_to_pc_gap"] == pytest.approx([0.0])  # rack bay flush against the PC
    assert dims["rack_clear_opening"] == pytest.approx([450.0])
    assert dims["rack_rail_beam_overlap"] == pytest.approx([15.45], abs=1e-6)
    assert dims["rig_swept_left_x"] == pytest.approx([-325.5])
    assert dims["rig_motion_clearance"] == pytest.approx([10.0])
    assert dims["static_clearance_to_platform"] == pytest.approx([75.5])
    assert dims["static_clearance_to_chassis"] == pytest.approx([295.5])
    assert dims["clearance_to_arm"] == pytest.approx([554.2])  # 1020 - 465.8
    assert dims["clearance_to_monitor_hardware"] == pytest.approx([411.8])  # 877.6 - 465.8
    assert report["cut_list"] == {"1229.36": 4, "596.9": 4, "609.6": 4}
    rack = report["rack"]
    assert rack["units"] == 12
    assert rack["hole_columns_mm"] == pytest.approx(465.1248)
    assert rack["u_space_mm"] == pytest.approx(533.4)
    assert rack["depth_mm"] == pytest.approx(761.56)  # 30.0 in, back end frame to PC
    assert rack["hole_columns_x_mm"] == pytest.approx([65.8876, 531.0124])
    assert rack["depth_mm_z"] == pytest.approx([76.2, 609.6])
    assert rack["rack_y_mm"] == pytest.approx([76.2, 837.76])
    assert rack["clear_opening_mm"] == pytest.approx(450.0)
    assert rack["rail_size_mm"] == pytest.approx(50.8)
    assert rack["rail_thickness_mm"] == pytest.approx(3.175)
    assert rack["rail_length_mm"] == pytest.approx(533.4)
    assert rack["rail_holes"] == 36
    assert rack["rail_hole_mm"] == pytest.approx(9.5)
    assert rack["rail_hole_x_from_bend_mm"] == pytest.approx(43.2376)
    assert rack["rail_beam_overlap_mm"] == pytest.approx(15.45, abs=1e-6)
    assert rack["back_opening_mm"] == pytest.approx([520.7, 609.6])
    assert report["mass_estimate_kg"]["torrent_kg"] == pytest.approx(11.1)


def test_rig_clearance_checks_pass_against_the_real_sim_rig(rig_bodies):
    report = check_sidecar(SIDECAR, rig_bodies=rig_bodies)
    assert report.ok, [f"{c.name}: {c.detail}" for c in report.errors]
    assert [c.name for c in report.checks] == SPEC_CHECKS + [
        "rig_reference",
        "rig_no_overlap",
        "rig_motion_swept",
    ]
    ref = report.checks[-3]
    swept = report.checks[-1]
    assert "sim-rig bodies: 143 solids (rig 101, upper 17, static 22, horizontal 3)" in ref.detail
    assert "left monitor arm X -580.73..-142.32 Z 1020..1100" in ref.detail
    assert "room floor Z = -220" in ref.detail
    assert len(rig_bodies) == 143
    # swept envelope: leftmost reach -325.25 mm (vertex check) vs reference -325.5 mm
    assert "leftmost reach X = -325." in swept.detail
    assert "rs-vertical-actuator-front-left" in swept.detail
    assert "swept clearance 10." in swept.detail
    assert RIG_FLOOR_Z_MM == pytest.approx(-220.0)
    assert RIG_SWEPT_LEFT_X_MM == pytest.approx(-325.5)
    assert RIG_STATIC_PLATFORM_LEFT_X_MM == pytest.approx(-260.0)
    assert RIG_CHASSIS_LEFT_X_MM == pytest.approx(-40.0)
    assert RIG_FRONT_Y_MM == pytest.approx(1530.0)
    assert RIG_MONITOR_ARM_Z_MM[0] == pytest.approx(1020.0)


def test_layout_boxes_cover_every_part():
    boxes = sidecar_boxes_world(SIDECAR)
    names = [b[0] for b in boxes]
    assert names.count("long-rail-top-left") == 1
    assert sum(n.startswith("long-rail-") for n in names) == 4
    assert sum(n.startswith("end-") and "horizontal" in n for n in names) == 4
    assert sum(n.startswith("end-") and "vertical" in n for n in names) == 4
    assert sum(n.startswith("rack-rail-") for n in names) == 4
    assert not any("rack-post" in n or "rack-top-rail" in n or "rack-bottom-rail" in n for n in names)
    assert sum(n.startswith("slide-rail-") for n in names) == 2
    assert "torrent" in names and "plexi-front-lower" in names
    assert len(boxes) == 22  # 12 frame + 4 rack rails + 3 plexi + 2 slide rails + PC
    for name, lo, hi in boxes:
        assert hi[2] <= 465.8 + 1e-6
        assert lo[2] >= -220.0 - 1e-6


def test_rack_rail_boxes_are_flush_and_disjoint():
    boxes = {b[0]: (b[1], b[2]) for b in sidecar_boxes_world(SIDECAR)}
    oy, oz = SIDECAR.world_origin_mm[1:]
    back_left = boxes["rack-rail-back-left"]
    assert back_left[0][0] == pytest.approx(-935.4 + 22.65)  # 15.45 mm onto the left long beam
    assert back_left[1][0] == pytest.approx(-935.4 + 73.45)  # 450 mm opening inboard edge
    assert back_left[0][1] == pytest.approx(oy + 76.2)  # flush with back end-frame inner face
    assert back_left[1][1] == pytest.approx(oy + 76.2 + 50.8)
    back_right = boxes["rack-rail-back-right"]
    assert back_right[0][0] == pytest.approx(-935.4 + 523.45)
    assert back_right[1][0] == pytest.approx(-935.4 + 574.25)
    pc_left = boxes["rack-rail-pc-left"]
    assert pc_left[1][1] == pytest.approx(oy + 837.76)  # flush with the PC inner face
    assert pc_left[0][1] == pytest.approx(oy + 837.76 - 50.8)
    for name in ("rack-rail-back-left", "rack-rail-back-right", "rack-rail-pc-left", "rack-rail-pc-right"):
        lo, hi = boxes[name]
        assert lo[2] == pytest.approx(oz + 76.2)
        assert hi[2] == pytest.approx(oz + 609.6)


def test_slide_rail_helpers():
    assert slide_rail_bearing_mm(SIDECAR) == pytest.approx((47.45, 47.45))
    assert slide_rail_bolt_overlap_mm(SIDECAR) == pytest.approx(1381.76 - 1305.56)  # 76.2 mm


def test_rules_fail_when_violated():
    assert _errors(SidecarSpec(rig_motion_clearance_mm=2.0)) == {"rig_motion_clearance"}

    narrow = _errors(SidecarSpec(width_mm=22.5 * 25.4))
    assert {"end_frames", "pc_inside_at_top", "pc_slides_out_front"} <= narrow

    feet = _errors(SidecarSpec(pc_feet_installed=True))
    assert {"pc_inside_at_top", "pc_slides_out_front"} <= feet

    short_rail = _errors(SidecarSpec(long_rail_mm=1200.0))
    assert "long_rails" in short_rail

    low_pc = _errors(SidecarSpec(pc_top_below_top_mm=20.0))
    assert {"pc_inside_at_top", "pc_slides_out_front"} <= low_pc

    not_flush = _errors(SidecarSpec(pc_rear_flush=False))
    assert {"pc_inside_at_top", "pc_slide_rails", "rack_19inch", "rack_rails"} <= not_flush

    short_rack = _errors(SidecarSpec(rack_units=6))
    assert {"end_frames", "rack_19inch", "rack_rails"} <= short_rack

    stub_rails = _errors(SidecarSpec(slide_rail_len_mm=400.0))
    assert stub_rails == {"pc_slide_rails"}

    tall_front = _errors(SidecarSpec(plexi_front_z_mm=(40.0, 500.0)))
    assert tall_front == {"pc_slides_out_front", "plexi_mounting"}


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
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(rack_rail_size_mm=2.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(rack_clear_opening_mm=500.0))


def test_mass_estimate_breakdown():
    mass = estimate_mass_kg(SIDECAR)
    assert set(mass) == {
        "extrusions_kg",
        "rack_rails_kg",
        "plexi_kg",
        "slide_rails_kg",
        "torrent_kg",
        "sidecar_kg",
        "total_kg",
    }
    assert mass["extrusions_kg"] == pytest.approx(49.96, abs=0.3)  # 9.743 m at ~5.13 kg/m
    assert mass["rack_rails_kg"] == pytest.approx(1.69, abs=0.05)  # 4 x 2x2x1/8 angle, 533.4 mm
    assert mass["plexi_kg"] == pytest.approx(6.89, abs=0.2)
    assert mass["slide_rails_kg"] == pytest.approx(0.92, abs=0.05)
    assert mass["torrent_kg"] == pytest.approx(11.1)
    assert mass["sidecar_kg"] == pytest.approx(
        mass["extrusions_kg"] + mass["rack_rails_kg"] + mass["plexi_kg"] + mass["slide_rails_kg"], abs=0.03
    )
    assert mass["total_kg"] == pytest.approx(mass["sidecar_kg"] + mass["torrent_kg"], abs=0.03)
    assert mass["total_kg"] == pytest.approx(70.55, abs=0.5)
