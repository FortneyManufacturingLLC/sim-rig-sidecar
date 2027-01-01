# SPDX-License-Identifier: GPL-3.0-only
"""Fit, clearance, motion-envelope, rack and mass checks for the Sim-Rig-Sidecar (concept v0.6)."""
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
    "pc_upright_inside",
    "torrent_orientation",
    "pc_slides_out_front",
    "pc_base_shelf",
    "table_top",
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
    assert dims["sidecar_frame"] == pytest.approx([571.5, 1381.76, 685.8])
    assert dims["sidecar_with_plexi"] == pytest.approx([577.5, 1384.76, 685.8])
    assert dims["world_min"] == pytest.approx([-928.0, 141.89, -220.0])  # left plexi / rack strip / floor
    assert dims["world_max"] == pytest.approx([-350.5, 1533.0, 465.8])
    assert dims["torrent_world"][0] == pytest.approx([-643.6, 909.8, -131.1])
    assert dims["torrent_world"][1] == pytest.approx([-401.6, 1453.8, 398.9])  # upright, feet on
    assert dims["pc_top_z"] == pytest.approx([618.9])
    assert dims["pc_top_clearance"] == pytest.approx([28.8])
    assert dims["pc_across"] == pytest.approx([242.0])  # upright width across X
    assert dims["front_opening"] == pytest.approx([495.3, 609.6])
    assert dims["front_side_clearance"] == pytest.approx([243.3])
    assert dims["rack_to_pc_gap"] == pytest.approx([0.0])  # rack bay runs up to the PC rear face
    assert dims["rack_opening_width"] == pytest.approx([450.0])
    assert dims["rack_depth"] == pytest.approx([767.91])
    assert dims["rack_frame_depth"] == pytest.approx([685.36])
    assert dims["rack_plate_thickness"] == pytest.approx([6.35])
    assert dims["rack_plate_strip_width"] == pytest.approx([60.75])
    assert dims["rack_plate_strip_height"] == pytest.approx([685.8])
    assert dims["mid_upright_centre_y"] == pytest.approx([690.88])
    assert dims["mid_upright_len"] == pytest.approx([533.4])
    assert dims["table_top_z"] == pytest.approx([647.7, 666.75])
    assert dims["pc_base_z"] == pytest.approx([76.2, 88.9])
    assert dims["rig_swept_left_x"] == pytest.approx([-325.5])
    assert dims["rig_motion_clearance"] == pytest.approx([25.0])
    assert dims["static_clearance_to_platform"] == pytest.approx([90.5])
    assert dims["static_clearance_to_chassis"] == pytest.approx([310.5])
    assert dims["clearance_to_arm"] == pytest.approx([554.2])  # 1020 - 465.8
    assert dims["clearance_to_monitor_hardware"] == pytest.approx([411.8])  # 877.6 - 465.8
    assert report["cut_list"] == {"1229.36": 4, "571.5": 4, "609.6": 4, "533.4": 2}
    rack = report["rack"]
    assert rack["units"] == 8
    assert rack["hole_columns_mm"] == pytest.approx(465.1248)
    assert rack["u_space_mm"] == pytest.approx(355.6)
    assert rack["depth_mm"] == pytest.approx(767.91)
    assert rack["frame_bay_depth_mm"] == pytest.approx(685.36)
    assert rack["hole_columns_x_mm"] == pytest.approx([53.1876, 518.3124])
    assert rack["depth_mm_z"] == pytest.approx([76.2, 431.8])
    assert rack["rack_y_mm"] == pytest.approx([-6.35, 761.56])
    assert rack["clear_opening_mm"] == pytest.approx(450.0)
    assert rack["opening_mm"] == pytest.approx([450.0, 355.6])
    assert rack["plate_strips"] == 2
    assert rack["plate_strip_mm"] == pytest.approx([60.75, 685.8])
    assert rack["plate_thickness_mm"] == pytest.approx(6.35)
    assert rack["plate_holes"] == 48  # 24 per strip, 3 per U per column x 8U
    assert rack["hole_mm"] == pytest.approx(4.039, abs=1e-3)  # 10-32 tap drill, rounded to 3 dp
    assert rack["plate_hole_thread"] == "10-32 UNF"
    assert rack["plate_bolt_holes"] == 12  # 6 per strip
    assert rack["plate_bolt_hole_mm"] == pytest.approx(6.6)
    assert rack["back_opening_mm"] == pytest.approx([495.3, 609.6])
    assert rack["shelf_top_z_mm"] == pytest.approx(120.65)
    assert rack["shelf_bearing_mm"] == pytest.approx([28.15, 28.15])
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
    assert "swept clearance 25." in swept.detail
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
    assert "torrent" in names and "plexi-front-lower" in names
    assert "table-top" in names and "pc-base-rear" in names and "pc-base-tongue" in names
    assert sum(n.startswith("shelf-rail-") for n in names) == 2
    assert len(boxes) == 25  # 14 frame + 2 plate strips + 2 shelf rails + 3 plexi + 3 wood + PC
    for name, lo, hi in boxes:
        assert hi[2] <= 465.8 + 1e-6
        assert lo[2] >= -220.0 - 1e-6


def test_plate_shelf_and_mid_upright_boxes():
    boxes = {b[0]: (b[1], b[2]) for b in sidecar_boxes_world(SIDECAR)}
    ox, oy, oz = SIDECAR.world_origin_mm
    assert (ox, oy, oz) == pytest.approx((-925.0, 148.24, -220.0))
    plate_l = boxes["rack-plate-left"]
    assert plate_l[0] == pytest.approx((ox + 0.0, oy - 6.35, oz + 0.0))
    assert plate_l[1] == pytest.approx((ox + 60.75, oy, oz + 685.8))
    plate_r = boxes["rack-plate-right"]
    assert plate_r[0] == pytest.approx((ox + 510.75, oy - 6.35, oz + 0.0))
    assert plate_r[1] == pytest.approx((ox + 571.5, oy, oz + 685.8))
    for side, (x0, x1) in (("left", (38.1, 88.9)), ("right", (482.6, 533.4))):
        shelf = boxes[f"shelf-rail-{side}"]
        assert shelf[0] == pytest.approx((ox + x0, oy, oz + 69.85))
        assert shelf[1] == pytest.approx((ox + x1, oy + 728.98, oz + 120.65))
        mid = boxes[f"mid-upright-{side}"]
        assert mid[0][1] == pytest.approx(oy + 652.78)
        assert mid[1][1] == pytest.approx(oy + 728.98)
        assert mid[0][2] == pytest.approx(oz + 76.2)
        assert mid[1][2] == pytest.approx(oz + 609.6)
    # recessed table top + PC base shelf
    top = boxes["table-top"]
    assert top[0] == pytest.approx((ox + 38.1, oy + 76.2, oz + 647.7))
    assert top[1] == pytest.approx((ox + 533.4, oy + 1305.56, oz + 666.75))
    rear = boxes["pc-base-rear"]
    assert rear[0] == pytest.approx((ox, oy + 761.56, oz + 76.2))
    assert rear[1] == pytest.approx((ox + 571.5, oy + 1305.56, oz + 88.9))
    tongue = boxes["pc-base-tongue"]
    assert tongue[0] == pytest.approx((ox + 38.1, oy + 1305.56, oz + 76.2))
    assert tongue[1] == pytest.approx((ox + 533.4, oy + 1381.76, oz + 88.9))
    pc = boxes["torrent"]
    assert pc[0] == pytest.approx((ox + 281.4, oy + 761.56, oz + 88.9))
    assert pc[1] == pytest.approx((ox + 523.4, oy + 1305.56, oz + 618.9))


def test_shelf_rail_helpers():
    assert shelf_rail_bearing_mm(SIDECAR) == pytest.approx((28.15, 28.15))  # 88.9 - 60.75, 510.75 - 482.6
    assert shelf_rail_bolt_overlap_mm(SIDECAR) == pytest.approx(728.98 - 652.78)  # 76.2 mm on the mid uprights


def test_rules_fail_when_violated():
    assert _errors(SidecarSpec(rig_motion_clearance_mm=2.0)) == {"rig_motion_clearance"}

    narrow = _errors(SidecarSpec(width_mm=20.0 * 25.4))
    assert {"long_rails", "end_frames", "rack_19inch"} <= narrow
    wide = _errors(SidecarSpec(width_mm=24.0 * 25.4))  # old v0.5 width: cut list no longer matches
    assert {"long_rails", "end_frames"} <= wide

    low_shelf = _errors(SidecarSpec(shelf_rail_top_z_mm=60.0))
    assert "shelf_rails" in low_shelf  # dangling below the rack (and into the frame)

    stub_rail = _errors(SidecarSpec(shelf_rail_len_mm=400.0))  # no longer reaches the mid uprights
    assert "shelf_rails" in stub_rail

    thin_plate = _errors(SidecarSpec(rack_plate_mm=1.0))
    assert {"rack_plate", "rack_19inch"} <= thin_plate

    short_rail = _errors(SidecarSpec(long_rail_mm=1200.0))
    assert "long_rails" in short_rail

    nine_u = _errors(SidecarSpec(rack_units=9))
    assert "rack_19inch" in nine_u
    twelve_u = _errors(SidecarSpec(rack_units=12))
    assert "rack_19inch" in twelve_u

    flush_pc = _errors(SidecarSpec(pc_right_inset_mm=0.0))
    assert "pc_slides_out_front" in flush_pc  # PC touches the right uprights (0 mm side clearance)

    thick_base = _errors(SidecarSpec(pc_base_mm=25.4))
    assert {"pc_upright_inside", "pc_base_shelf"} <= thick_base  # 1" base leaves only 16.1 mm top clearance

    high_top = _errors(SidecarSpec(table_top_below_top_mm=25.0))
    assert "table_top" in high_top

    short_front = _errors(SidecarSpec(plexi_front_z_mm=(40.0, 620.0)))
    assert "plexi_mounting" in short_front


def test_spec_validation_raises():
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(long_rail_mm=-1.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(width_mm=50.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(rack_units=0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(plexi_mm=0.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(pc_base_mm=0.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(table_top_mm=0.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(pc_right_inset_mm=-1.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(rack_plate_mm=0.0))
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(width_mm=470.0))  # EIA tapped holes would break out of the strip
    with pytest.raises(ValueError):
        check_sidecar(SidecarSpec(shelf_rail_size_mm=2.0))


def test_mass_estimate_breakdown():
    mass = estimate_mass_kg(SIDECAR)
    assert set(mass) == {
        "extrusions_kg",
        "rack_plate_kg",
        "shelf_rails_kg",
        "plexi_kg",
        "wood_kg",
        "torrent_kg",
        "sidecar_kg",
        "total_kg",
    }
    assert mass["extrusions_kg"] == pytest.approx(54.91, abs=0.3)  # 10.709 m at ~5.13 kg/m
    assert mass["rack_plate_kg"] == pytest.approx(1.41, abs=0.05)  # 2 strips 60.75 x 685.8 x 1/4" Al
    assert mass["shelf_rails_kg"] == pytest.approx(1.23, abs=0.05)  # 2 x 2" angle, 28.7"
    assert mass["plexi_kg"] == pytest.approx(6.85, abs=0.2)
    assert mass["wood_kg"] == pytest.approx(10.9, abs=0.3)  # 3/4" table top + 1/2" PC base shelf
    assert mass["torrent_kg"] == pytest.approx(11.1)
    assert mass["sidecar_kg"] == pytest.approx(
        mass["extrusions_kg"]
        + mass["rack_plate_kg"]
        + mass["shelf_rails_kg"]
        + mass["plexi_kg"]
        + mass["wood_kg"],
        abs=0.03,
    )
    assert mass["total_kg"] == pytest.approx(mass["sidecar_kg"] + mass["torrent_kg"], abs=0.03)
    assert mass["total_kg"] == pytest.approx(86.4, abs=0.5)
