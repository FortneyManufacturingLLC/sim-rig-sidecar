# SPDX-License-Identifier: GPL-3.0-only
"""Fit, clearance, motion-envelope, rack and mass checks for the Sim-Rig-Sidecar (concept v0.5)."""
from __future__ import annotations

import pytest

from sim_rig_sidecar.fit import (
    FitCheck,
    FitReport,
    check_sidecar,
    estimate_mass_kg,
    shelf_rail_bearing_mm,
    shelf_rail_bolt_overlap_mm,
    sidecar_boxes_world,
    slide_rail_bearing_mm,
    slide_rail_bolt_overlap_mm,
    slide_rail_mid_overlap_mm,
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
    "mid_uprights",
    "rack_19inch",
    "rack_plate",
    "shelf_rails",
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
    assert dims["sidecar_frame"] == pytest.approx([609.6, 1381.76, 685.8])
    assert dims["sidecar_with_plexi"] == pytest.approx([615.6, 1384.76, 685.8])
    assert dims["sidecar_with_torrent"] == pytest.approx([615.6, 1384.76, 685.8])
    assert dims["world_min"] == pytest.approx([-951.1, 145.065, -220.0])
    assert dims["world_max"] == pytest.approx([-335.5, 1533.0, 465.8])
    assert dims["torrent_world"][0] == pytest.approx([-900.3, 986.0, 185.7])
    assert dims["torrent_world"][1] == pytest.approx([-386.3, 1530.0, 427.7])
    assert dims["pc_top_z"] == pytest.approx([647.7])
    assert dims["pc_top_below_frame_top"] == pytest.approx([38.1])
    assert dims["pc_across"] == pytest.approx([514.0])  # feet removed
    assert dims["front_opening"] == pytest.approx([533.4, 609.6])
    assert dims["front_side_clearance"] == pytest.approx([9.7])
    assert dims["rack_to_pc_gap"] == pytest.approx([0.0])  # rack bay flush against the PC
    assert dims["rack_clear_opening"] == pytest.approx([450.0])
    assert dims["rack_opening_width"] == pytest.approx([450.85])
    assert dims["rack_depth"] == pytest.approx([840.935])
    assert dims["rack_frame_depth"] == pytest.approx([761.56])
    assert dims["rack_plate_thickness"] == pytest.approx([3.175])
    assert dims["rack_plate_strip_width"] == pytest.approx([79.375])
    assert dims["rack_plate_strip_height"] == pytest.approx([685.8])
    assert dims["mid_upright_centre_y"] == pytest.approx([690.88])
    assert dims["mid_upright_len"] == pytest.approx([533.4])
    assert dims["rig_swept_left_x"] == pytest.approx([-325.5])
    assert dims["rig_motion_clearance"] == pytest.approx([10.0])
    assert dims["static_clearance_to_platform"] == pytest.approx([75.5])
    assert dims["static_clearance_to_chassis"] == pytest.approx([295.5])
    assert dims["clearance_to_arm"] == pytest.approx([554.2])  # 1020 - 465.8
    assert dims["clearance_to_monitor_hardware"] == pytest.approx([411.8])  # 877.6 - 465.8
    assert report["cut_list"] == {"1229.36": 4, "609.6": 8, "533.4": 2}
    rack = report["rack"]
    assert rack["units"] == 12
    assert rack["hole_columns_mm"] == pytest.approx(465.1248)
    assert rack["u_space_mm"] == pytest.approx(533.4)
    assert rack["depth_mm"] == pytest.approx(840.935)
    assert rack["frame_bay_depth_mm"] == pytest.approx(761.56)
    assert rack["hole_columns_x_mm"] == pytest.approx([72.2376, 537.3624])
    assert rack["depth_mm_z"] == pytest.approx([76.2, 609.6])
    assert rack["rack_y_mm"] == pytest.approx([-3.175, 837.76])
    assert rack["clear_opening_mm"] == pytest.approx(450.85)
    assert rack["opening_mm"] == pytest.approx([450.85, 533.4])
    assert rack["plate_strips"] == 2
    assert rack["plate_strip_mm"] == pytest.approx([79.375, 685.8])
    assert rack["plate_thickness_mm"] == pytest.approx(3.175)
    assert rack["plate_holes"] == 72  # 36 per strip, 3 per U per column
    assert rack["hole_mm"] == pytest.approx(9.5)
    assert rack["plate_bolt_holes"] == 12  # 6 per strip
    assert rack["plate_bolt_hole_mm"] == pytest.approx(6.6)
    assert rack["back_opening_mm"] == pytest.approx([533.4, 609.6])
    assert rack["shelf_top_z_mm"] == pytest.approx(120.65)
    assert rack["shelf_bearing_mm"] == pytest.approx([9.525, 9.525])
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
    # swept envelope: leftmost reach ~-325.25 mm (vertex check) vs reference -325.5 mm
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
    assert sum(n.startswith("mid-upright-") for n in names) == 2
    assert sum(n.startswith("rack-plate-") for n in names) == 2  # left + right strips
    assert sum(n.startswith("shelf-rail-") for n in names) == 2
    assert sum(n.startswith("slide-rail-") for n in names) == 2
    assert "torrent" in names and "plexi-front-lower" in names
    assert len(boxes) == 24  # 14 frame + 2 plate strips + 2 shelf rails + 3 plexi + 2 slide rails + PC
    for name, lo, hi in boxes:
        assert hi[2] <= 465.8 + 1e-6
        assert lo[2] >= -220.0 - 1e-6


def test_plate_shelf_and_mid_upright_boxes():
    boxes = {b[0]: (b[1], b[2]) for b in sidecar_boxes_world(SIDECAR)}
    ox, oy, oz = SIDECAR.world_origin_mm
    plate_l = boxes["rack-plate-left"]
    assert plate_l[0] == pytest.approx((ox + 0.0, oy - 3.175, oz + 0.0))
    assert plate_l[1] == pytest.approx((ox + 79.375, oy, oz + 685.8))
    plate_r = boxes["rack-plate-right"]
    assert plate_r[0] == pytest.approx((ox + 530.225, oy - 3.175, oz + 0.0))
    assert plate_r[1] == pytest.approx((ox + 609.6, oy, oz + 685.8))
    for side, (x0, x1) in (("left", (38.1, 88.9)), ("right", (520.7, 571.5))):
        shelf = boxes[f"shelf-rail-{side}"]
        assert shelf[0] == pytest.approx((ox + x0, oy, oz + 69.85))
        assert shelf[1] == pytest.approx((ox + x1, oy + 1381.76, oz + 120.65))
        slide = boxes[f"slide-rail-{side}"]
        assert slide[0] == pytest.approx((ox + x0, oy + 652.78, oz + 354.9))
        assert slide[1] == pytest.approx((ox + x1, oy + 1381.76, oz + 405.7))
        mid = boxes[f"mid-upright-{side}"]
        assert mid[0][1] == pytest.approx(oy + 652.78)
        assert mid[1][1] == pytest.approx(oy + 728.98)
        assert mid[0][2] == pytest.approx(oz + 76.2)
        assert mid[1][2] == pytest.approx(oz + 609.6)


def test_slide_and_shelf_rail_helpers():
    assert slide_rail_bearing_mm(SIDECAR) == pytest.approx((41.1, 41.1))
    assert slide_rail_bolt_overlap_mm(SIDECAR) == pytest.approx(1381.76 - 1305.56)  # 76.2 mm
    assert slide_rail_mid_overlap_mm(SIDECAR) == pytest.approx(728.98 - 652.78)  # 76.2 mm
    assert shelf_rail_bolt_overlap_mm(SIDECAR) == pytest.approx(728.98 - 652.78)  # 76.2 mm
    assert shelf_rail_bearing_mm(SIDECAR) == pytest.approx((9.525, 9.525))  # opening 450.85 mm between the strips


def test_rules_fail_when_violated():
    assert _errors(SidecarSpec(rig_motion_clearance_mm=2.0)) == {"rig_motion_clearance"}

    narrow = _errors(SidecarSpec(width_mm=22.5 * 25.4))
    assert {"long_rails", "end_frames", "rack_plate", "pc_inside_at_top", "pc_slides_out_front"} <= narrow
    thick_strip = _errors(SidecarSpec(rack_plate_width_mm=100.0))
    assert {"rack_plate", "shelf_rails"} <= thick_strip  # strips leave only 409.6 mm clear (< 450 mm)

    feet = _errors(SidecarSpec(pc_feet_installed=True))
    assert "pc_slides_out_front" in feet  # 530 mm PC only 1.7 mm/side < 3.0 mm rule

    low_shelf = _errors(SidecarSpec(shelf_rail_top_z_mm=60.0))
    assert "shelf_rails" in low_shelf  # dangling below the rack (and into the frame)

    thin_plate = _errors(SidecarSpec(rack_plate_mm=1.0))
    assert "rack_plate" in thin_plate  # also shifts the rack depth check

    short_rail = _errors(SidecarSpec(long_rail_mm=1200.0))
    assert "long_rails" in short_rail

    low_pc = _errors(SidecarSpec(pc_top_below_top_mm=20.0))
    assert {"pc_inside_at_top", "pc_slides_out_front"} <= low_pc

    not_flush = _errors(SidecarSpec(pc_rear_flush=False))
    assert {"pc_inside_at_top", "pc_slide_rails", "rack_19inch"} <= not_flush

    short_rack = _errors(SidecarSpec(rack_units=6))
    assert {"end_frames", "mid_uprights", "rack_19inch"} <= short_rack

    stub_rails = _errors(SidecarSpec(slide_rail_len_mm=400.0))
    assert "pc_slide_rails" in stub_rails  # no longer reaches the mid uprights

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
        check_sidecar(SidecarSpec(rack_plate_mm=0.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(rack_plate_width_mm=400.0))  # two strips wider than the frame
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(rack_plate_width_mm=60.0))  # EIA holes would not fit in the strip
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(shelf_rail_size_mm=2.0))


def test_mass_estimate_breakdown():
    mass = estimate_mass_kg(SIDECAR)
    assert set(mass) == {
        "extrusions_kg",
        "rack_plate_kg",
        "shelf_rails_kg",
        "plexi_kg",
        "slide_rails_kg",
        "torrent_kg",
        "sidecar_kg",
        "total_kg",
    }
    assert mass["extrusions_kg"] == pytest.approx(55.69, abs=0.3)  # 10.861 m at ~5.13 kg/m
    assert mass["rack_plate_kg"] == pytest.approx(0.87, abs=0.05)  # 2 strips 3-1/8 x 27 x 1/8" Al
    assert mass["shelf_rails_kg"] == pytest.approx(2.33, abs=0.05)  # 2 x 2" angle, 54.4"
    assert mass["plexi_kg"] == pytest.approx(6.90, abs=0.2)
    assert mass["slide_rails_kg"] == pytest.approx(1.23, abs=0.05)  # 2 x 2" angle, 28.7"
    assert mass["torrent_kg"] == pytest.approx(11.1)
    assert mass["sidecar_kg"] == pytest.approx(
        mass["extrusions_kg"]
        + mass["rack_plate_kg"]
        + mass["shelf_rails_kg"]
        + mass["plexi_kg"]
        + mass["slide_rails_kg"],
        abs=0.03,
    )
    assert mass["total_kg"] == pytest.approx(mass["sidecar_kg"] + mass["torrent_kg"], abs=0.03)
    assert mass["total_kg"] == pytest.approx(78.13, abs=0.5)
