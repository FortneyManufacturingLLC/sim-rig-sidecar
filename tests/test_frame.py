# SPDX-License-Identifier: GPL-3.0-only
"""Geometry and layout checks for the Sim-Rig-Sidecar v0.5 24" frame, mid uprights, rack plate, shelf rails, plexi, slide rails and footless Torrent."""
from __future__ import annotations

import math
from collections import Counter

import pytest
from build123d import Compound
from fortney_cad import shape_metrics

from sim_rig_sidecar.frame import (
    cut_list,
    extrusion_key,
    frame_assembly,
    frame_instances,
    frame_unique_parts,
    total_extrusion_length_mm,
)
from sim_rig_sidecar.params import (
    RIG_FLOOR_Z_MM,
    SIDECAR,
    TORRENT_DEPTH_MM,
    TORRENT_FOOTLESS_ACROSS_MM,
    TORRENT_HEIGHT_MM,
    TORRENT_WIDTH_MM,
    SidecarSpec,
)
from sim_rig_sidecar.plexi import (
    build_front_panel,
    build_side_panel,
    front_panel_holes,
    front_panel_key,
    plexi_instances,
    side_panel_holes,
    side_panel_key,
)
from sim_rig_sidecar.profiles import mass_kg_per_m, profile_1530, section_area_mm2
from sim_rig_sidecar.rack_plate import (
    build_rack_plate,
    rack_plate_instances,
    rack_plate_key,
    rack_plate_square_holes_xz,
)
from sim_rig_sidecar.shelf_rails import (
    build_shelf_rail,
    shelf_rail_instances,
    shelf_rail_key,
    shelf_rail_section_pts,
)
from sim_rig_sidecar.slide_rails import (
    build_slide_rail,
    slide_rail_instances,
    slide_rail_key,
    slide_rail_section_pts,
)
from sim_rig_sidecar.torrent_mount import torrent_bbox_world, torrent_origin_world

TOL = 1e-3


def _inst(instances, name):
    return next(i for i in instances if i.name == name)


def test_core_dimensions_in_inches():
    s = SIDECAR
    assert s.long_rail_mm == pytest.approx(48.4 * 25.4)  # 1229.36 mm (97 in / 2 - 0.1 in kerf)
    assert s.end_frame_depth_mm == pytest.approx(3.0 * 25.4)
    assert s.length_mm == pytest.approx(54.4 * 25.4)  # 1381.76: 48.4 + 2 x 3.0
    assert s.width_mm == pytest.approx(24.0 * 25.4)  # 609.6 (standard 24" stock / table top)
    assert s.inner_width_mm == pytest.approx(533.4)  # 21.0" clear between the uprights
    assert s.rail_short_mm == pytest.approx(38.1) and s.rail_long_mm == pytest.approx(76.2)
    # 12U between the bottom and top long beams: 76.2 + 533.4 + 76.2 = 685.8 (27.0")
    assert s.u_stack_mm == pytest.approx(12 * 44.45)  # 533.4
    assert s.rack_z0_mm == pytest.approx(76.2)
    assert s.rack_z1_mm == pytest.approx(609.6)
    assert s.height_mm == pytest.approx(685.8)
    assert s.end_vertical_len_mm == pytest.approx(24.0 * 25.4)  # 609.6
    assert s.mid_upright_len_mm == pytest.approx(21.0 * 25.4)  # 533.4 (between the long beams)
    assert s.mid_upright_centre_y_mm == pytest.approx(s.length_mm / 2.0) == pytest.approx(690.88)
    assert s.mid_upright_y_mm == pytest.approx((652.78, 728.98))


def test_pc_footless_inside_at_top_geometry_and_flush_front():
    s = SIDECAR
    # feet removed: the 35 mm feet stick out 16 mm past the front grille -> PC is 514 mm across
    assert s.pc_feet_installed is False
    assert TORRENT_HEIGHT_MM == pytest.approx(530.0)
    assert TORRENT_FOOTLESS_ACROSS_MM == pytest.approx(514.0)  # 530 - 16 (front grille lowest z)
    assert s.pc_case_origin_offset_mm == pytest.approx(16.0)
    assert s.pc_across_mm == pytest.approx(514.0)
    assert s.pc_top_below_top_mm == pytest.approx(38.1)  # 1.5" from the very top
    assert s.pc_z_top_mm == pytest.approx(685.8 - 38.1) == pytest.approx(647.7)
    assert s.pc_z_bottom_mm == pytest.approx(647.7 - 242.0) == pytest.approx(405.7)
    # centred across the 533.4 mm opening, 9.7 mm clear of the verticals on each side
    assert s.pc_x0_mm == pytest.approx(47.8) and s.pc_x1_mm == pytest.approx(561.8)
    assert s.pc_x1_mm - s.pc_x0_mm == pytest.approx(TORRENT_FOOTLESS_ACROSS_MM)  # 514 across X
    assert s.front_opening_clearance_x_mm == pytest.approx(9.7)
    assert s.pc_x0_mm - s.rail_short_mm == pytest.approx(9.7)
    assert s.width_mm - s.rail_short_mm - s.pc_x1_mm == pytest.approx(9.7)
    # pushed all the way forward - the rear face is flush with the front face
    assert s.pc_rear_flush is True
    assert s.pc_y1_mm == pytest.approx(s.length_mm) == pytest.approx(1381.76)
    assert s.pc_y0_mm == pytest.approx(1381.76 - TORRENT_DEPTH_MM) == pytest.approx(837.76)
    assert s.pc_y1_mm - s.pc_y0_mm == pytest.approx(TORRENT_DEPTH_MM)
    assert s.pc_z_top_mm - s.pc_z_bottom_mm == pytest.approx(TORRENT_WIDTH_MM)
    # rack bay flush against the PC inner face
    assert s.rack_y1_mm == pytest.approx(s.pc_y0_mm)
    assert s.rack_to_pc_gap_mm == pytest.approx(0.0)
    # feet on: 530 mm across, fits the 24" frame opening with 1.7 mm each side
    feet = SidecarSpec(pc_feet_installed=True)
    assert feet.pc_across_mm == pytest.approx(530.0)
    assert feet.pc_case_origin_offset_mm == pytest.approx(0.0)
    assert feet.front_opening_clearance_x_mm == pytest.approx((533.4 - 530.0) / 2.0)  # 1.7 mm


def test_rack_plate_geometry_and_eia_holes():
    s = SIDECAR
    # 24" frame -> EIA columns 465.1248 apart, centred: X 72.2376 / 537.3624
    left, right = s.rack_hole_columns_x_mm
    assert left == pytest.approx(72.2376) and right == pytest.approx(537.3624)
    assert right - left == pytest.approx(465.1248)
    assert (left + right) / 2.0 == pytest.approx(s.width_mm / 2.0)
    assert s.rack_hole_columns_mm == pytest.approx(465.1248)
    # two narrow strips: 3-1/8" (79.375 mm) wide x 27.0" (685.8 mm) tall x 1/8", on the back of the rear end frame
    assert s.rack_plate_strip_mm == pytest.approx((79.375, 685.8))
    assert s.rack_plate_width_mm == pytest.approx(3.125 * 25.4)
    assert s.rack_plate_mm == pytest.approx(3.175)
    assert s.rack_plate_y_mm == pytest.approx((-3.175, 0.0))
    assert s.rack_mounting_face_y_mm == pytest.approx(-3.175)
    # nothing spans the top/bottom: clear opening between the strips is 450.85 mm (17.75"), full height
    assert s.rack_plate_opening_x_mm == pytest.approx((79.375, 530.225))
    assert s.rack_opening_width_mm == pytest.approx(450.85)
    assert s.rack_clear_opening_mm == pytest.approx(450.0)  # the minimum standard 19" opening
    # square holes: 72 total (36 per strip, 3 per U per column)
    holes = rack_plate_square_holes_xz(s)
    assert len(holes) == 72
    zs = s.rack_hole_z_mm
    assert len(zs) == 36
    assert zs[:3] == pytest.approx([82.55, 98.425, 114.3])  # 76.2 + 6.35 / 22.225 / 38.1
    assert zs[-3:] == pytest.approx([609.6 - 38.1, 609.6 - 22.225, 609.6 - 6.35])
    for x in (left, right):
        for z in zs:
            assert (x, z) in holes
    # 2.39 mm of strip inboard of the square hole (and 67.49 mm outboard)
    assert (79.375 - (left + 4.75)) == pytest.approx(2.3874, abs=1e-4)
    # 12 mounting holes: 6 per strip on the rear end-frame slot centres
    bolts = s.rack_plate_bolt_holes_xz_mm
    assert len(bolts) == 12
    bxs = [round(x, 4) for x, _z in bolts]
    bzs = [round(z, 4) for _x, z in bolts]
    for x in (19.05, 590.55):
        assert bxs.count(x) == 6
    for z in (19.05, 150.0, 300.0, 450.0, 600.0, 666.75):
        assert bzs.count(z) == 2  # left + right strip
    assert s.rack_plate_bolt_z_per_strip_mm == pytest.approx((19.05, 150.0, 300.0, 450.0, 600.0, 666.75))
    # rack depth: plate mounting face (-3.175) to PC inner face (837.76) = 840.935 (33.11")
    assert s.rack_depth_mm == pytest.approx(840.935)
    assert s.rack_frame_depth_mm == pytest.approx(761.56)  # frame bay behind the plate = 30.0"

    # actual solids: left strip X 0..79.375, right strip X 530.225..609.6
    left_plate = build_rack_plate(s)
    right_plate = build_rack_plate(s, right=True)
    for body, (x0, x1) in ((left_plate, (0.0, 79.375)), (right_plate, (530.225, 609.6))):
        assert len(body.solids()) == 1
        bb = body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((x0, x1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((-3.175, 0.0), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((0.0, 685.8), abs=TOL)
        # volume per strip: rounded rectangle - 36 square holes - 6 round bolt holes
        corner_gain = (4.0 - math.pi) * 6.0**2
        net_area = (
            (79.375 * 685.8 - corner_gain)
            - 36 * (9.5 * 9.5 - (4.0 - math.pi) * 1.2**2)
            - 6 * math.pi * 3.3**2
        )
        assert shape_metrics(body)["volume_mm3"] == pytest.approx(net_area * 3.175, rel=1e-3)
    assert rack_plate_key(s) == "rack-plate-strip-79.375x685.8x3.175"
    inst = rack_plate_instances(s)
    assert [i.name for i in inst] == ["rack-plate-left", "rack-plate-right"]
    assert all(i.group == "rack_plate" and i.part_key == rack_plate_key(s) for i in inst)


def test_shelf_rail_geometry_and_bolting():
    s = SIDECAR
    # 2" x 2" x 1/8" angle, 54.4" long (plate inner face Y 0 to frame front face 1381.76)
    assert s.shelf_rail_y_mm == pytest.approx((0.0, 1381.76))
    assert s.shelf_rail_len_mm == pytest.approx(54.4 * 25.4)
    assert s.shelf_rail_z_mm == pytest.approx((69.85, 120.65))
    # shelf top at the bottom of U1 (the lowest full 2" angle shelf above the bottom end-frame horizontals)
    assert s.shelf_rail_top_z_mm == pytest.approx(120.65)
    assert s.shelf_rail_z_mm[0] == pytest.approx(s.shelf_rail_top_z_mm - 50.8)
    assert s.shelf_rail_z_mm[0] > s.rail_short_mm  # clears Z 0..38.1 bottom horizontals
    # inner faces: left 38.1, right 571.5; legs overlap the rear verticals, mid uprights, front verticals 76.2 mm each
    assert s.shelf_rail_y_mm[1] >= s.length_mm - 1e-9
    assert (652.78, 728.98) == pytest.approx(s.mid_upright_y_mm)

    left = build_shelf_rail(s)
    right = build_shelf_rail(s, right=True)
    lb, rb = left.bounding_box(), right.bounding_box()
    assert (lb.min.X, lb.max.X, lb.min.Y, lb.max.Y, lb.min.Z, lb.max.Z) == pytest.approx(
        (38.1, 88.9, 0.0, 1381.76, 69.85, 120.65), abs=TOL
    )
    assert (rb.min.X, rb.max.X) == pytest.approx((520.7, 571.5), abs=TOL)
    # 2" x 2" x 1/8" angle section: 312.5 mm^2 x 1381.76 mm
    pts = shelf_rail_section_pts(s)
    assert max(x for x, _ in pts) - min(x for x, _ in pts) == pytest.approx(50.8)
    assert max(z for _, z in pts) - min(z for _, z in pts) == pytest.approx(50.8)
    expected = (50.8**2 - (50.8 - 3.175) ** 2) * 1381.76
    assert shape_metrics(left)["volume_mm3"] == pytest.approx(expected, rel=1e-4)
    assert len(left.solids()) == 1
    # bearing under a chassis filling the opening between the rack plate strips: 9.525 mm each side
    assert 88.9 - 79.375 == pytest.approx(9.525)
    assert 530.225 - 520.7 == pytest.approx(9.525)
    assert shelf_rail_key(s) == "shelf-rail-angle-2x2x1-8-1381.76"
    inst = shelf_rail_instances(s)
    assert [i.name for i in inst] == ["shelf-rail-left", "shelf-rail-right"]
    assert all(i.group == "shelf_rails" for i in inst)


def test_world_placement_beside_the_moving_rig():
    s = SIDECAR
    ox, oy, oz = s.world_origin_mm
    assert (ox, oy, oz) == pytest.approx((-948.1, 148.24, -220.0))  # on the room floor
    # right plexi outer face clears the rig's swept left reach (-325.5) by 10 mm
    assert ox + s.width_mm + s.plexi_mm == pytest.approx(-335.5)
    assert s.rig_swept_left_x_mm - (ox + s.width_mm + s.plexi_mm) == pytest.approx(10.0)
    # at rest: 75.5 mm to the static RS platform footprint (-260), 295.5 mm to the uprights (-40)
    assert (-260.0) - (-335.5) == pytest.approx(s.static_clearance_to_platform_mm) == pytest.approx(75.5)
    assert (-40.0) - (-335.5) == pytest.approx(s.static_clearance_to_chassis_mm) == pytest.approx(295.5)
    # front face (pedal end) flush with the rig's front uprights; plate sticks out 3.175 mm at the rear
    assert oy + s.length_mm == pytest.approx(1530.0)
    assert oz == pytest.approx(RIG_FLOOR_Z_MM)
    assert oy - s.rack_plate_mm == pytest.approx(145.065)


def test_1530_profile_is_one_solid_with_six_slots():
    beam = profile_1530(500.0)
    assert len(beam.solids()) == 1
    bb = beam.bounding_box()
    assert (bb.size.X, bb.size.Y, bb.size.Z) == pytest.approx((38.1, 76.2, 500.0), abs=1e-6)
    area = section_area_mm2()
    assert 1800.0 < area < 2000.0  # simplified section, ~1899 mm^2
    assert mass_kg_per_m() == pytest.approx(area * 2.70 / 1000.0)


def test_cut_list_has_fourteen_1530_pieces():
    cut = cut_list(SIDECAR)
    assert cut == pytest.approx({1229.36: 4, 609.6: 8, 533.4: 2})
    assert sum(cut.values()) == 14
    assert total_extrusion_length_mm(SIDECAR) == pytest.approx(10861.04, abs=0.05)
    keys = [extrusion_key(k) for k in (1229.36, 609.6, 533.4)]
    assert keys == [
        "extrusion-1530-1229.36",
        "extrusion-1530-609.6",
        "extrusion-1530-533.4",
    ]
    parts = frame_unique_parts(SIDECAR)
    assert set(parts) == set(keys)


def test_frame_instances_counts_and_orientation():
    inst = frame_instances(SIDECAR)
    assert len(inst) == 14
    assert all(i.group == "sidecar_frame" for i in inst)
    keys = Counter(i.part_key for i in inst)
    assert keys == {
        "extrusion-1530-1229.36": 4,
        "extrusion-1530-609.6": 8,  # 4 end-frame horizontals + 4 corner verticals, one stock length
        "extrusion-1530-533.4": 2,  # 2 mid uprights
    }

    # 4 long rails: 48.4" long, 1.5" wide (X) x 3.0" tall (Z), between the end frames
    for name, x0, z0 in (
        ("long-rail-bottom-left", 0.0, 0.0),
        ("long-rail-top-left", 0.0, 609.6),
        ("long-rail-bottom-right", 571.5, 0.0),
        ("long-rail-top-right", 571.5, 609.6),
    ):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((x0, x0 + 38.1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((76.2, 1305.56), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((z0, z0 + 76.2), abs=TOL)

    # end-frame horizontals: 24.0" long, 1.5" tall, 3.0" deep
    for face, (y0, y1) in (("back", (0.0, 76.2)), ("front", (1305.56, 1381.76))):
        for row, (z0, z1) in (("bottom", (0.0, 38.1)), ("top", (647.7, 685.8))):
            bb = _inst(inst, f"end-{face}-horizontal-{row}").body.bounding_box()
            assert (bb.min.X, bb.max.X) == pytest.approx((0.0, 609.6), abs=TOL)
            assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
            assert (bb.min.Z, bb.max.Z) == pytest.approx((z0, z1), abs=TOL)

    # corner verticals: butted between the horizontals, 1.5" wide, 3.0" deep, 24.0" tall
    for face, (y0, y1) in (("back", (0.0, 76.2)), ("front", (1305.56, 1381.76))):
        for side, (x0, x1) in (("left", (0.0, 38.1)), ("right", (571.5, 609.6))):
            bb = _inst(inst, f"end-{face}-vertical-{side}").body.bounding_box()
            assert (bb.min.X, bb.max.X) == pytest.approx((x0, x1), abs=TOL)
            assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
            assert (bb.min.Z, bb.max.Z) == pytest.approx((38.1, 647.7), abs=TOL)

    # mid uprights: 21.0" tall, half way along the length, between the long beams (Z 76.2..609.6)
    for side, (x0, x1) in (("left", (0.0, 38.1)), ("right", (571.5, 609.6))):
        bb = _inst(inst, f"mid-upright-{side}").body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((x0, x1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((652.78, 728.98), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((76.2, 609.6), abs=TOL)


def test_frame_assembly_envelope():
    frame = frame_assembly(SIDECAR)
    assert len(frame.solids()) == 14
    bb = frame.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((0.0, 0.0, 0.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((609.6, 1381.76, 685.8), abs=TOL)


def test_plexi_panels_geometry_and_holes():
    left = build_side_panel(SIDECAR)
    right = build_side_panel(SIDECAR, right=True)
    front = build_front_panel(SIDECAR)
    for body in (left, right, front):
        assert len(body.solids()) == 1

    lb, rb, fb = (b.bounding_box() for b in (left, right, front))
    assert (lb.min.X, lb.max.X, lb.min.Y, lb.max.Y, lb.min.Z, lb.max.Z) == pytest.approx(
        (-3.0, 0.0, 20.0, 1381.76, 30.0, 660.0), abs=TOL
    )
    assert (rb.min.X, rb.max.X) == pytest.approx((609.6, 612.6), abs=TOL)
    assert (fb.min.X, fb.max.X, fb.min.Y, fb.max.Y, fb.min.Z, fb.max.Z) == pytest.approx(
        (-3.0, 612.6, 1381.76, 1384.76, 40.0, 395.0), abs=TOL
    )
    # the lower front panel stays below the PC (bottom at 405.7)
    assert fb.max.Z < SIDECAR.pc_z_bottom_mm - 5.0

    # side holes land on the bottom and top long-rail slot centres
    rows = sorted({round(z, 4) for _, z in side_panel_holes(SIDECAR)})
    assert rows == pytest.approx([57.15, 628.65])
    assert 0.0 < rows[0] < 76.2 and rows[0] in (19.05, 57.15)
    assert 609.6 < rows[1] < 685.8 and rows[1] in (628.65, 666.75)
    assert len(side_panel_holes(SIDECAR)) == 8
    cols = sorted({y for y, _ in side_panel_holes(SIDECAR)})
    assert cols == pytest.approx([150.0, 500.0, 850.0, 1200.0])
    assert all(76.2 < y < 1305.56 for y in cols)  # on the long rails' outer faces

    front_holes = front_panel_holes(SIDECAR)
    assert len(front_holes) == 4
    assert sorted({x for x, _ in front_holes}) == pytest.approx([19.05, 590.55])
    assert sorted({z for _, z in front_holes}) == pytest.approx([110.0, 330.0])
    assert all(38.1 < z < 647.7 for _, z in front_holes)  # on the front verticals' faces
    assert all(z < 395.0 for _, z in front_holes)

    # volume sanity: panel area minus holes times 3 mm
    expected = ((1381.76 - 20.0) * 630.0 - 8 * math.pi * 3.3**2) * 3.0
    assert shape_metrics(left)["volume_mm3"] == pytest.approx(expected, rel=0.005)
    assert side_panel_key(SIDECAR) == "plexi-panel-side-1361.76x630x3"
    assert front_panel_key(SIDECAR) == "plexi-panel-front-615.6x355x3"

    inst = plexi_instances(SIDECAR)
    assert [i.name for i in inst] == ["plexi-side-left", "plexi-side-right", "plexi-front"]
    assert all(i.group == "sidecar_plexi" for i in inst)


def test_slide_rail_angles_to_mid_uprights():
    left = build_slide_rail(SIDECAR)
    right = build_slide_rail(SIDECAR, right=True)
    lb, rb = left.bounding_box(), right.bounding_box()
    # 28.7" long: from the mid uprights' rear face (652.78) to the front face (1381.76)
    assert (lb.min.X, lb.max.X, lb.min.Y, lb.max.Y, lb.min.Z, lb.max.Z) == pytest.approx(
        (38.1, 88.9, 652.78, 1381.76, 354.9, 405.7), abs=TOL
    )
    assert (rb.min.X, rb.max.X) == pytest.approx((520.7, 571.5), abs=TOL)
    assert (rb.min.Y, rb.max.Y) == pytest.approx((652.78, 1381.76), abs=TOL)
    # flange top flush with the PC underside; bolted over 76.2 mm at the mid uprights and at the front verticals
    assert lb.max.Z == pytest.approx(SIDECAR.pc_z_bottom_mm) == pytest.approx(405.7)
    assert lb.min.Y == pytest.approx(652.78)  # mid uprights' rear face (Y 652.78..728.98)
    assert lb.max.Y - 1305.56 == pytest.approx(76.2)  # front end-frame vertical overlap
    assert 728.98 - lb.min.Y == pytest.approx(76.2)  # mid upright overlap
    # bearing under the footless PC's long edges: 41.1 mm each side
    assert 88.9 - SIDECAR.pc_x0_mm == pytest.approx(41.1)
    assert SIDECAR.pc_x1_mm - 520.7 == pytest.approx(41.1)
    # 2" x 2" x 1/8" angle section: 312.5 mm^2, 728.98 mm long
    pts = slide_rail_section_pts(SIDECAR)
    assert max(x for x, _ in pts) - min(x for x, _ in pts) == pytest.approx(50.8)
    assert max(z for _, z in pts) - min(z for _, z in pts) == pytest.approx(50.8)
    expected = (50.8**2 - (50.8 - 3.175) ** 2) * 728.98
    assert shape_metrics(left)["volume_mm3"] == pytest.approx(expected, rel=1e-4)
    assert len(left.solids()) == 1
    assert slide_rail_key(SIDECAR) == "slide-rail-angle-2x2x1-8-728.98"
    inst = slide_rail_instances(SIDECAR)
    assert [i.name for i in inst] == ["slide-rail-left", "slide-rail-right"]
    assert all(i.group == "slide_rails" for i in inst)


def test_torrent_inside_at_top_geometry_footless_flush_with_front():
    s = SIDECAR
    # case-frame origin sits 16 mm outboard of the PC's left face (front grille is the lowest material)
    assert torrent_origin_world(s) == pytest.approx((-916.3, 986.0, 427.7), abs=TOL)
    (lo, hi) = torrent_bbox_world(s)
    assert lo == pytest.approx((-900.3, 986.0, 185.7), abs=TOL)
    assert hi == pytest.approx((-386.3, 1530.0, 427.7), abs=TOL)
    assert hi[0] - lo[0] == pytest.approx(TORRENT_FOOTLESS_ACROSS_MM)  # 514 across the frame (X)
    assert hi[1] - lo[1] == pytest.approx(TORRENT_DEPTH_MM)  # 544 along the frame (Y)
    assert hi[2] - lo[2] == pytest.approx(TORRENT_WIDTH_MM)  # 242 tall (Z), inside the frame
    # top face 1.5" below the top of the frame (local frame); bottom on the slide rails
    assert s.pc_z_top_mm == pytest.approx(647.7)
    assert hi[2] == pytest.approx(s.pc_z_top_mm + RIG_FLOOR_Z_MM)
    assert lo[2] == pytest.approx(s.pc_z_bottom_mm + RIG_FLOOR_Z_MM)
    # inside the frame: 9.7 mm clear of the uprights on both sides
    assert lo[0] - (s.world_origin_mm[0] + s.rail_short_mm) == pytest.approx(9.7)
    assert (s.world_origin_mm[0] + s.width_mm - s.rail_short_mm) - hi[0] == pytest.approx(9.7)
    # rear (I/O) face flush with the sidecar front face; rack bay flush with the PC inner face
    assert hi[1] == pytest.approx(s.world_origin_mm[1] + s.length_mm)
    assert s.rack_y1_mm == pytest.approx(s.pc_y0_mm)


def test_torrent_instances_orientation_and_glass_up(world_instances):
    groups = Counter(i.group for i in world_instances)
    assert groups == {
        "sidecar_frame": 14,
        "rack_plate": 2,
        "shelf_rails": 2,
        "sidecar_plexi": 3,
        "slide_rails": 2,
        "torrent_body": 21,
        "torrent_glass": 2,
    }
    assert len(world_instances) == 46
    # the four feet are removed
    assert not any(i.part_key == "foot" for i in world_instances)
    assert not any("foot" in i.name for i in world_instances)
    glass = [i for i in world_instances if i.group == "torrent_glass"]
    assert all(i.part_key == "glass-panel" for i in glass)
    zs = sorted((i.body.bounding_box().min.Z, i.body.bounding_box().max.Z) for i in glass)
    # left glass panel up (top 4 mm), right glass panel down on the slide rails
    assert zs[0] == pytest.approx((185.7, 189.7), abs=TOL)
    assert zs[1] == pytest.approx((423.7, 427.7), abs=TOL)

    # top panel I/O controls (+Z case -> +X world) face the rig
    io = _inst(world_instances, "torrent-io-module").body.bounding_box()
    assert io.max.X == pytest.approx(-386.3, abs=TOL)
    # case rear (+Y case -> +Y world) flush with the front face (slides out the front)
    rear_panel = _inst(world_instances, "torrent-chassis-rear-panel").body.bounding_box()
    assert rear_panel.max.Y == pytest.approx(1530.0, abs=TOL)
    # case front grille / badge faces the rack bay (low world Y)
    badge = _inst(world_instances, "torrent-badge").body.bounding_box()
    assert badge.min.Y == pytest.approx(986.0, abs=TOL)

    # the actual Torrent bodies fit the declared footless bbox exactly (X 514 mm)
    tor = [i.body.bounding_box() for i in world_instances if i.group.startswith("torrent_")]
    assert min(b.min.X for b in tor) == pytest.approx(-900.3, abs=TOL)
    assert max(b.max.X for b in tor) == pytest.approx(-386.3, abs=TOL)
    assert min(b.min.Y for b in tor) == pytest.approx(986.0, abs=TOL)
    assert max(b.max.Y for b in tor) == pytest.approx(1530.0, abs=TOL)


def test_world_assembly_envelope(world_instances):
    asm = Compound(children=[i.body for i in world_instances], label="sim-rig-sidecar")
    bb = asm.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((-951.1, 145.065, -220.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((-335.5, 1533.0, 465.8), abs=TOL)
