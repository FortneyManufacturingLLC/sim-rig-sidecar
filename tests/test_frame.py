# SPDX-License-Identifier: GPL-3.0-only
"""Geometry and layout checks for the Sim-Rig-Sidecar v0.2 frame, plexi, rails and Torrent."""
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
    assert s.width_mm == pytest.approx(26.0 * 25.4)  # 660.4
    assert s.inner_width_mm == pytest.approx(584.2)  # 23.0"
    assert s.rail_short_mm == pytest.approx(38.1) and s.rail_long_mm == pytest.approx(76.2)
    # 12U between the flat rack rails: 38.1 + 533.4 + 38.1 + 76.2 = 685.8 (27.0")
    assert s.u_stack_mm == pytest.approx(12 * 44.45)  # 533.4
    assert s.z_rack_bottom_top_mm == pytest.approx(38.1)
    assert s.z_rack_top_bottom_mm == pytest.approx(571.5)
    assert s.z_rack_top_top_mm == pytest.approx(609.6)
    assert s.height_mm == pytest.approx(685.8)
    assert s.end_vertical_len_mm == pytest.approx(24.0 * 25.4)  # 609.6


def test_pc_inside_at_top_geometry():
    s = SIDECAR
    assert s.pc_top_below_top_mm == pytest.approx(38.1)  # 1.5" from the very top
    assert s.pc_z_top_mm == pytest.approx(685.8 - 38.1) == pytest.approx(647.7)
    assert s.pc_z_bottom_mm == pytest.approx(647.7 - 242.0) == pytest.approx(405.7)
    # centred across the opening, 27.1 mm clear of the verticals on each side
    assert s.pc_x0_mm == pytest.approx(65.2) and s.pc_x1_mm == pytest.approx(595.2)
    assert s.pc_x1_mm - s.pc_x0_mm == pytest.approx(TORRENT_HEIGHT_MM)  # 530 across X
    assert s.front_opening_clearance_x_mm == pytest.approx(27.1)
    assert s.pc_x0_mm - s.rail_short_mm == pytest.approx(27.1)
    assert s.width_mm - s.rail_short_mm - s.pc_x1_mm == pytest.approx(27.1)
    # rear face flush with the inner face of the front end frame
    assert s.pc_y1_mm == pytest.approx(s.length_mm - 76.2) == pytest.approx(1305.56)
    assert s.pc_y0_mm == pytest.approx(761.56)
    assert s.pc_y1_mm - s.pc_y0_mm == pytest.approx(TORRENT_DEPTH_MM)
    assert s.pc_z_top_mm - s.pc_z_bottom_mm == pytest.approx(TORRENT_WIDTH_MM)
    assert s.pc_y0_mm > s.rack_y1_mm
    assert s.rack_to_pc_gap_mm == pytest.approx(75.76)


def test_rack_hole_columns_are_eia_310():
    s = SIDECAR
    assert s.rack_hole_columns_mm == pytest.approx(465.1248)
    left, right = s.rack_post_centres_x_mm
    assert right - left == pytest.approx(465.1248)
    assert (left + right) / 2.0 == pytest.approx(s.width_mm / 2.0)
    # rack posts fit well inside the long rails in the 26" wide frame
    assert left - 19.05 > s.rail_short_mm
    assert right + 19.05 < s.width_mm - s.rail_short_mm
    assert s.rack_depth_mm == pytest.approx(609.6)  # 24.0"
    assert (s.rack_y0_mm, s.rack_y1_mm) == pytest.approx((76.2, 685.8))


def test_world_placement_beside_the_rig():
    s = SIDECAR
    ox, oy, oz = s.world_origin_mm
    assert (ox, oy, oz) == pytest.approx((-731.4, 148.24, 0.0))
    # right plexi outer face sits 25 mm from the rig's leftmost floor body (-43)
    assert ox + s.width_mm + s.plexi_mm == pytest.approx(-68.0)
    assert (-43.0) - (ox + s.width_mm + s.plexi_mm) == pytest.approx(s.gap_to_rig_mm)
    # front face (pedal end) flush with the rig's front uprights
    assert oy + s.length_mm == pytest.approx(1530.0)


def test_1530_profile_is_one_solid_with_six_slots():
    beam = profile_1530(500.0)
    assert len(beam.solids()) == 1
    bb = beam.bounding_box()
    assert (bb.size.X, bb.size.Y, bb.size.Z) == pytest.approx((38.1, 76.2, 500.0), abs=1e-6)
    area = section_area_mm2()
    assert 1800.0 < area < 2000.0  # simplified section, ~1899 mm^2
    assert mass_kg_per_m() == pytest.approx(area * 2.70 / 1000.0)


def test_cut_list_has_twenty_1530_pieces():
    cut = cut_list(SIDECAR)
    assert cut == pytest.approx({1229.36: 4, 660.4: 6, 609.6: 4, 533.4: 4, 584.2: 2})
    assert sum(cut.values()) == 20
    assert total_extrusion_length_mm(SIDECAR) == pytest.approx(14620.24, abs=0.05)
    keys = [extrusion_key(k) for k in (1229.36, 660.4, 609.6, 533.4, 584.2)]
    assert keys == [
        "extrusion-1530-1229.36",
        "extrusion-1530-660.4",
        "extrusion-1530-609.6",
        "extrusion-1530-533.4",
        "extrusion-1530-584.2",
    ]
    parts = frame_unique_parts(SIDECAR)
    assert set(parts) == set(keys)


def test_frame_instances_counts_and_orientation():
    inst = frame_instances(SIDECAR)
    assert len(inst) == 20
    assert all(i.group == "sidecar_frame" for i in inst)
    keys = Counter(i.part_key for i in inst)
    assert keys == {
        "extrusion-1530-1229.36": 4,
        "extrusion-1530-660.4": 6,
        "extrusion-1530-609.6": 4,
        "extrusion-1530-533.4": 4,
        "extrusion-1530-584.2": 2,
    }

    # 4 long rails: 48.4" long, 1.5" wide (X) x 3.0" tall (Z), between the end frames
    for name, x0, z0 in (
        ("long-rail-bottom-left", 0.0, 0.0),
        ("long-rail-top-left", 0.0, 609.6),
        ("long-rail-bottom-right", 622.3, 0.0),
        ("long-rail-top-right", 622.3, 609.6),
    ):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((x0, x0 + 38.1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((76.2, 1305.56), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((z0, z0 + 76.2), abs=TOL)

    # end-frame horizontals: 26.0" long, 1.5" tall, 3.0" deep
    for face, (y0, y1) in (("back", (0.0, 76.2)), ("front", (1305.56, 1381.76))):
        for row, (z0, z1) in (("bottom", (0.0, 38.1)), ("top", (647.7, 685.8))):
            bb = _inst(inst, f"end-{face}-horizontal-{row}").body.bounding_box()
            assert (bb.min.X, bb.max.X) == pytest.approx((0.0, 660.4), abs=TOL)
            assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
            assert (bb.min.Z, bb.max.Z) == pytest.approx((z0, z1), abs=TOL)

    # corner verticals: butted between the horizontals, 1.5" wide, 3.0" deep, 24.0" tall
    for face, (y0, y1) in (("back", (0.0, 76.2)), ("front", (1305.56, 1381.76))):
        for side, (x0, x1) in (("left", (0.0, 38.1)), ("right", (622.3, 660.4))):
            bb = _inst(inst, f"end-{face}-vertical-{side}").body.bounding_box()
            assert (bb.min.X, bb.max.X) == pytest.approx((x0, x1), abs=TOL)
            assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
            assert (bb.min.Z, bb.max.Z) == pytest.approx((38.1, 647.7), abs=TOL)


def test_rack_members():
    inst = frame_instances(SIDECAR)
    # rack top rails: full width 26.0", flat 1.5" tall, under the top long rails
    for name, (y0, y1) in (("rack-top-rail-rear", (76.2, 152.4)), ("rack-top-rail-front", (609.6, 685.8))):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((0.0, 660.4), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((571.5, 609.6), abs=TOL)
    # rack bottom rails: 23.0" inner width, flat 1.5" tall, between the bottom long rails
    for name in ("rack-bottom-rail-rear", "rack-bottom-rail-front"):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((38.1, 622.3), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((0.0, 38.1), abs=TOL)
    # rack posts: 4 verticals 1.5" wide x 3.0" deep x 21.0" tall at the EIA columns
    left_c, right_c = SIDECAR.rack_post_centres_x_mm
    for row, (y0, y1) in (("rear", (76.2, 152.4)), ("front", (609.6, 685.8))):
        for side, xc in (("left", left_c), ("right", right_c)):
            bb = _inst(inst, f"rack-post-{row}-{side}").body.bounding_box()
            assert (bb.min.X, bb.max.X) == pytest.approx((xc - 19.05, xc + 19.05), abs=TOL)
            assert (bb.min.Y, bb.max.Y) == pytest.approx((y0, y1), abs=TOL)
            assert (bb.min.Z, bb.max.Z) == pytest.approx((38.1, 571.5), abs=TOL)


def test_frame_assembly_envelope():
    frame = frame_assembly(SIDECAR)
    assert len(frame.solids()) == 20
    bb = frame.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((0.0, 0.0, 0.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((660.4, 1381.76, 685.8), abs=TOL)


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
    assert (rb.min.X, rb.max.X) == pytest.approx((660.4, 663.4), abs=TOL)
    assert (fb.min.X, fb.max.X, fb.min.Y, fb.max.Y, fb.min.Z, fb.max.Z) == pytest.approx(
        (-3.0, 663.4, 1381.76, 1384.76, 40.0, 395.0), abs=TOL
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
    assert sorted({x for x, _ in front_holes}) == pytest.approx([19.05, 641.35])
    assert sorted({z for _, z in front_holes}) == pytest.approx([110.0, 330.0])
    assert all(38.1 < z < 647.7 for _, z in front_holes)  # on the front verticals' faces
    assert all(z < 395.0 for _, z in front_holes)

    # volume sanity: panel area minus holes times 3 mm
    expected = ((1381.76 - 20.0) * 630.0 - 8 * math.pi * 3.3**2) * 3.0
    assert shape_metrics(left)["volume_mm3"] == pytest.approx(expected, rel=0.005)
    assert side_panel_key(SIDECAR) == "plexi-panel-side-1361.76x630x3"
    assert front_panel_key(SIDECAR) == "plexi-panel-front-666.4x355x3"

    inst = plexi_instances(SIDECAR)
    assert [i.name for i in inst] == ["plexi-side-left", "plexi-side-right", "plexi-front"]
    assert all(i.group == "sidecar_plexi" for i in inst)


def test_slide_rail_angles():
    left = build_slide_rail(SIDECAR)
    right = build_slide_rail(SIDECAR, right=True)
    lb, rb = left.bounding_box(), right.bounding_box()
    assert (lb.min.X, lb.max.X, lb.min.Y, lb.max.Y, lb.min.Z, lb.max.Z) == pytest.approx(
        (38.1, 88.9, 740.0, 1360.0, 354.9, 405.7), abs=TOL
    )
    assert (rb.min.X, rb.max.X) == pytest.approx((571.5, 622.3), abs=TOL)
    # flange top flush with the PC underside
    assert lb.max.Z == pytest.approx(SIDECAR.pc_z_bottom_mm) == pytest.approx(405.7)
    # bearing under the PC's long edges: 23.7 mm each side
    assert 88.9 - SIDECAR.pc_x0_mm == pytest.approx(23.7)
    assert SIDECAR.pc_x1_mm - 571.5 == pytest.approx(23.7)
    # 2" x 2" x 1/8" angle section: 312.5 mm^2, 620 mm long
    pts = slide_rail_section_pts(SIDECAR)
    # true 2" x 2" x 1/8" angle: 50.8 mm overall in X and Z, flange top flush with the PC
    pts = slide_rail_section_pts(SIDECAR)
    assert max(x for x, _ in pts) - min(x for x, _ in pts) == pytest.approx(50.8)
    assert max(z for _, z in pts) - min(z for _, z in pts) == pytest.approx(50.8)
    expected = (50.8**2 - (50.8 - 3.175) ** 2) * 620.0  # 312.5 mm^2 x 620 mm
    assert shape_metrics(left)["volume_mm3"] == pytest.approx(expected, rel=1e-4)
    assert len(left.solids()) == 1
    assert slide_rail_key(SIDECAR) == "slide-rail-angle-2x2x1-8-620"
    inst = slide_rail_instances(SIDECAR)
    assert [i.name for i in inst] == ["slide-rail-left", "slide-rail-right"]
    assert all(i.group == "slide_rails" for i in inst)


def test_torrent_inside_at_top_geometry():
    s = SIDECAR
    origin = torrent_origin_world(s)
    assert origin == pytest.approx((-666.2, 909.8, 647.7), abs=TOL)
    (lo, hi) = torrent_bbox_world(s)
    assert lo == pytest.approx((-666.2, 909.8, 405.7), abs=TOL)
    assert hi == pytest.approx((-136.2, 1453.8, 647.7), abs=TOL)
    assert hi[0] - lo[0] == pytest.approx(TORRENT_HEIGHT_MM)  # 530 across the frame (X)
    assert hi[1] - lo[1] == pytest.approx(TORRENT_DEPTH_MM)  # 544 along the frame (Y)
    assert hi[2] - lo[2] == pytest.approx(TORRENT_WIDTH_MM)  # 242 tall (Z), inside the frame
    # top face 1.5" below the top of the frame; bottom on the slide rails
    assert s.height_mm - hi[2] == pytest.approx(38.1)
    assert lo[2] == pytest.approx(s.pc_z_bottom_mm)
    # inside the frame: clear of the long rails / verticals on both sides
    assert s.world_origin_mm[0] + s.rail_short_mm < lo[0]
    assert hi[0] < s.world_origin_mm[0] + s.width_mm - s.rail_short_mm
    # rear face flush with the inner face of the front end frame
    assert hi[1] == pytest.approx(s.world_origin_mm[1] + s.length_mm - 76.2)


def test_torrent_instances_orientation_and_glass_up(world_instances):
    groups = Counter(i.group for i in world_instances)
    assert groups == {
        "sidecar_frame": 20,
        "sidecar_plexi": 3,
        "slide_rails": 2,
        "torrent_body": 25,
        "torrent_glass": 2,
    }
    glass = [i for i in world_instances if i.group == "torrent_glass"]
    assert all(i.part_key == "glass-panel" for i in glass)
    zs = sorted((i.body.bounding_box().min.Z, i.body.bounding_box().max.Z) for i in glass)
    # left glass panel up (top 4 mm), right glass panel down on the slide rails
    assert zs[0] == pytest.approx((405.7, 409.7), abs=TOL)
    assert zs[1] == pytest.approx((643.7, 647.7), abs=TOL)

    # top panel I/O controls (+Z case -> +X world) face the rig
    io = _inst(world_instances, "torrent-io-module").body.bounding_box()
    assert io.max.X == pytest.approx(-136.2, abs=TOL)
    assert io.min.X > -150.0
    # case rear (+Y case -> +Y world) sits at the front opening (slides out the front)
    rear_panel = _inst(world_instances, "torrent-chassis-rear-panel").body.bounding_box()
    assert rear_panel.max.Y == pytest.approx(1453.8, abs=TOL)
    # case front grille / badge faces the rack bay (low world Y)
    badge = _inst(world_instances, "torrent-badge").body.bounding_box()
    assert badge.min.Y == pytest.approx(909.8, abs=TOL)


def test_world_assembly_envelope(world_instances):
    asm = Compound(children=[i.body for i in world_instances], label="sim-rig-sidecar")
    bb = asm.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((-734.4, 148.24, 0.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((-68.0, 1533.0, 685.8), abs=TOL)
