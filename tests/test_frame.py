# SPDX-License-Identifier: GPL-3.0-only
"""Geometry and layout checks for the Sim-Rig-Sidecar 1530 frame, plexi and Torrent deck."""
from __future__ import annotations

from collections import Counter

import pytest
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
from sim_rig_sidecar.torrent_mount import torrent_bbox_world, torrent_origin_world

TOL = 1e-3


def _inst(instances, name):
    return next(i for i in instances if i.name == name)


def test_core_dimensions_in_inches():
    s = SIDECAR
    assert s.length_mm == pytest.approx(48.4 * 25.4)  # 1229.36 mm
    assert s.width_mm == pytest.approx(23.0 * 25.4)  # 584.2 mm
    assert s.inner_width_mm == pytest.approx(508.0)  # 20.0"
    assert s.rail_short_mm == pytest.approx(38.1) and s.rail_long_mm == pytest.approx(76.2)
    # 12U between the flat rack rails: 38.1 + 533.4 + 38.1 + 76.2 = 685.8 deck
    assert s.u_stack_mm == pytest.approx(12 * 44.45)  # 533.4
    assert s.z_rack_bottom_top_mm == pytest.approx(38.1)
    assert s.z_rack_top_bottom_mm == pytest.approx(571.5)
    assert s.z_rack_top_top_mm == pytest.approx(s.z_deck_underside_mm) == pytest.approx(609.6)
    assert s.z_deck_mm == pytest.approx(685.8)  # 27.0"
    assert s.vertical_len_mm == pytest.approx(533.4)  # 21.0"


def test_rack_hole_columns_are_eia_310():
    s = SIDECAR
    assert s.rack_hole_columns_mm == pytest.approx(465.1248)
    left, right = s.rack_post_centres_x_mm
    assert right - left == pytest.approx(465.1248)
    assert (left + right) / 2.0 == pytest.approx(s.width_mm / 2.0)
    assert left - 19.05 >= 38.1  # left post clears the left long rail (2.44 mm)
    assert right + 19.05 <= s.width_mm - 38.1  # right post clears the right long rail
    assert s.rack_depth_mm == pytest.approx(609.6)  # 24.0"


def test_world_placement_beside_the_rig():
    s = SIDECAR
    ox, oy, oz = s.world_origin_mm
    assert (ox, oy, oz) == pytest.approx((-655.2, 300.64, 0.0))
    # the right plexi outer face sits 25 mm from the rig's leftmost floor body (-43)
    assert ox + s.width_mm + s.plexi_mm == pytest.approx(-68.0)
    assert (-43.0) - (ox + s.width_mm + s.plexi_mm) == pytest.approx(s.gap_to_rig_mm)
    # front face flush with the rig's front uprights
    assert oy + s.length_mm == pytest.approx(1530.0)


def test_1530_profile_is_one_solid_with_six_slots():
    beam = profile_1530(500.0)
    assert len(beam.solids()) == 1
    bb = beam.bounding_box()
    assert (bb.size.X, bb.size.Y, bb.size.Z) == pytest.approx((38.1, 76.2, 500.0), abs=1e-6)
    area = section_area_mm2()
    assert 1800.0 < area < 2000.0  # simplified section, ~1899 mm^2
    assert mass_kg_per_m() == pytest.approx(area * 2.70 / 1000.0)


def test_cut_list_has_seventeen_1530_pieces():
    cut = cut_list(SIDECAR)
    assert cut == pytest.approx({1229.36: 4, 584.2: 2, 533.4: 6, 508.0: 5})
    assert sum(cut.values()) == 17
    assert total_extrusion_length_mm(SIDECAR) == pytest.approx(
        4 * 1229.36 + 2 * 584.2 + 6 * 533.4 + 5 * 508.0
    )
    assert total_extrusion_length_mm(SIDECAR) == pytest.approx(11826.24, abs=0.01)
    assert [extrusion_key(k) for k in (1229.36, 584.2, 533.4, 508.0)] == [
        "extrusion-1530-1229.36",
        "extrusion-1530-584.2",
        "extrusion-1530-533.4",
        "extrusion-1530-508",
    ]
    parts = frame_unique_parts(SIDECAR)
    assert set(parts) == {
        "extrusion-1530-1229.36",
        "extrusion-1530-584.2",
        "extrusion-1530-533.4",
        "extrusion-1530-508",
    }


def test_frame_instances_counts_and_orientation():
    inst = frame_instances(SIDECAR)
    assert len(inst) == 17
    assert all(i.group == "sidecar_frame" for i in inst)
    keys = Counter(i.part_key for i in inst)
    assert keys == {
        "extrusion-1530-1229.36": 4,
        "extrusion-1530-584.2": 2,
        "extrusion-1530-533.4": 6,
        "extrusion-1530-508": 5,
    }

    # 4 long rails: 48.4" long, 1.5" wide (X) x 3.0" tall (Z)
    for name, x0, z0 in (
        ("long-rail-bottom-left", 0.0, 0.0),
        ("long-rail-top-left", 0.0, 609.6),
        ("long-rail-bottom-right", 546.1, 0.0),
        ("long-rail-top-right", 546.1, 609.6),
    ):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((x0, x0 + 38.1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((0.0, 1229.36), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((z0, z0 + 76.2), abs=TOL)

    # 6 verticals: 1.5" wide (X, seen from the back) x 3.0" deep (Y), 21" tall
    for name in ("front-leg-left", "front-leg-right"):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.size.X, bb.size.Y, bb.size.Z) == pytest.approx((38.1, 76.2, 533.4), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((1153.16, 1229.36), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((76.2, 609.6), abs=TOL)
    for name in ("rack-post-rear-left", "rack-post-rear-right", "rack-post-front-left", "rack-post-front-right"):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.size.X, bb.size.Y, bb.size.Z) == pytest.approx((38.1, 76.2, 533.4), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((38.1, 571.5), abs=TOL)
    rear = _inst(inst, "rack-post-rear-left").body.bounding_box()
    front = _inst(inst, "rack-post-front-left").body.bounding_box()
    assert (rear.min.Y, rear.max.Y) == pytest.approx((0.0, 76.2), abs=TOL)
    assert (front.min.Y, front.max.Y) == pytest.approx((533.4, 609.6), abs=TOL)
    assert (rear.min.X + rear.max.X) / 2.0 == pytest.approx(SIDECAR.rack_post_centres_x_mm[0])


def test_flat_crossbars_are_1p5_tall():
    inst = frame_instances(SIDECAR)
    # rack top crossbars: full width, 1.5" tall, under the top long rails
    for name, yc in (("rack-top-crossbar-rear", 38.1), ("rack-top-crossbar-front", 571.5)):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((0.0, 584.2), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((yc - 38.1, yc + 38.1), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((571.5, 609.6), abs=TOL)
    # rack bottom crossbars: between the bottom long rails, on the floor
    for name in ("rack-bottom-crossbar-rear", "rack-bottom-crossbar-front"):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((38.1, 546.1), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((0.0, 38.1), abs=TOL)
    # front bottom crossbar, front top tie and Torrent support crossbar
    bb = _inst(inst, "front-bottom-crossbar").body.bounding_box()
    assert (bb.min.Y, bb.max.Y, bb.min.Z, bb.max.Z) == pytest.approx((1153.16, 1229.36, 0.0, 38.1), abs=TOL)
    for name in ("front-top-tie", "torrent-support-crossbar"):
        bb = _inst(inst, name).body.bounding_box()
        assert (bb.min.X, bb.max.X) == pytest.approx((38.1, 546.1), abs=TOL)
        assert (bb.min.Y, bb.max.Y) == pytest.approx((bb.min.Y, bb.min.Y + 76.2), abs=TOL)
        assert (bb.min.Z, bb.max.Z) == pytest.approx((647.7, 685.8), abs=TOL)
    support = _inst(inst, "torrent-support-crossbar").body.bounding_box()
    assert support.min.Y == pytest.approx(SIDECAR.torrent_local_y0_mm + 30.0, abs=TOL)
    assert support.min.Y > SIDECAR.torrent_local_y0_mm


def test_frame_assembly_envelope():
    frame = frame_assembly(SIDECAR)
    assert len(frame.solids()) == 17
    bb = frame.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((0.0, 0.0, 0.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((584.2, 1229.36, 685.8), abs=TOL)


def test_plexi_panels_geometry_and_holes():
    left = build_side_panel(SIDECAR)
    right = build_side_panel(SIDECAR, right=True)
    front = build_front_panel(SIDECAR)
    for body in (left, right, front):
        assert len(body.solids()) == 1

    lb, rb, fb = (b.bounding_box() for b in (left, right, front))
    assert (lb.min.X, lb.max.X, lb.min.Y, lb.max.Y, lb.min.Z, lb.max.Z) == pytest.approx(
        (-3.0, 0.0, 20.0, 1229.36, 30.0, 660.0), abs=TOL
    )
    assert (rb.min.X, rb.max.X) == pytest.approx((584.2, 587.2), abs=TOL)
    assert (fb.min.X, fb.max.X, fb.min.Y, fb.max.Y, fb.min.Z, fb.max.Z) == pytest.approx(
        (-3.0, 587.2, 1229.36, 1232.36, 40.0, 640.0), abs=TOL
    )

    # hole rows land on the 1530 slot centres of the bottom and top long rails
    rows = sorted({round(z, 4) for _, z in side_panel_holes(SIDECAR)})
    assert rows == pytest.approx([57.15, 628.65])
    # bottom rail (Z 0..76.2) slots: 38.1 +/- 19.05; top rail (Z 609.6..685.8): 647.7 +/- 19.05
    assert 0.0 < rows[0] < 76.2 and rows[0] in (19.05, 57.15)
    assert 609.6 < rows[1] < 685.8 and rows[1] in (628.65, 666.75)
    assert len(side_panel_holes(SIDECAR)) == 8
    cols = sorted({y for y, _ in side_panel_holes(SIDECAR)})
    assert cols == pytest.approx([140.0, 480.0, 820.0, 1160.0])
    assert all(20.0 < y < 1229.36 for y in cols)

    front_holes = front_panel_holes(SIDECAR)
    assert len(front_holes) == 4
    assert sorted({x for x, _ in front_holes}) == pytest.approx([19.05, 565.15])
    assert sorted({z for _, z in front_holes}) == pytest.approx([110.0, 575.0])
    assert all(76.2 < z < 609.6 for _, z in front_holes)  # on the front legs' faces

    # volume sanity: panel area minus holes times 3 mm
    m = shape_metrics(left)
    assert m["volume_mm3"] == pytest.approx(2.27e6, rel=0.02)
    assert side_panel_key(SIDECAR) == "plexi-panel-side-1209.36x630x3"
    assert front_panel_key(SIDECAR) == "plexi-panel-front-590.2x600x3"

    inst = plexi_instances(SIDECAR)
    assert [i.name for i in inst] == ["plexi-side-left", "plexi-side-right", "plexi-front"]
    assert all(i.group == "sidecar_plexi" for i in inst)


def test_torrent_sits_on_the_deck_like_up_controls_to_the_rig():
    s = SIDECAR
    origin = torrent_origin_world(s)
    assert origin == pytest.approx((-628.1, 1500.0, 685.8), abs=TOL)
    (lo, hi) = torrent_bbox_world(s)
    assert lo == pytest.approx((-628.1, 956.0, 685.8), abs=TOL)
    assert hi == pytest.approx((-98.1, 1500.0, 927.8), abs=TOL)
    assert hi[0] - lo[0] == pytest.approx(TORRENT_HEIGHT_MM)  # 530 across the sidecar (X)
    assert hi[1] - lo[1] == pytest.approx(TORRENT_DEPTH_MM)  # 544 along the sidecar (Y)
    assert hi[2] - lo[2] == pytest.approx(TORRENT_WIDTH_MM)  # 242 thick (Z)
    assert lo[2] == pytest.approx(s.z_deck_mm)  # rests on the deck
    # overhangs the rear rack bay? no - the rear of the PC is in front of it
    assert lo[1] - (s.world_origin_mm[1] + s.rack_depth_mm) == pytest.approx(s.rack_to_torrent_gap_mm)


def test_torrent_instances_orientation_and_glass_up(world_instances):
    groups = Counter(i.group for i in world_instances)
    assert groups == {"sidecar_frame": 17, "sidecar_plexi": 3, "torrent_body": 25, "torrent_glass": 2}
    glass = [i for i in world_instances if i.group == "torrent_glass"]
    assert all(i.part_key == "glass-panel" for i in glass)
    zs = sorted((i.body.bounding_box().min.Z, i.body.bounding_box().max.Z) for i in glass)
    # the left glass panel lies on the deck (bottom 4 mm), the right glass panel is on top
    assert zs[0] == pytest.approx((685.8, 689.8), abs=TOL)
    assert zs[1] == pytest.approx((923.8, 927.8), abs=TOL)

    # top panel I/O controls (+Z case -> +X world) end up at the rig-facing side
    io = _inst(world_instances, "torrent-io-module").body.bounding_box()
    assert io.max.X == pytest.approx(-98.1, abs=TOL)
    assert io.min.X > -110.0
    # front badge (front of case -> +Y world) ends up at the front (pedal end)
    badge = _inst(world_instances, "torrent-badge").body.bounding_box()
    assert badge.max.Y == pytest.approx(1500.0, abs=TOL)
    # rear of the case faces the rear of the sidecar
    rear_panel = _inst(world_instances, "torrent-chassis-rear-panel").body.bounding_box()
    assert rear_panel.min.Y == pytest.approx(956.0, abs=TOL)


def test_world_assembly_envelope(world_instances):
    from build123d import Compound

    asm = Compound(children=[i.body for i in world_instances], label="sim-rig-sidecar")
    bb = asm.bounding_box()
    assert (bb.min.X, bb.min.Y, bb.min.Z) == pytest.approx((-658.2, 300.64, 0.0), abs=TOL)
    assert (bb.max.X, bb.max.Y, bb.max.Z) == pytest.approx((-68.0, 1533.0, 927.8), abs=TOL)
