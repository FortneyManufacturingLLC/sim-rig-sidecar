# SPDX-License-Identifier: GPL-3.0-only
"""Geometry and layout checks for the Sim-Rig-Sidecar v0.6 22.5" frame, mid uprights, tapped rack strips, shelf rails, plexi, wood deck and upright Torrent."""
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
    RACK_TAPPED_HOLE_MM,
    RIG_FLOOR_Z_MM,
    SIDECAR,
    TORRENT_DEPTH_MM,
    TORRENT_HEIGHT_MM,
    TORRENT_WIDTH_MM,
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
    rack_plate_tapped_holes_xz,
)
from sim_rig_sidecar.shelf_rails import (
    build_shelf_rail,
    shelf_rail_instances,
    shelf_rail_key,
    shelf_rail_section_pts,
)
from sim_rig_sidecar.torrent_mount import torrent_bbox_world, torrent_origin_world
from sim_rig_sidecar.wood_panels import (
    build_pc_base_shelf,
    build_table_top,
    pc_base_key,
    table_top_key,
    wood_panel_instances,
)

TOL = 1e-3


def _inst(instances, name):
    return next(i for i in instances if i.name == name)


def test_core_dimensions_in_inches():
    s = SIDECAR
    assert s.long_rail_mm == pytest.approx(48.4 * 25.4)  # 1229.36 mm
    assert s.end_frame_depth_mm == pytest.approx(3.0 * 25.4)
    assert s.length_mm == pytest.approx(54.4 * 25.4)  # 1381.76: 48.4 + 2 x 3.0
    assert s.width_mm == pytest.approx(22.5 * 25.4)  # 571.5 (narrowed from 24.0")
    assert s.inner_width_mm == pytest.approx(495.3)  # 19.5" clear between the uprights
    assert s.height_mm == pytest.approx(27.0 * 25.4)  # 685.8: set by the upright PC
    assert s.rail_short_mm == pytest.approx(38.1) and s.rail_long_mm == pytest.approx(76.2)
    assert s.end_vertical_len_mm == pytest.approx(24.0 * 25.4)  # 609.6
    assert s.mid_upright_len_mm == pytest.approx(21.0 * 25.4)  # 533.4 (between the long beams)
    assert s.mid_upright_centre_y_mm == pytest.approx(s.length_mm / 2.0) == pytest.approx(690.88)
    assert s.mid_upright_y_mm == pytest.approx((652.78, 728.98))
    # 8U rack between the beams (not 12U): Z 76.2..431.8, 4U of open bay above it
    assert s.rack_units == 8
    assert s.rack_z1_mm - s.rack_z0_mm == pytest.approx(355.6)
    assert (s.rack_z0_mm, s.rack_z1_mm) == pytest.approx((76.2, 431.8))


def test_pc_upright_at_front_right_geometry():
    s = SIDECAR
    # upright Torrent: 242 across X, 544 deep (Y), 530 tall (Z) with feet on
    assert s.pc_right_inset_mm == pytest.approx(10.0)
    assert s.pc_x1_mm == pytest.approx(523.4)  # 571.5 - 38.1 - 10
    assert s.pc_x0_mm == pytest.approx(281.4)
    assert s.pc_x1_mm - s.pc_x0_mm == pytest.approx(TORRENT_WIDTH_MM) == pytest.approx(242.0)
    # front grille flush with the inner face of the front end frame; rear at 761.56 into the rack bay
    assert s.pc_y1_mm == pytest.approx(s.length_mm - s.end_frame_depth_mm) == pytest.approx(1305.56)
    assert s.pc_y0_mm == pytest.approx(761.56)
    assert s.pc_y1_mm - s.pc_y0_mm == pytest.approx(TORRENT_DEPTH_MM) == pytest.approx(544.0)
    # standing on its feet on the 1/2" plywood base shelf on the bottom beams
    assert s.pc_base_mm == pytest.approx(12.7)
    assert s.pc_base_z0_mm == pytest.approx(76.2)
    assert s.pc_z_bottom_mm == pytest.approx(88.9)
    assert s.pc_z_top_mm == pytest.approx(618.9)
    assert s.pc_z_top_mm - s.pc_z_bottom_mm == pytest.approx(TORRENT_HEIGHT_MM) == pytest.approx(530.0)
    # 28.8 mm clearance below the front top bezel / table top underside (647.7)
    assert s.pc_top_clearance_mm == pytest.approx(28.8)
    assert s.height_mm - s.rail_short_mm == pytest.approx(647.7)
    # front opening: 495.3 wide x 609.6 tall; PC 242 wide passes with 243.3 / 10.0 mm side clearance
    assert s.pc_x0_mm - s.rail_short_mm == pytest.approx(243.3)
    assert (s.width_mm - s.rail_short_mm) - s.pc_x1_mm == pytest.approx(10.0)
    assert s.pc_z_bottom_mm - s.rail_short_mm == pytest.approx(50.8)  # above the front bottom horizontal


def test_rack_strips_tapped_8u_geometry():
    s = SIDECAR
    left, right = s.rack_hole_columns_x_mm
    assert (left, right) == pytest.approx((53.1876, 518.3124))
    assert right - left == pytest.approx(465.1248)
    # two narrow 1/4" 6061-T6 strips either side of a 450.0 mm opening
    assert s.rack_plate_mm == pytest.approx(6.35)
    assert s.rack_strip_width_mm == pytest.approx(60.75)  # (571.5 - 450) / 2
    assert s.rack_plate_strip_mm == pytest.approx((60.75, 685.8))
    assert s.rack_plate_opening_x_mm == pytest.approx((60.75, 510.75))
    assert s.rack_opening_width_mm == pytest.approx(450.0)
    assert s.rack_plate_y_mm == pytest.approx((-6.35, 0.0))
    # 8U tapped holes: 24 per strip (48 total), 10-32 UNF tap drill 4.04 mm
    assert RACK_TAPPED_HOLE_MM == pytest.approx(4.0386, abs=1e-4)
    zs = s.rack_hole_z_mm
    assert len(zs) == 24
    assert zs[:3] == pytest.approx([82.55, 98.425, 114.3])  # 76.2 + 6.35 / 22.225 / 38.1
    assert zs[-3:] == pytest.approx([431.8 - 38.1, 431.8 - 22.225, 431.8 - 6.35])
    tapped = rack_plate_tapped_holes_xz(s)
    assert len(tapped) == 48
    for x in (left, right):
        for z in zs:
            assert (x, z) in tapped
    # 5.54 mm of strip inboard of the tapped hole (round, tap drill 4.04)
    assert 60.75 - (left + RACK_TAPPED_HOLE_MM / 2.0) == pytest.approx(5.5431, abs=1e-4)
    # 12 mounting holes: 6 per strip on the rear end-frame slot centres
    bolts = s.rack_plate_bolt_holes_xz_mm
    assert len(bolts) == 12
    assert s.rack_plate_bolt_z_per_strip_mm == pytest.approx((19.05, 150.0, 300.0, 450.0, 600.0, 666.75))
    bxs = [round(x, 4) for x, _z in bolts]
    assert bxs.count(19.05) == 6 and bxs.count(552.45) == 6
    # rack depth: strip mounting face (-6.35) to the PC rear face (761.56) = 767.91 (30.23")
    assert s.rack_depth_mm == pytest.approx(767.91)
    assert s.rack_frame_depth_mm == pytest.approx(685.36)

    # actual solids
    for right_side, (x0, x1), hole_col in (
        (False, (0.0, 60.75), left),
        (True, (510.75, 571.5), right),
    ):
        plate = build_rack_plate(s, right=right_side)
        assert len(plate.solids()) == 1
        bb = plate.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((x0, x1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((-6.35, 0.0), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((0.0, 685.8), abs=TOL)
        corner_loss = (4.0 - math.pi) * 6.0**2
        area = (
            60.75 * 685.8 - corner_loss
            - 24 * math.pi * (RACK_TAPPED_HOLE_MM / 2.0) ** 2
            - 6 * math.pi * 3.3**2
        )
        assert shape_metrics(plate)["volume_mm3"] == pytest.approx(area * 6.35, rel=1e-3)
    assert rack_plate_key(s) == "rack-plate-strip-60.75x685.8x6.35"
    inst = rack_plate_instances(s)
    assert [i.name for i in inst] == ["rack-plate-left", "rack-plate-right"]
    assert all(i.group == "rack_plate" and i.part_key == rack_plate_key(s) for i in inst)


def test_shelf_rail_geometry_and_bolting():
    s = SIDECAR
    # 2" x 2" x 1/8" angle, 28.7" long: strip inner face Y 0 to the mid uprights' front face 728.98
    assert s.shelf_rail_y_mm == pytest.approx((0.0, 728.98))
    assert s.shelf_rail_len_mm == pytest.approx(28.7 * 25.4)
    assert s.shelf_rail_z_mm == pytest.approx((69.85, 120.65))
    assert s.shelf_rail_top_z_mm == pytest.approx(120.65)  # bottom of U1
    assert s.shelf_rail_z_mm[0] > s.rail_short_mm  # clears the bottom horizontals (Z 0..38.1)

    left = build_shelf_rail(s)
    right = build_shelf_rail(s, right=True)
    lb, rb = left.bounding_box(), right.bounding_box()
    assert (lb.min.X, lb.max.X, lb.min.Y, lb.max.Y, lb.min.Z, lb.max.Z) == pytest.approx(
        (38.1, 88.9, 0.0, 728.98, 69.85, 120.65), abs=TOL
    )
    assert (rb.min.X, rb.max.X) == pytest.approx((482.6, 533.4), abs=TOL)
    pts = shelf_rail_section_pts(s)
    assert max(x for x, _ in pts) - min(x for x, _ in pts) == pytest.approx(50.8)
    assert max(z for _, z in pts) - min(z for _, z in pts) == pytest.approx(50.8)
    expected = (50.8**2 - (50.8 - 3.175) ** 2) * 728.98
    assert shape_metrics(left)["volume_mm3"] == pytest.approx(expected, rel=1e-4)
    # bearing under a chassis filling the 450 mm strip opening: 28.15 mm each side
    assert 88.9 - 60.75 == pytest.approx(28.15)
    assert 510.75 - 482.6 == pytest.approx(28.15)
    assert shelf_rail_key(s) == "shelf-rail-angle-2x2x1-8-728.98"
    inst = shelf_rail_instances(s)
    assert [i.name for i in inst] == ["shelf-rail-left", "shelf-rail-right"]
    assert all(i.group == "shelf_rails" for i in inst)


def test_wood_deck_table_top_and_pc_base():
    s = SIDECAR
    # recessed 3/4" table top: top face 0.75" below the top of the frame
    assert (s.table_top_mm, s.table_top_below_top_mm) == pytest.approx((19.05, 19.05))
    assert s.table_top_outer_mm == pytest.approx((495.3, 1229.36))  # 19.5 x 48.4 in
    assert s.table_top_x_mm == pytest.approx((38.1, 533.4))
    assert s.table_top_y_mm == pytest.approx((76.2, 1305.56))
    assert s.table_top_z_mm == pytest.approx((647.7, 666.75))
    assert s.height_mm - s.table_top_z_mm[1] == pytest.approx(19.05)  # 0.75" below top
    assert s.table_top_z_mm[0] == pytest.approx(s.height_mm - s.rail_short_mm)
    top = build_table_top(s)
    assert len(top.solids()) == 1
    bb = top.bounding_box()
    assert (bb.min.X, bb.max.X, bb.min.Y, bb.max.Y, bb.min.Z, bb.max.Z) == pytest.approx(
        (38.1, 533.4, 76.2, 1305.56, 647.7, 666.75), abs=TOL
    )
    assert shape_metrics(top)["volume_mm3"] == pytest.approx(495.3 * 1229.36 * 19.05, rel=1e-4)
    assert table_top_key(s) == "table-top-plywood-495.3x1229.36x19.05"

    # 1/2" plywood PC base shelf: full width under the PC + tongue through the front opening
    assert s.pc_base_mm == pytest.approx(12.7)
    assert s.pc_base_y_mm == pytest.approx((761.56, 1305.56))
    base = build_pc_base_shelf(s)
    assert len(base.solids()) == 1
    bb = base.bounding_box()
    assert (bb.min.X, bb.max.X, bb.min.Y, bb.max.Y, bb.min.Z, bb.max.Z) == pytest.approx(
        (0.0, 571.5, 761.56, 1381.76, 76.2, 88.9), abs=TOL
    )
    expected = (571.5 * 544.0 + 495.3 * 76.2) * 12.7
    assert shape_metrics(base)["volume_mm3"] == pytest.approx(expected, rel=1e-4)
    assert pc_base_key(s) == "pc-base-shelf-plywood-571.5x620.2x12.7"
    inst = wood_panel_instances(s)
    assert [i.name for i in inst] == ["table-top", "pc-base-shelf"]
    assert all(i.group == "wood_panels" for i in inst)


def test_world_placement_beside_the_moving_rig():
    s = SIDECAR
    ox, oy, oz = s.world_origin_mm
    assert (ox, oy, oz) == pytest.approx((-925.0, 148.24, -220.0))  # on the room floor
    # right plexi outer face clears the rig's swept left reach (-325.5) by 25 mm
    assert ox + s.width_mm + s.plexi_mm == pytest.approx(-350.5)
    assert s.rig_swept_left_x_mm - (ox + s.width_mm + s.plexi_mm) == pytest.approx(25.0)
    # at rest: 90.5 mm to the static RS platform footprint (-260), 310.5 mm to the uprights (-40)
    assert (-260.0) - (-350.5) == pytest.approx(s.static_clearance_to_platform_mm) == pytest.approx(90.5)
    assert (-40.0) - (-350.5) == pytest.approx(s.static_clearance_to_chassis_mm) == pytest.approx(310.5)
    # front face (pedal end) flush with the rig's front uprights; strips stick out 6.35 mm at the rear
    assert oy + s.length_mm == pytest.approx(1530.0)
    assert oz == pytest.approx(RIG_FLOOR_Z_MM)
    assert oy - s.rack_plate_mm == pytest.approx(141.89)


def test_1530_profile_is_one_solid_with_six_slots():
    beam = profile_1530(500.0)
    assert len(beam.solids()) == 1
    bb = beam.bounding_box()
    assert (bb.size.X, bb.size.Y, bb.size.Z) == pytest.approx((38.1, 76.2, 500.0), abs=1e-6)
    area = section_area_mm2()
    assert 1800.0 < area < 2000.0
    assert mass_kg_per_m() == pytest.approx(area * 2.70 / 1000.0)


def test_cut_list_has_fourteen_1530_pieces():
    cut = cut_list(SIDECAR)
    assert cut == pytest.approx({1229.36: 4, 571.5: 4, 609.6: 4, 533.4: 2})
    assert sum(cut.values()) == 14
    assert total_extrusion_length_mm(SIDECAR) == pytest.approx(10708.64, abs=0.05)
    keys = [extrusion_key(k) for k in (1229.36, 571.5, 609.6, 533.4)]
    assert keys == [
        "extrusion-1530-1229.36",
        "extrusion-1530-571.5",
        "extrusion-1530-609.6",
        "extrusion-1530-533.4",
    ]
    assert set(frame_unique_parts(SIDECAR)) == set(keys)


def test_frame_instances_counts_and_orientation():
    inst = frame_instances(SIDECAR)
    assert len(inst) == 14
    assert all(i.group == "sidecar_frame" for i in inst)
    keys = Counter(i.part_key for i in inst)
    assert keys == {
        "extrusion-1530-1229.36": 4,
        "extrusion-1530-571.5": 4,
        "extrusion-1530-609.6": 4,
        "extrusion-1530-533.4": 2,
    }

    # 4 long rails: 48.4" long, 1.5" wide (X) x 3.0" tall (Z), between the end frames
    for name, x0, z0 in (
        ("long-rail-bottom-left", 0.0, 0.0),
        ("long-rail-top-left", 0.0, 609.6),
        ("long-rail-bottom-right", 533.4, 0.0),
        ("long-rail-top-right", 533.4, 609.6),
    ):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((x0, x0 + 38.1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((76.2, 1305.56), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((z0, z0 + 76.2), abs=TOL)

    # end-frame horizontals: 22.5" long, 1.5" tall, 3.0" deep
    for face, (y0, y1) in (("back", (0.0, 76.2)), ("front", (1305.56, 1381.76))):
        for row, (z0, z1) in (("bottom", (0.0, 38.1)), ("top", (647.7, 685.8))):
            bb = _inst(inst, f"end-{face}-horizontal-{row}").body.bounding_box()
            assert (bb.min.X, bb.max.X) == pytest.approx((0.0, 571.5), abs=TOL)
            assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
            assert (bb.min.Z, bb.max.Z) == pytest.approx((z0, z1), abs=TOL)

    # corner verticals: butted between the horizontals, 1.5" wide, 3.0" deep, 24.0" tall
    for face, (y0, y1) in (("back", (0.0, 76.2)), ("front", (1305.56, 1381.76))):
        for side, (x0, x1) in (("left", (0.0, 38.1)), ("right", (533.4, 571.5))):
            bb = _inst(inst, f"end-{face}-vertical-{side}").body.bounding_box()
            assert (bb.min.X, bb.max.X) == pytest.approx((x0, x1), abs=TOL)
            assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
            assert (bb.min.Z, bb.max.Z) == pytest.approx((38.1, 647.7), abs=TOL)

    # mid uprights: 21.0" tall, half way along the length, between the long beams (Z 76.2..609.6)
    for side, (x0, x1) in (("left", (0.0, 38.1)), ("right", (533.4, 571.5))):
        bb = _inst(inst, f"mid-upright-{side}").body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((x0, x1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((652.78, 728.98), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((76.2, 609.6), abs=TOL)


def test_frame_assembly_envelope():
    frame = frame_assembly(SIDECAR)
    assert len(frame.solids()) == 14
    bb = frame.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((0.0, 0.0, 0.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((571.5, 1381.76, 685.8), abs=TOL)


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
    assert (rb.min.X, rb.max.X) == pytest.approx((571.5, 574.5), abs=TOL)
    assert (fb.min.X, fb.max.X, fb.min.Y, fb.max.Y, fb.min.Z, fb.max.Z) == pytest.approx(
        (-3.0, 574.5, 1381.76, 1384.76, 40.0, 395.0), abs=TOL
    )

    rows = sorted({round(z, 4) for _, z in side_panel_holes(SIDECAR)})
    assert rows == pytest.approx([57.15, 628.65])
    assert len(side_panel_holes(SIDECAR)) == 8
    cols = sorted({y for y, _ in side_panel_holes(SIDECAR)})
    assert cols == pytest.approx([150.0, 500.0, 850.0, 1200.0])

    front_holes = front_panel_holes(SIDECAR)
    assert len(front_holes) == 4
    assert sorted({x for x, _ in front_holes}) == pytest.approx([19.05, 552.45])
    assert sorted({z for _, z in front_holes}) == pytest.approx([110.0, 330.0])

    expected = ((1381.76 - 20.0) * 630.0 - 8 * math.pi * 3.3**2) * 3.0
    assert shape_metrics(left)["volume_mm3"] == pytest.approx(expected, rel=0.005)
    assert side_panel_key(SIDECAR) == "plexi-panel-side-1361.76x630x3"
    assert front_panel_key(SIDECAR) == "plexi-panel-front-577.5x355x3"

    inst = plexi_instances(SIDECAR)
    assert [i.name for i in inst] == ["plexi-side-left", "plexi-side-right", "plexi-front"]
    assert all(i.group == "sidecar_plexi" for i in inst)


def test_torrent_upright_geometry(world_instances):
    s = SIDECAR
    # case frame origin: PC right face, front face, feet underside (world)
    assert torrent_origin_world(s) == pytest.approx((-401.6, 1453.8, -131.1), abs=TOL)
    (lo, hi) = torrent_bbox_world(s)
    assert lo == pytest.approx((-643.6, 909.8, -131.1), abs=TOL)
    assert hi == pytest.approx((-401.6, 1453.8, 398.9), abs=TOL)
    assert hi[0] - lo[0] == pytest.approx(TORRENT_WIDTH_MM)  # 242 across X
    assert hi[1] - lo[1] == pytest.approx(TORRENT_DEPTH_MM)  # 544 along Y
    assert hi[2] - lo[2] == pytest.approx(TORRENT_HEIGHT_MM)  # 530 tall, feet on
    # actual Torrent bodies fit that bbox exactly
    tor = [i.body.bounding_box() for i in world_instances if i.group.startswith("torrent_")]
    assert min(b.min.X for b in tor) == pytest.approx(-643.6, abs=TOL)
    assert max(b.max.X for b in tor) == pytest.approx(-401.6, abs=TOL)
    assert min(b.min.Y for b in tor) == pytest.approx(909.8, abs=TOL)
    assert max(b.max.Y for b in tor) == pytest.approx(1453.8, abs=TOL)
    assert min(b.min.Z for b in tor) == pytest.approx(-131.1, abs=TOL)
    assert max(b.max.Z for b in tor) == pytest.approx(398.9, abs=TOL)
    # the case front grille is at the front (+Y); the rear panel faces -Y toward the rack bay
    grille = _inst(world_instances, "torrent-front-grille").body.bounding_box()
    assert grille.max.Y == pytest.approx(1453.8, abs=TOL)
    rear = _inst(world_instances, "torrent-chassis-rear-panel").body.bounding_box()
    assert rear.min.Y == pytest.approx(909.8, abs=TOL)
    # top lid / I-O up: the top I/O module sits at the top of the case (world Z 398.9)
    io = _inst(world_instances, "torrent-io-module").body.bounding_box()
    assert io.max.Z == pytest.approx(398.9, abs=TOL)
    # the 4 feet are installed (bottom at the base shelf, world Z -131.1)
    feet = [i for i in world_instances if i.part_key == "foot"]
    assert len(feet) == 4
    assert all(f.body.bounding_box().min.Z == pytest.approx(-131.1, abs=TOL) for f in feet)


def test_torrent_instances_groups_and_glass(world_instances):
    groups = Counter(i.group for i in world_instances)
    assert groups == {
        "sidecar_frame": 14,
        "rack_plate": 2,
        "shelf_rails": 2,
        "sidecar_plexi": 3,
        "wood_panels": 2,
        "torrent_body": 25,
        "torrent_glass": 2,
    }
    assert len(world_instances) == 50
    glass = [i for i in world_instances if i.group == "torrent_glass"]
    assert all(i.part_key == "glass-panel" for i in glass)
    xs = sorted((round(i.body.bounding_box().min.X, 3), round(i.body.bounding_box().max.X, 3)) for i in glass)
    # the two glass side panels: right side (case left panel) at world X -405.6..-401.6 (toward the clear right
    # sidecar panel), left side (case right panel) at world X -643.6..-639.6
    assert xs[0] == pytest.approx((-643.6, -639.6), abs=TOL)
    assert xs[1] == pytest.approx((-405.6, -401.6), abs=TOL)


def test_world_assembly_envelope(world_instances):
    asm = Compound(children=[i.body for i in world_instances], label="sim-rig-sidecar")
    bb = asm.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((-928.0, 141.89, -220.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((-350.5, 1533.0, 465.8), abs=TOL)
