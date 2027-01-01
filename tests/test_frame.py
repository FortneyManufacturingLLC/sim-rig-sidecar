# SPDX-License-Identifier: GPL-3.0-only
"""Geometry and layout checks for the Sim-Rig-Sidecar v0.4 narrow frame, angle rack rails, plexi, slide rails and footless Torrent."""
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
from sim_rig_sidecar.rack_rails import (
    RACK_RAIL_KEY,
    build_rack_rail,
    rack_rail_hole_centres_z,
    rack_rail_instances,
    rack_rail_key,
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
    assert s.width_mm == pytest.approx(23.5 * 25.4)  # 596.9 (narrowed from 26.0")
    assert s.inner_width_mm == pytest.approx(520.7)  # 20.5" clear between the verticals
    assert s.rail_short_mm == pytest.approx(38.1) and s.rail_long_mm == pytest.approx(76.2)
    # 12U between the bottom and top long beams: 76.2 + 533.4 + 76.2 = 685.8 (27.0")
    assert s.u_stack_mm == pytest.approx(12 * 44.45)  # 533.4
    assert s.rack_z0_mm == pytest.approx(76.2)
    assert s.rack_z1_mm == pytest.approx(609.6)
    assert s.rack_rail_len_mm == pytest.approx(533.4)
    assert s.height_mm == pytest.approx(685.8)
    assert s.end_vertical_len_mm == pytest.approx(24.0 * 25.4)  # 609.6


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
    # centred across the 520.7 mm opening, 3.35 mm clear of the verticals on each side
    assert s.pc_x0_mm == pytest.approx(41.45) and s.pc_x1_mm == pytest.approx(555.45)
    assert s.pc_x1_mm - s.pc_x0_mm == pytest.approx(TORRENT_FOOTLESS_ACROSS_MM)  # 514 across X
    assert s.front_opening_clearance_x_mm == pytest.approx(3.35)
    assert s.pc_x0_mm - s.rail_short_mm == pytest.approx(3.35)
    assert s.width_mm - s.rail_short_mm - s.pc_x1_mm == pytest.approx(3.35)
    # v0.3: pushed all the way forward - the rear face is flush with the front face
    assert s.pc_rear_flush is True
    assert s.pc_y1_mm == pytest.approx(s.length_mm) == pytest.approx(1381.76)
    assert s.pc_y0_mm == pytest.approx(1381.76 - TORRENT_DEPTH_MM) == pytest.approx(837.76)
    assert s.pc_y1_mm - s.pc_y0_mm == pytest.approx(TORRENT_DEPTH_MM)
    assert s.pc_z_top_mm - s.pc_z_bottom_mm == pytest.approx(TORRENT_WIDTH_MM)
    # rack bay flush against the PC inner face
    assert s.rack_y1_mm == pytest.approx(s.pc_y0_mm)
    assert s.rack_to_pc_gap_mm == pytest.approx(0.0)
    # feet on: 530 mm across, does not fit the 23.5" frame opening
    feet = SidecarSpec(pc_feet_installed=True)
    assert feet.pc_across_mm == pytest.approx(530.0)
    assert feet.pc_case_origin_offset_mm == pytest.approx(0.0)
    assert feet.front_opening_clearance_x_mm == pytest.approx((520.7 - 530.0) / 2.0)  # -4.65 mm


def test_rack_hole_columns_are_eia_310_and_bay_runs_to_the_pc():
    s = SIDECAR
    assert s.rack_hole_columns_mm == pytest.approx(465.1248)
    left, right = s.rack_hole_columns_x_mm
    assert left == pytest.approx(65.8876) and right == pytest.approx(531.0124)
    assert right - left == pytest.approx(465.1248)
    assert (left + right) / 2.0 == pytest.approx(s.width_mm / 2.0)
    # angle rack rails: 450 mm standard clear opening, 2" legs all on the same 50.8 mm stock
    assert s.rack_clear_opening_mm == pytest.approx(450.0)
    out_l, out_r = s.rack_rail_outboard_edge_x_mm
    in_l, in_r = s.rack_rail_inboard_edge_x_mm
    assert (out_l, in_l) == pytest.approx((22.65, 73.45), abs=1e-6)
    assert (in_r, out_r) == pytest.approx((523.45, 574.25), abs=1e-6)
    assert in_r - in_l == pytest.approx(450.0)
    assert in_l - out_l == pytest.approx(50.8) and out_r - in_r == pytest.approx(50.8)
    assert s.rack_rail_hole_x_from_bend_mm == pytest.approx(43.2376, abs=1e-6)
    assert out_l + s.rack_rail_hole_x_from_bend_mm == pytest.approx(left)
    assert out_r - s.rack_rail_hole_x_from_bend_mm == pytest.approx(right)
    assert s.rack_rail_beam_overlap_mm == pytest.approx(15.45, abs=1e-6)  # 38.1 - 22.65
    assert out_l < s.rail_short_mm and out_r > s.width_mm - s.rail_short_mm
    # bay: back end-frame inner face (76.2) to the PC inner face (837.76) = 30.0"
    assert s.rack_depth_mm == pytest.approx(761.56)
    assert (s.rack_y0_mm, s.rack_y1_mm) == pytest.approx((76.2, 837.76))
    assert s.rack_rail_size_mm == pytest.approx(50.8)
    assert s.rack_rail_thickness_mm == pytest.approx(3.175)
    # 19" equipment panel fits inside the 20.5" clear width between the long beams
    assert s.inner_width_mm - 19.0 * 25.4 == pytest.approx(38.1)  # 1.5" total, 0.75" each side


def test_world_placement_beside_the_moving_rig():
    s = SIDECAR
    ox, oy, oz = s.world_origin_mm
    assert (ox, oy, oz) == pytest.approx((-935.4, 148.24, -220.0))  # on the room floor
    # right plexi outer face clears the rig's swept left reach (-325.5) by 10 mm
    assert ox + s.width_mm + s.plexi_mm == pytest.approx(-335.5)
    assert s.rig_swept_left_x_mm - (ox + s.width_mm + s.plexi_mm) == pytest.approx(10.0)
    # at rest: 75.5 mm to the static RS platform footprint (-260), 295.5 mm to the uprights (-40)
    assert (-260.0) - (-335.5) == pytest.approx(s.static_clearance_to_platform_mm) == pytest.approx(75.5)
    assert (-40.0) - (-335.5) == pytest.approx(s.static_clearance_to_chassis_mm) == pytest.approx(295.5)
    # front face (pedal end) flush with the rig's front uprights
    assert oy + s.length_mm == pytest.approx(1530.0)
    assert oz == pytest.approx(RIG_FLOOR_Z_MM)


def test_1530_profile_is_one_solid_with_six_slots():
    beam = profile_1530(500.0)
    assert len(beam.solids()) == 1
    bb = beam.bounding_box()
    assert (bb.size.X, bb.size.Y, bb.size.Z) == pytest.approx((38.1, 76.2, 500.0), abs=1e-6)
    area = section_area_mm2()
    assert 1800.0 < area < 2000.0  # simplified section, ~1899 mm^2
    assert mass_kg_per_m() == pytest.approx(area * 2.70 / 1000.0)


def test_cut_list_has_twelve_1530_pieces():
    cut = cut_list(SIDECAR)
    assert cut == pytest.approx({1229.36: 4, 596.9: 4, 609.6: 4})
    assert sum(cut.values()) == 12
    assert total_extrusion_length_mm(SIDECAR) == pytest.approx(9743.44, abs=0.05)
    keys = [extrusion_key(k) for k in (1229.36, 596.9, 609.6)]
    assert keys == [
        "extrusion-1530-1229.36",
        "extrusion-1530-596.9",
        "extrusion-1530-609.6",
    ]
    parts = frame_unique_parts(SIDECAR)
    assert set(parts) == set(keys)


def test_frame_instances_counts_and_orientation():
    inst = frame_instances(SIDECAR)
    assert len(inst) == 12
    assert all(i.group == "sidecar_frame" for i in inst)
    keys = Counter(i.part_key for i in inst)
    assert keys == {
        "extrusion-1530-1229.36": 4,
        "extrusion-1530-596.9": 4,
        "extrusion-1530-609.6": 4,
    }

    # 4 long rails: 48.4" long, 1.5" wide (X) x 3.0" tall (Z), between the end frames
    for name, x0, z0 in (
        ("long-rail-bottom-left", 0.0, 0.0),
        ("long-rail-top-left", 0.0, 609.6),
        ("long-rail-bottom-right", 558.8, 0.0),
        ("long-rail-top-right", 558.8, 609.6),
    ):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((x0, x0 + 38.1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((76.2, 1305.56), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((z0, z0 + 76.2), abs=TOL)

    # end-frame horizontals: 23.5" long, 1.5" tall, 3.0" deep
    for face, (y0, y1) in (("back", (0.0, 76.2)), ("front", (1305.56, 1381.76))):
        for row, (z0, z1) in (("bottom", (0.0, 38.1)), ("top", (647.7, 685.8))):
            bb = _inst(inst, f"end-{face}-horizontal-{row}").body.bounding_box()
            assert (bb.min.X, bb.max.X) == pytest.approx((0.0, 596.9), abs=TOL)
            assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
            assert (bb.min.Z, bb.max.Z) == pytest.approx((z0, z1), abs=TOL)

    # corner verticals: butted between the horizontals, 1.5" wide, 3.0" deep, 24.0" tall
    for face, (y0, y1) in (("back", (0.0, 76.2)), ("front", (1305.56, 1381.76))):
        for side, (x0, x1) in (("left", (0.0, 38.1)), ("right", (558.8, 596.9))):
            bb = _inst(inst, f"end-{face}-vertical-{side}").body.bounding_box()
            assert (bb.min.X, bb.max.X) == pytest.approx((x0, x1), abs=TOL)
            assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
            assert (bb.min.Z, bb.max.Z) == pytest.approx((38.1, 647.7), abs=TOL)


def test_frame_assembly_envelope():
    frame = frame_assembly(SIDECAR)
    assert len(frame.solids()) == 12
    bb = frame.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((0.0, 0.0, 0.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((596.9, 1381.76, 685.8), abs=TOL)


def test_rack_rails_geometry():
    s = SIDECAR
    rail = build_rack_rail(s)
    assert len(rail.solids()) == 1
    bb = rail.bounding_box()
    # 2" x 2" x 1/8" angle in its local frame: bend at x = y = 0, legs along +X and +Y
    assert (bb.min.X, bb.max.X) == pytest.approx((0.0, 50.8), abs=TOL)
    assert (bb.min.Y, bb.max.Y) == pytest.approx((0.0, 50.8), abs=TOL)
    assert (bb.min.Z, bb.max.Z) == pytest.approx((0.0, 533.4), abs=TOL)

    # 36 square holes, 3 per U on the EIA pattern, symmetric about mid-height
    zs = rack_rail_hole_centres_z(s)
    assert len(zs) == 36
    assert zs[:3] == pytest.approx([6.35, 22.225, 38.1])
    assert zs[-3:] == pytest.approx([533.4 - 38.1, 533.4 - 22.225, 533.4 - 6.35])

    # volume: 2" x 2" x 1/8" angle (312.5 mm^2) x 533.4 mm minus 36 rounded-square holes
    hole = 9.5
    hole_area = hole * hole - (4.0 - math.pi) * 1.2**2
    expected = (50.8**2 - (50.8 - 3.175) ** 2) * 533.4 - 36 * hole_area * 3.175
    assert shape_metrics(rail)["volume_mm3"] == pytest.approx(expected, rel=1e-4)
    assert rack_rail_key() == "rack-rail-angle-2x2x1-8-533.4"
    assert RACK_RAIL_KEY == rack_rail_key()

    inst = rack_rail_instances(s)
    assert [i.name for i in inst] == [
        "rack-rail-back-left",
        "rack-rail-back-right",
        "rack-rail-pc-left",
        "rack-rail-pc-right",
    ]
    assert all(i.group == "rack_rails" and i.part_key == RACK_RAIL_KEY for i in inst)
    boxes = {i.name: i.body.bounding_box() for i in inst}
    # back pair: hole face flush with the back end-frame inner face (Y 76.2), flange into the bay
    for side, (x0, x1) in (("left", (22.65, 73.45)), ("right", (523.45, 574.25))):
        b = boxes[f"rack-rail-back-{side}"]
        assert (b.min.X, b.max.X) == pytest.approx((x0, x1), abs=TOL)
        assert (b.min.Y, b.max.Y) == pytest.approx((76.2, 127.0), abs=TOL)
        assert (b.min.Z, b.max.Z) == pytest.approx((76.2, 609.6), abs=TOL)
    # PC-side pair: outer rail face flush with the PC inner face (Y 837.76), flange toward the bay
    for side, (x0, x1) in (("left", (22.65, 73.45)), ("right", (523.45, 574.25))):
        b = boxes[f"rack-rail-pc-{side}"]
        assert (b.min.X, b.max.X) == pytest.approx((x0, x1), abs=TOL)
        assert (b.min.Y, b.max.Y) == pytest.approx((786.96, 837.76), abs=TOL)
        assert (b.min.Z, b.max.Z) == pytest.approx((76.2, 609.6), abs=TOL)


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
    assert (rb.min.X, rb.max.X) == pytest.approx((596.9, 599.9), abs=TOL)
    assert (fb.min.X, fb.max.X, fb.min.Y, fb.max.Y, fb.min.Z, fb.max.Z) == pytest.approx(
        (-3.0, 599.9, 1381.76, 1384.76, 40.0, 395.0), abs=TOL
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
    assert sorted({x for x, _ in front_holes}) == pytest.approx([19.05, 577.85])
    assert sorted({z for _, z in front_holes}) == pytest.approx([110.0, 330.0])
    assert all(38.1 < z < 647.7 for _, z in front_holes)  # on the front verticals' faces
    assert all(z < 395.0 for _, z in front_holes)

    # volume sanity: panel area minus holes times 3 mm
    expected = ((1381.76 - 20.0) * 630.0 - 8 * math.pi * 3.3**2) * 3.0
    assert shape_metrics(left)["volume_mm3"] == pytest.approx(expected, rel=0.005)
    assert side_panel_key(SIDECAR) == "plexi-panel-side-1361.76x630x3"
    assert front_panel_key(SIDECAR) == "plexi-panel-front-602.9x355x3"

    inst = plexi_instances(SIDECAR)
    assert [i.name for i in inst] == ["plexi-side-left", "plexi-side-right", "plexi-front"]
    assert all(i.group == "sidecar_plexi" for i in inst)


def test_slide_rail_angles():
    left = build_slide_rail(SIDECAR)
    right = build_slide_rail(SIDECAR, right=True)
    lb, rb = left.bounding_box(), right.bounding_box()
    assert (lb.min.X, lb.max.X, lb.min.Y, lb.max.Y, lb.min.Z, lb.max.Z) == pytest.approx(
        (38.1, 88.9, 837.76, 1381.76, 354.9, 405.7), abs=TOL
    )
    assert (rb.min.X, rb.max.X) == pytest.approx((508.0, 558.8), abs=TOL)  # 596.9 - 38.1 - 50.8
    assert (rb.min.Y, rb.max.Y) == pytest.approx((837.76, 1381.76), abs=TOL)
    # flange top flush with the PC underside; rail runs flush from the PC inner face to the front face
    assert lb.max.Z == pytest.approx(SIDECAR.pc_z_bottom_mm) == pytest.approx(405.7)
    assert lb.max.Y == pytest.approx(SIDECAR.length_mm) == pytest.approx(1381.76)
    # bearing under the footless PC's long edges: 47.45 mm each side
    assert 88.9 - SIDECAR.pc_x0_mm == pytest.approx(47.45)
    assert SIDECAR.pc_x1_mm - 508.0 == pytest.approx(47.45)
    # 2" x 2" x 1/8" angle section: 312.5 mm^2, 544 mm long
    pts = slide_rail_section_pts(SIDECAR)
    assert max(x for x, _ in pts) - min(x for x, _ in pts) == pytest.approx(50.8)
    assert max(z for _, z in pts) - min(z for _, z in pts) == pytest.approx(50.8)
    expected = (50.8**2 - (50.8 - 3.175) ** 2) * 544.0  # 312.5 mm^2 x 544 mm
    assert shape_metrics(left)["volume_mm3"] == pytest.approx(expected, rel=1e-4)
    assert len(left.solids()) == 1
    assert slide_rail_key(SIDECAR) == "slide-rail-angle-2x2x1-8-544"
    inst = slide_rail_instances(SIDECAR)
    assert [i.name for i in inst] == ["slide-rail-left", "slide-rail-right"]
    assert all(i.group == "slide_rails" for i in inst)


def test_torrent_inside_at_top_geometry_footless_flush_with_front():
    s = SIDECAR
    origin = torrent_origin_world(s)
    # case-frame origin sits 16 mm outboard of the PC's left face (front grille is the lowest material)
    assert origin == pytest.approx((-909.95, 986.0, 427.7), abs=TOL)
    (lo, hi) = torrent_bbox_world(s)
    assert lo == pytest.approx((-893.95, 986.0, 185.7), abs=TOL)
    assert hi == pytest.approx((-379.95, 1530.0, 427.7), abs=TOL)
    assert hi[0] - lo[0] == pytest.approx(TORRENT_FOOTLESS_ACROSS_MM)  # 514 across the frame (X)
    assert hi[1] - lo[1] == pytest.approx(TORRENT_DEPTH_MM)  # 544 along the frame (Y)
    assert hi[2] - lo[2] == pytest.approx(TORRENT_WIDTH_MM)  # 242 tall (Z), inside the frame
    # top face 1.5" below the top of the frame (local frame); bottom on the slide rails
    assert s.pc_z_top_mm == pytest.approx(647.7)
    assert hi[2] == pytest.approx(s.pc_z_top_mm + RIG_FLOOR_Z_MM)
    assert lo[2] == pytest.approx(s.pc_z_bottom_mm + RIG_FLOOR_Z_MM)
    # inside the frame: 3.35 mm clear of the verticals on both sides
    assert lo[0] - (s.world_origin_mm[0] + s.rail_short_mm) == pytest.approx(3.35)
    assert (s.world_origin_mm[0] + s.width_mm - s.rail_short_mm) - hi[0] == pytest.approx(3.35)
    # rear (I/O) face flush with the sidecar front face; rack bay flush with the PC inner face
    assert hi[1] == pytest.approx(s.world_origin_mm[1] + s.length_mm)
    assert s.rack_y1_mm == pytest.approx(s.pc_y0_mm)


def test_torrent_instances_orientation_and_glass_up(world_instances):
    groups = Counter(i.group for i in world_instances)
    assert groups == {
        "sidecar_frame": 12,
        "rack_rails": 4,
        "sidecar_plexi": 3,
        "slide_rails": 2,
        "torrent_body": 21,
        "torrent_glass": 2,
    }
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
    assert io.max.X == pytest.approx(-379.95, abs=TOL)
    # case rear (+Y case -> +Y world) flush with the front face (slides out the front)
    rear_panel = _inst(world_instances, "torrent-chassis-rear-panel").body.bounding_box()
    assert rear_panel.max.Y == pytest.approx(1530.0, abs=TOL)
    # case front grille / badge faces the rack bay (low world Y)
    badge = _inst(world_instances, "torrent-badge").body.bounding_box()
    assert badge.min.Y == pytest.approx(986.0, abs=TOL)

    # the actual Torrent bodies fit the declared footless bbox exactly (X 514 mm)
    tor = [i.body.bounding_box() for i in world_instances if i.group.startswith("torrent_")]
    assert min(b.min.X for b in tor) == pytest.approx(-893.95, abs=TOL)
    assert max(b.max.X for b in tor) == pytest.approx(-379.95, abs=TOL)
    assert min(b.min.Y for b in tor) == pytest.approx(986.0, abs=TOL)
    assert max(b.max.Y for b in tor) == pytest.approx(1530.0, abs=TOL)


def test_world_assembly_envelope(world_instances):
    asm = Compound(children=[i.body for i in world_instances], label="sim-rig-sidecar")
    bb = asm.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((-938.4, 148.24, -220.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((-335.5, 1533.0, 465.8), abs=TOL)
