# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Fit, clearance and mass checks for the Sim-Rig-Sidecar (concept v0.4).

:func:`check_sidecar` is the single source of truth for the design rules:

* the four 48.4" long rails, the 1.5" bezel end frames on a **23.5" wide**
  frame (12 extrusions total: 4 x 48.4", 4 x 23.5", 4 x 24.0") and the overall
  54.4" length;
* the 19-inch, 12U rack carried by **four 2" x 2" x 1/8" aluminium angle
  rails** (same stock as the PC slide rails, 533.4 mm long) standing on the
  bottom long beams and under the top long beams, with a 450 mm clear
  opening between them; bay flush from the back end frame to the PC;
* the Torrent seated **inside** the frame at the very top with its **feet
  removed** (514 mm across instead of 530 mm): top face 1.5" below the top of
  the frame, pushed all the way forward (rear face flush with the sidecar
  front face), glass panel up, controls toward the rig, sliding out the
  front with 3.35 mm clearance each side;
* the two 2" x 2" x 1/8" angle slide rails carrying it;
* the plexiglass hole rows on the 1530 slot centres;
* the sidecar standing on the same room floor as the RS ULTIMATE platform
  (world Z = -220) and clearing the static rig and the rig's **swept envelope
  over the full actuator-feasible 6-DOF motion range**.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

from fractal_torrent.params import VARIANTS

from .frame import cut_list, total_extrusion_length_mm
from .motion import pose_feasible, swept_envelope
from .params import (
    EIA_HOLE_COLUMNS_MM,
    EIA_PANEL_WIDTH_MM,
    RACK_CLEAR_OPENING_MM,
    RIG_CHASSIS_LEFT_X_MM,
    RIG_FLOOR_Z_MM,
    RIG_FRONT_Y_MM,
    RIG_LEFT_VESA_X_MM,
    RIG_LEFT_VESA_Y_MM,
    RIG_LEFT_VESA_Z_MM,
    RIG_MONITOR_ARM_LEFT_X_MM,
    RIG_MONITOR_ARM_Y_MM,
    RIG_MONITOR_ARM_Z_MM,
    RIG_MONITOR_PIVOT_X_MM,
    RIG_MONITOR_PIVOT_Y_MM,
    RIG_MONITOR_PIVOT_Z_MM,
    RIG_MONITOR_SHELL_Z_MM,
    RIG_STATIC_PLATFORM_LEFT_X_MM,
    RIG_SWEPT_LEFT_X_MM,
    SIDECAR,
    SidecarSpec,
)
from .plexi import front_panel_holes, side_panel_hole_rows_z, side_panel_holes
from .profiles import mass_kg_per_m
from .rack_rails import RACK_RAIL_KEY, rack_rail_hole_centres_z
from .slide_rails import slide_rail_section_pts
from .torrent_mount import TORRENT_FRAME, TORRENT_VARIANT, torrent_bbox_world

PMMA_DENSITY_G_CM3 = 1.19
ALUMINIUM_DENSITY_G_CM3 = 2.70
MIN_MONITOR_ARM_CLEARANCE_MM = 50.0
MIN_MOTION_CLEARANCE_MM = 5.0
MIN_FRONT_SIDE_CLEARANCE_MM = 3.0
MIN_RACK_RAIL_BEAM_OVERLAP_MM = 10.0
MIN_RAIL_BEARING_MM = 15.0
MIN_RAIL_BOLT_OVERLAP_MM = 30.0


@dataclass(frozen=True)
class FitCheck:
    """One pass/fail design-rule check."""

    name: str
    ok: bool
    detail: str


@dataclass(frozen=True)
class FitReport:
    """Result of checking the sidecar against its design rules."""

    checks: tuple[FitCheck, ...]
    dimensions_mm: dict[str, list[float]]
    cut_list: dict[str, int]
    rack: dict
    mass_estimate_kg: dict[str, float]

    @property
    def ok(self) -> bool:
        return all(c.ok for c in self.checks)

    @property
    def errors(self) -> list[FitCheck]:
        return [c for c in self.checks if not c.ok]

    def to_dict(self) -> dict:
        return {
            "ok": self.ok,
            "checks": [{"name": c.name, "ok": c.ok, "detail": c.detail} for c in self.checks],
            "dimensions_mm": self.dimensions_mm,
            "cut_list": self.cut_list,
            "rack": self.rack,
            "mass_estimate_kg": self.mass_estimate_kg,
        }


def slide_rail_bearing_mm(spec: SidecarSpec = SIDECAR) -> tuple[float, float]:
    """Bearing of the PC on the left and right slide-rail flanges (mm)."""
    size = spec.slide_rail_size_mm
    left_inner = spec.rail_short_mm + size
    right_inner = spec.width_mm - spec.rail_short_mm - size
    left = max(0.0, min(left_inner, spec.pc_x1_mm) - max(spec.rail_short_mm, spec.pc_x0_mm))
    right = max(0.0, min(spec.width_mm - spec.rail_short_mm, spec.pc_x1_mm) - max(right_inner, spec.pc_x0_mm))
    return (left, right)


def slide_rail_bolt_overlap_mm(spec: SidecarSpec = SIDECAR) -> float:
    """Length of slide rail lying against the front end-frame verticals (mm)."""
    front_vertical_inner_y = spec.length_mm - spec.end_frame_depth_mm  # 1305.56
    rail_y0 = spec.slide_rail_y0_mm
    rail_y1 = rail_y0 + spec.slide_rail_len_mm
    return max(0.0, rail_y1 - max(rail_y0, front_vertical_inner_y))


def _angle_section_mm2(size: float, thickness: float) -> float:
    """Area of a true size x size x thickness equal-leg angle."""
    return size * size - (size - thickness) ** 2


def rack_rail_mass_kg(spec: SidecarSpec = SIDECAR) -> float:
    """Planning mass of the four aluminium angle rack rails (kg)."""
    size = spec.rack_rail_size_mm
    t = spec.rack_rail_thickness_mm
    length = spec.rack_rail_len_mm
    n_holes = len(rack_rail_hole_centres_z(spec))
    hole = spec.rack_rail_hole_mm
    corner = spec.rack_rail_hole_corner_mm
    hole_area = hole * hole - (4.0 - math.pi) * corner * corner
    section_area = _angle_section_mm2(size, t)
    volume_mm3 = section_area * length - n_holes * hole_area * t
    return 4.0 * volume_mm3 / 1000.0 * ALUMINIUM_DENSITY_G_CM3 / 1000.0


def sidecar_boxes_world(
    spec: SidecarSpec = SIDECAR,
) -> list[tuple[str, tuple[float, float, float], tuple[float, float, float]]]:
    """World axis-aligned bounding boxes of every sidecar part (from the layout)."""
    ox, oy, oz = spec.world_origin_mm
    w, length, h = spec.width_mm, spec.length_mm, spec.height_mm
    s, l = spec.rail_short_mm, spec.rail_long_mm
    p = spec.plexi_mm
    end = spec.end_frame_depth_mm
    boxes: list[tuple[str, tuple[float, float, float], tuple[float, float, float]]] = []

    def add(name: str, x0, x1, y0, y1, z0, z1) -> None:
        boxes.append((name, (ox + x0, oy + y0, oz + z0), (ox + x1, oy + y1, oz + z1)))

    # 4 long rails, between the end frames
    for row, z0 in (("bottom", 0.0), ("top", h - l)):
        add(f"long-rail-{row}-left", 0.0, s, end, end + spec.long_rail_mm, z0, z0 + l)
        add(f"long-rail-{row}-right", w - s, w, end, end + spec.long_rail_mm, z0, z0 + l)

    # front / back end frames: horizontals + corner verticals
    for face, y0 in (("back", 0.0), ("front", length - end)):
        add(f"end-{face}-horizontal-bottom", 0.0, w, y0, y0 + end, 0.0, s)
        add(f"end-{face}-horizontal-top", 0.0, w, y0, y0 + end, h - s, h)
        add(f"end-{face}-vertical-left", 0.0, s, y0, y0 + end, s, h - s)
        add(f"end-{face}-vertical-right", w - s, w, y0, y0 + end, s, h - s)

    # 4 angle rack rails (one unique part, four placements)
    out_l, out_r = spec.rack_rail_outboard_edge_x_mm
    in_l, in_r = spec.rack_rail_inboard_edge_x_mm
    size = spec.rack_rail_size_mm
    z0, z1 = spec.rack_z0_mm, spec.rack_z1_mm
    add("rack-rail-back-left", out_l, in_l, spec.rack_y0_mm, spec.rack_y0_mm + size, z0, z1)
    add("rack-rail-back-right", in_r, out_r, spec.rack_y0_mm, spec.rack_y0_mm + size, z0, z1)
    add("rack-rail-pc-left", out_l, in_l, spec.rack_y1_mm - size, spec.rack_y1_mm, z0, z1)
    add("rack-rail-pc-right", in_r, out_r, spec.rack_y1_mm - size, spec.rack_y1_mm, z0, z1)

    # plexiglass panels
    sz0, sz1 = spec.plexi_side_z_mm
    add("plexi-side-left", -p, 0.0, spec.plexi_side_inset_y_mm, length, sz0, sz1)
    add("plexi-side-right", w, w + p, spec.plexi_side_inset_y_mm, length, sz0, sz1)
    fz0, fz1 = spec.plexi_front_z_mm
    add("plexi-front-lower", -p, w + p, length, length + p, fz0, fz1)

    # angle slide rails
    ry0, ry1 = spec.slide_rail_y0_mm, spec.slide_rail_y0_mm + spec.slide_rail_len_mm
    add("slide-rail-left", s, s + size, ry0, ry1, spec.pc_z_bottom_mm - size, spec.pc_z_bottom_mm)
    add(
        "slide-rail-right",
        w - s - size,
        w - s,
        ry0,
        ry1,
        spec.pc_z_bottom_mm - size,
        spec.pc_z_bottom_mm,
    )

    # Torrent
    (tx0, ty0, tz0), (tx1, ty1, tz1) = torrent_bbox_world(spec)
    boxes.append(("torrent", (tx0, ty0, tz0), (tx1, ty1, tz1)))
    return boxes


def estimate_mass_kg(spec: SidecarSpec = SIDECAR) -> dict[str, float]:
    """Planning mass estimate (kg) of the sidecar and its Torrent."""
    extrusions = total_extrusion_length_mm(spec) / 1000.0 * mass_kg_per_m()
    hole_area = 3.141592653589793 * (spec.plexi_hole_diameter_mm / 2.0) ** 2
    y0 = spec.plexi_side_inset_y_mm
    sz0, sz1 = spec.plexi_side_z_mm
    side_area = (spec.length_mm - y0) * (sz1 - sz0) - len(side_panel_holes(spec)) * hole_area
    fz0, fz1 = spec.plexi_front_z_mm
    front_area = (spec.width_mm + 2.0 * spec.plexi_mm) * (fz1 - fz0) - len(front_panel_holes(spec)) * hole_area
    plexi_vol_cm3 = (2.0 * side_area + front_area) * spec.plexi_mm / 1000.0
    plexi = plexi_vol_cm3 * PMMA_DENSITY_G_CM3 / 1000.0
    rails = (
        _angle_section_mm2(spec.slide_rail_size_mm, spec.slide_rail_thickness_mm)
        * 2.0
        * spec.slide_rail_len_mm
        / 1000.0
        * ALUMINIUM_DENSITY_G_CM3
        / 1000.0
    )
    rack_rails = rack_rail_mass_kg(spec)
    torrent = VARIANTS[TORRENT_VARIANT].net_weight_kg
    return {
        "extrusions_kg": round(extrusions, 2),
        "rack_rails_kg": round(rack_rails, 2),
        "plexi_kg": round(plexi, 2),
        "slide_rails_kg": round(rails, 2),
        "torrent_kg": round(torrent, 2),
        "sidecar_kg": round(extrusions + rack_rails + plexi + rails, 2),
        "total_kg": round(extrusions + rack_rails + plexi + rails + torrent, 2),
    }


def _bbox_overlap(a, b, tol: float = 0.5) -> bool:
    (alo, ahi), (blo, bhi) = a, b
    return all(min(ahi[k], bhi[k]) - max(alo[k], blo[k]) > tol for k in range(3))


def _bounds(boxes):
    lo = [min(b[0][k] for b in boxes) for k in range(3)]
    hi = [max(b[1][k] for b in boxes) for k in range(3)]
    return lo, hi


def _rig_reference_checks(spec: SidecarSpec, rig_bodies, checks: list[FitCheck]) -> None:
    """Checks that need the sim-rig reference bodies (rig + RS platform + monitors)."""
    from .rig_reference import bbox_of

    boxes = [(name, group, bbox_of(body)) for name, group, body in rig_bodies]
    rig_boxes = [(lo, hi) for _n, _g, (lo, hi) in boxes]
    rig_lo, rig_hi = _bounds(rig_boxes)
    groups = {}
    for _n, g, _b in boxes:
        groups[g] = groups.get(g, 0) + 1

    # ---- reference constants vs the actual sim-rig geometry ---------------
    def body_box(pred):
        sel = [b for n, g, b in boxes if pred(n, g)]
        lo, hi = _bounds(sel)
        return lo, hi

    arm_lo, arm_hi = body_box(lambda n, g: n == "monitor-arm-left")
    vesa_lo, vesa_hi = body_box(lambda n, g: n == "monitor-vesa-left")
    pivot_lo, pivot_hi = body_box(lambda n, g: n == "monitor-pivot-bolt-left")
    floor_lo, floor_hi = body_box(lambda n, g: g == "static")
    chassis_lo = body_box(
        lambda n, g: g == "rig" and not n.startswith("rs-") and not n.startswith("monitor-")
    )[0][0]
    shells_lo, shells_hi = body_box(lambda n, g: n.startswith("monitor-") and "-shell" in n)

    def near(a, b, tol=0.5):
        return abs(a - b) <= tol

    constants_ok = (
        len(boxes) == 143
        and groups.get("rig") == 101
        and groups.get("upper") == 17
        and groups.get("static") == 22
        and groups.get("horizontal") == 3
        and near(rig_lo[0], -580.73)
        and near(rig_hi[0], 1160.73)
        and near(rig_lo[1], 0.0)
        and near(rig_hi[1], 1530.0)
        and near(rig_lo[2], RIG_FLOOR_Z_MM)
        and near(rig_hi[2], 1242.4)
        and near(arm_lo[0], RIG_MONITOR_ARM_LEFT_X_MM[0])
        and near(arm_hi[0], RIG_MONITOR_ARM_LEFT_X_MM[1])
        and near(arm_lo[1], RIG_MONITOR_ARM_Y_MM[0])
        and near(arm_hi[1], RIG_MONITOR_ARM_Y_MM[1])
        and near(arm_lo[2], RIG_MONITOR_ARM_Z_MM[0])
        and near(arm_hi[2], RIG_MONITOR_ARM_Z_MM[1])
        and near(vesa_lo[0], RIG_LEFT_VESA_X_MM[0])
        and near(vesa_hi[0], RIG_LEFT_VESA_X_MM[1])
        and near(vesa_lo[1], RIG_LEFT_VESA_Y_MM[0])
        and near(vesa_hi[1], RIG_LEFT_VESA_Y_MM[1])
        and near(vesa_lo[2], RIG_LEFT_VESA_Z_MM[0])
        and near(vesa_hi[2], RIG_LEFT_VESA_Z_MM[1])
        and near(pivot_lo[0], RIG_MONITOR_PIVOT_X_MM[0])
        and near(pivot_hi[0], RIG_MONITOR_PIVOT_X_MM[1])
        and near(pivot_lo[1], RIG_MONITOR_PIVOT_Y_MM[0])
        and near(pivot_hi[1], RIG_MONITOR_PIVOT_Y_MM[1])
        and near(pivot_lo[2], RIG_MONITOR_PIVOT_Z_MM[0])
        and near(pivot_hi[2], RIG_MONITOR_PIVOT_Z_MM[1])
        and near(shells_lo[2], RIG_MONITOR_SHELL_Z_MM[0])
        and near(shells_hi[2], RIG_MONITOR_SHELL_Z_MM[1])
        and near(floor_lo[0], RIG_STATIC_PLATFORM_LEFT_X_MM)
        and near(floor_lo[1], 30.0)
        and near(floor_hi[1], 1420.0)
        and near(chassis_lo, RIG_CHASSIS_LEFT_X_MM)
        and near(rig_hi[1], RIG_FRONT_Y_MM)
    )
    checks.append(
        FitCheck(
            "rig_reference",
            constants_ok,
            f"sim-rig bodies: {len(boxes)} solids (rig {groups.get('rig')}, upper {groups.get('upper')}, "
            f"static {groups.get('static')}, horizontal {groups.get('horizontal')}); envelope "
            f"X {rig_lo[0]:.2f}..{rig_hi[0]:.2f}, Y {rig_lo[1]:.0f}..{rig_hi[1]:.0f}, "
            f"Z {rig_lo[2]:.0f}..{rig_hi[2]:.1f}; room floor Z = {rig_lo[2]:.0f}; static RS platform footprint "
            f"X {floor_lo[0]:.0f}..{floor_hi[0]:.0f}; left uprights X {chassis_lo:.0f}; left monitor arm "
            f"X {arm_lo[0]:.2f}..{arm_hi[0]:.2f} Z {arm_lo[2]:.0f}..{arm_hi[2]:.0f}; monitor shells "
            f"Z {shells_lo[2]:.1f}..{shells_hi[2]:.1f}",
        )
    )

    # ---- no sidecar part overlaps any static rig body ---------------------
    clashes = []
    sidecar_boxes = sidecar_boxes_world(spec)
    for name, lo, hi in sidecar_boxes:
        for rb in rig_boxes:
            if _bbox_overlap((lo, hi), rb):
                clashes.append(name)
                break
    checks.append(
        FitCheck(
            "rig_no_overlap",
            not clashes,
            f"no sidecar part overlaps any of the {len(rig_boxes)} sim-rig bodies at rest"
            if not clashes
            else "overlaps sim-rig: " + ", ".join(sorted(set(clashes))),
        )
    )

    # ---- swept envelope over the full actuator-feasible 6-DOF range -------
    _ox, oy, oz = spec.world_origin_mm
    y_window = (oy, oy + spec.length_mm + spec.plexi_mm)
    z_window = (oz, oz + spec.height_mm)
    env = swept_envelope(rig_bodies, y_window_mm=y_window, z_window_mm=z_window)
    right_face = spec.world_right_face_x_mm
    swept_clearance = env.left_x_mm - right_face
    constant_ok = env.left_x_mm >= spec.rig_swept_left_x_mm - 0.05
    feasible_ok = pose_feasible(env.pose)
    ok = (
        constant_ok
        and feasible_ok
        and swept_clearance >= MIN_MOTION_CLEARANCE_MM - 1e-6
        and abs(spec.rig_swept_left_x_mm - RIG_SWEPT_LEFT_X_MM) < 1e-9
    )
    p = env.pose
    checks.append(
        FitCheck(
            "rig_motion_swept",
            ok,
            f"full actuator-feasible 6-DOF sweep ({len(rig_bodies)} bodies, window Y {y_window[0]:.1f}.."
            f"{y_window[1]:.1f}, Z {z_window[0]:.0f}..{z_window[1]:.1f}): leftmost reach X = "
            f"{env.left_x_mm:.2f} mm - {env.body} at heave {p.heave:.2f}, pitch {p.pitch:.2f} deg, "
            f"roll {p.roll:.2f} deg, surge {p.surge:.2f}, sway {p.sway:.2f}, yaw {p.yaw:.2f} deg; "
            f"sidecar right face X = {right_face:.2f}: swept clearance {swept_clearance:.2f} mm "
            f"(reference RIG_SWEPT_LEFT_X_MM {spec.rig_swept_left_x_mm:.1f} mm); static platform reach "
            f"{env.static_left_x_mm:.1f} mm, upper-layer reach {env.upper_left_x_mm:.2f} mm",
        )
    )


def check_sidecar(
    spec: SidecarSpec = SIDECAR,
    *,
    rig_bodies: list | tuple | None = None,
) -> FitReport:
    """Run every sidecar design-rule check (plus rig checks when supplied)."""
    spec.validate()
    ox, oy, oz = spec.world_origin_mm
    s, l = spec.rail_short_mm, spec.rail_long_mm
    w, length, h = spec.width_mm, spec.length_mm, spec.height_mm
    end = spec.end_frame_depth_mm
    z_pc_top = spec.pc_z_top_mm
    z_pc_bottom = spec.pc_z_bottom_mm
    world_right = spec.world_right_face_x_mm
    sidecar_top_world = oz + h

    # rack numbers
    pitch = spec.rack_hole_columns_mm
    col_l, col_r = spec.rack_hole_columns_x_mm
    rack_open_w = spec.inner_width_mm
    rack_open_h = h - 2.0 * s

    # PC slide-out front opening
    side_clearance = spec.front_opening_clearance_x_mm
    front_top_underside = h - s  # 647.7 = underside of the front top horizontal
    top_clearance = front_top_underside - z_pc_top
    front_bottom_top = s
    bottom_clearance = z_pc_bottom - front_bottom_top

    boxes = sidecar_boxes_world(spec)
    swept = ((spec.pc_x0_mm, spec.pc_y1_mm, z_pc_bottom), (spec.pc_x1_mm, length + 1.0, z_pc_top))
    blockers = []
    for name, lo, hi in boxes:
        if name == "torrent" or name.startswith("slide-rail"):
            continue
        local_lo = (lo[0] - ox, lo[1] - oy, lo[2] - oz)
        local_hi = (hi[0] - ox, hi[1] - oy, hi[2] - oz)
        if _bbox_overlap((local_lo, local_hi), swept, tol=0.05):
            blockers.append(name)

    # junction disjointness (touching allowed)
    overlaps = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if _bbox_overlap((boxes[i][1], boxes[i][2]), (boxes[j][1], boxes[j][2]), tol=0.05):
                overlaps.append(f"{boxes[i][0]}/{boxes[j][0]}")

    # slide rails
    bearing_l, bearing_r = slide_rail_bearing_mm(spec)
    bolt_overlap = slide_rail_bolt_overlap_mm(spec)
    rail_rear = spec.slide_rail_y0_mm
    rail_front = rail_rear + spec.slide_rail_len_mm
    t = spec.slide_rail_thickness_mm
    rail_tops = (
        max(z for _, z in slide_rail_section_pts(spec, False)),
        max(z for _, z in slide_rail_section_pts(spec, True)),
    )

    # rack rails (aluminium angle)
    n_holes = len(rack_rail_hole_centres_z(spec))
    hole_zs = rack_rail_hole_centres_z(spec)
    out_l, out_r = spec.rack_rail_outboard_edge_x_mm
    in_l, in_r = spec.rack_rail_inboard_edge_x_mm
    beam_overlap = spec.rack_rail_beam_overlap_mm
    hole_x = spec.rack_rail_hole_x_from_bend_mm
    hole_margin_inboard = in_l - col_l - spec.rack_rail_hole_mm / 2.0  # 2.8124
    hole_ok = (
        n_holes == spec.rack_units * 3
        and abs(hole_zs[0] - 6.35) < 1e-9
        and abs(hole_zs[-1] - (spec.rack_rail_len_mm - 6.35)) < 1e-9
        and abs(spec.rack_rail_size_mm - 50.8) < 0.01
        and abs(spec.rack_rail_thickness_mm - 3.175) < 0.01
        and abs(spec.rack_rail_hole_mm - 9.5) < 1e-9
        and abs(spec.rack_rail_len_mm - 533.4) < 0.01
        and abs(spec.rack_z0_mm - 76.2) < 0.01
        and abs(spec.rack_z1_mm - 609.6) < 0.01
        and abs(hole_x - 43.2376) < 0.01
        and abs(spec.rack_clear_opening_mm - RACK_CLEAR_OPENING_MM) < 0.01
    )
    rack_parts = [b for b in boxes if b[0].startswith("rack-rail-")]
    rack_boxes_ok = (
        len(rack_parts) == 4
        and abs(col_r - col_l - EIA_HOLE_COLUMNS_MM) < 0.01
        and abs(spec.rack_y0_mm - end) < 1e-9
        and abs(spec.rack_y1_mm - spec.pc_y0_mm) < 1e-9
        and abs(spec.rack_depth_mm - 761.56) < 0.01
        and abs((in_r - in_l) - spec.rack_clear_opening_mm) < 1e-9
        and abs((in_l - out_l) - spec.rack_rail_size_mm) < 1e-9
        and beam_overlap >= MIN_RACK_RAIL_BEAM_OVERLAP_MM
        and hole_margin_inboard > 1.5
        and out_l < s and out_r > w - s  # legs overlap the long beams in X
        and in_l > col_l + spec.rack_rail_hole_mm / 2.0  # hole row inside the leg
        and rack_open_w >= EIA_PANEL_WIDTH_MM
    )

    # plexi
    rows = side_panel_hole_rows_z(spec)
    bottom_slots = (l / 2.0 - s / 2.0, l / 2.0 + s / 2.0)
    top_centre = h - l + l / 2.0
    top_slots = (top_centre - s / 2.0, top_centre + s / 2.0)
    side_cols = spec.plexi_side_hole_columns_y_mm
    side_holes_ok = (
        round(rows[0], 4) in [round(v, 4) for v in bottom_slots]
        and round(rows[1], 4) in [round(v, 4) for v in top_slots]
        and all(end < y < end + spec.long_rail_mm for y in side_cols)
    )
    leg_centres = (s / 2.0, w - s / 2.0)
    front_hole_xs = [round(x, 4) for x in sorted({x for x, _ in front_panel_holes(spec)})]
    front_holes_ok = (
        front_hole_xs == [round(v, 4) for v in leg_centres]
        and all(s < z < h - s for _, z in front_panel_holes(spec))
        and spec.plexi_front_z_mm[1] <= z_pc_bottom - 5.0
    )

    cut = {f"{k:g}": v for k, v in cut_list(spec).items()}
    mass = estimate_mass_kg(spec)
    monitor_lowest_static = min(
        RIG_MONITOR_ARM_Z_MM[0], RIG_LEFT_VESA_Z_MM[0], RIG_MONITOR_SHELL_Z_MM[0]
    )
    monitor_clr = monitor_lowest_static - sidecar_top_world
    arm_clr = RIG_MONITOR_ARM_Z_MM[0] - sidecar_top_world

    # swept-envelope reference clearance (static formula, no rig bodies needed)
    swept_gap = spec.rig_swept_left_x_mm - world_right

    checks: list[FitCheck] = [
        FitCheck(
            "long_rails",
            abs(spec.long_rail_mm - 1229.36) < 0.01
            and cut_list(spec)
            == {
                round(spec.long_rail_mm, 3): 4,
                round(w, 3): 4,
                round(spec.end_vertical_len_mm, 3): 4,
            }
            and sum(cut_list(spec).values()) == 12
            and abs(s - 38.1) < 1e-9
            and abs(l - 76.2) < 1e-9
            and abs(length - 1381.76) < 0.01
            and abs(total_extrusion_length_mm(spec) - 9743.44) < 0.01,
            f"4 x 1530 x {spec.long_rail_mm:.2f} mm (48.4 in) left/right beams, {s:g} mm (1.5 in) wide x "
            f"{l:g} mm (3.0 in) tall, butted between the front and back end frames; overall length "
            f"{length:.2f} mm (54.4 in); single 1530 cut list = 12 pieces (4 x 48.4, 4 x 23.5, 4 x 24.0 in), "
            f"{total_extrusion_length_mm(spec) / 1000.0:.3f} m",
        ),
        FitCheck(
            "end_frames",
            cut_list(spec)[round(w, 3)] == 4
            and cut_list(spec)[round(spec.end_vertical_len_mm, 3)] == 4
            and abs(w - 596.9) < 0.01
            and abs(h - 685.8) < 0.01
            and abs(spec.end_vertical_len_mm - 609.6) < 0.01
            and abs(end - 76.2) < 1e-9,
            f"front + back end frames each: 2 horizontals {w:g} mm (23.5 in) x {s:g} mm tall x {end:g} mm deep "
            f"+ 2 verticals {spec.end_vertical_len_mm:g} mm (24.0 in) x {s:g} mm wide butted between them "
            f"-> a 1.5 in bezel all the way around; clear width between the verticals {spec.inner_width_mm:g} mm "
            f"(20.5 in)",
        ),
        FitCheck(
            "rack_19inch",
            abs(pitch - EIA_HOLE_COLUMNS_MM) < 0.01
            and abs(spec.u_stack_mm - 533.4) < 0.01
            and abs(spec.rack_z1_mm - spec.rack_z0_mm - spec.u_stack_mm) < 1e-9
            and rack_open_w >= EIA_PANEL_WIDTH_MM
            and rack_open_h >= spec.u_stack_mm
            and rack_boxes_ok,
            f"{spec.rack_units}U (U space {spec.u_stack_mm:g} mm) between the bottom long beams (top "
            f"Z {spec.rack_z0_mm:g}) and top long beams (underside Z {spec.rack_z1_mm:g}); EIA hole columns "
            f"{pitch:.4f} mm (18.312 in) apart at local X {col_l:.4f} / {col_r:.4f}; no separate rack rails or "
            f"extra 1530 members; bay Y {spec.rack_y0_mm:g}..{spec.rack_y1_mm:g} = {spec.rack_depth_mm:g} mm "
            f"(30.0 in) from the back end-frame inner face flush to the PC inner face; back opening "
            f"{rack_open_w:g} x {rack_open_h:g} mm; 19 in equipment panel {EIA_PANEL_WIDTH_MM:g} mm fits with "
            f"{(rack_open_w - EIA_PANEL_WIDTH_MM) / 2.0:.2f} mm each side",
        ),
        FitCheck(
            "rack_rails",
            hole_ok and rack_boxes_ok,
            f"4 aluminium angle rack rails ({RACK_RAIL_KEY}): 2 x 2 x 1/8 in angle cut to {spec.rack_rail_len_mm:g} mm "
            f"(12U, Z {spec.rack_z0_mm:g}..{spec.rack_z1_mm:g}), {n_holes} x {spec.rack_rail_hole_mm:g} mm square "
            f"cage-nut holes per rail on the EIA 3-per-U pattern at local X {col_l:.4f} / {col_r:.4f} "
            f"({hole_x:.4f} mm from the bend, {hole_margin_inboard:.2f} mm material inboard of the hole); "
            f"clear opening between the left/right hole legs {in_r - in_l:g} mm ({spec.rack_clear_opening_mm:g} mm); "
            f"each rail overlaps the bottom/top long beams by {beam_overlap:.2f} mm in X (X {out_l:g}..{in_l:g} and "
            f"{in_r:g}..{out_r:g}); back pair flush with the back end-frame inner face (Y {spec.rack_y0_mm:g}), "
            f"PC-side pair flush with the PC inner face (Y {spec.rack_y1_mm:g})",
        ),
        FitCheck(
            "monitor_clearance",
            monitor_clr >= MIN_MONITOR_ARM_CLEARANCE_MM and arm_clr >= MIN_MONITOR_ARM_CLEARANCE_MM,
            f"sidecar top at world Z = {sidecar_top_world:g} mm on the room floor (-220); left monitor "
            f"hardware starts at Z = {monitor_lowest_static:g} mm (VESA plate / monitor shell) and the arm "
            f"underside at {RIG_MONITOR_ARM_Z_MM[0]:g} mm (sim-rig @ b6874ac): {monitor_clr:.1f} / "
            f"{arm_clr:.1f} mm above the sidecar top at rest; motion envelopes are covered by "
            f"rig_motion_swept",
        ),
        FitCheck(
            "rig_motion_clearance",
            swept_gap >= MIN_MOTION_CLEARANCE_MM - 1e-9
            and abs(spec.rig_motion_clearance_mm - 10.0) < 1e-9
            and abs(spec.world_origin_mm[2] - RIG_FLOOR_Z_MM) < 1e-9
            and abs(spec.static_clearance_to_platform_mm - 75.5) < 0.01
            and abs(spec.static_clearance_to_chassis_mm - 295.5) < 0.01,
            f"sidecar right face X = {world_right:.2f} mm, rig swept left reach X = "
            f"{spec.rig_swept_left_x_mm:.1f} mm (full actuator-feasible 6-DOF range, sidecar Y/Z window): "
            f"{swept_gap:.1f} mm motion clearance; at rest: {spec.static_clearance_to_platform_mm:.1f} mm to "
            f"the static RS platform footprint (X {RIG_STATIC_PLATFORM_LEFT_X_MM:.0f}) and "
            f"{spec.static_clearance_to_chassis_mm:.1f} mm to the rig's left uprights (X "
            f"{RIG_CHASSIS_LEFT_X_MM:.0f}); floor Z = {spec.world_origin_mm[2]:g}",
        ),
        FitCheck(
            "pc_inside_at_top",
            abs((h - z_pc_top) - spec.pc_top_below_top_mm) < 1e-9
            and abs((h - z_pc_top) - 38.1) < 0.01
            and abs(spec.pc_y1_mm - length) < 1e-9
            and abs(spec.rack_y1_mm - spec.pc_y0_mm) < 1e-9
            and abs(spec.pc_across_mm - (530.0 if spec.pc_feet_installed else 514.0)) < 0.01
            and spec.pc_x0_mm > s
            and spec.pc_x1_mm < w - s
            and z_pc_bottom > s
            and z_pc_top < h - s + 1e-9,
            f"PC top at Z = {z_pc_top:g} mm = {h:g} - 38.1 (1.5 in below the very top); PC inside the "
            f"frame at X {spec.pc_x0_mm:g}..{spec.pc_x1_mm:g} ({spec.pc_across_mm:g} mm across, feet "
            f"{'installed' if spec.pc_feet_installed else 'removed'}), Y {spec.pc_y0_mm:g}..{spec.pc_y1_mm:g} "
            f"(rear face flush with the sidecar front face Y {length:g} = 54.4 in; rack bay flush against "
            f"its inner face at Y {spec.pc_y0_mm:g}), Z {z_pc_bottom:g}..{z_pc_top:g} mm",
        ),
        FitCheck(
            "torrent_orientation",
            tuple(tuple(v) for v in TORRENT_FRAME) == ((0.0, 0.0, -1.0), (0.0, 1.0, 0.0), (1.0, 0.0, 0.0))
            and VARIANTS[TORRENT_VARIANT].left_panel_material == "glass"
            and VARIANTS[TORRENT_VARIANT].right_panel_material == "glass",
            "Torrent TG turned 180 deg vs v0.1: left glass panel up (glass side pointing up), right panel "
            "on the slide rails; top panel / I/O controls face +X (the rig); case rear faces +Y (the front, "
            "pedal end) so the PC slides out the front",
        ),
        FitCheck(
            "pc_slides_out_front",
            side_clearance >= MIN_FRONT_SIDE_CLEARANCE_MM
            and top_clearance >= -1e-6
            and bottom_clearance > 0.0
            and not blockers,
            f"front opening {rack_open_w:g} x {rack_open_h:g} mm; PC {spec.pc_across_mm:g} wide passes with "
            f"{side_clearance:.2f} mm each side and flush under the 1.5 in top bezel (top clearance "
            f"{top_clearance:.1f} mm, bottom clearance {bottom_clearance:.1f} mm); forward sweep "
            f"Y {spec.pc_y1_mm:g}..{length + 1.0:g} clear"
            if not blockers
            else "blocked by: " + ", ".join(blockers),
        ),
        FitCheck(
            "pc_slide_rails",
            bearing_l >= MIN_RAIL_BEARING_MM
            and bearing_r >= MIN_RAIL_BEARING_MM
            and bolt_overlap >= MIN_RAIL_BOLT_OVERLAP_MM
            and abs(rail_rear - spec.pc_y0_mm) < 1e-9
            and abs(rail_front - length) < 1e-9
            and all(abs(top - z_pc_bottom) < 1e-9 for top in rail_tops)
            and abs(spec.slide_rail_size_mm - 50.8) < 0.01
            and abs(t - 3.175) < 0.01,
            f"2 x 2 in x 1/8 in angle rails, {spec.slide_rail_len_mm:g} mm long, Y {rail_rear:g}..{rail_front:g} "
            f"(flush from the PC inner face to the front face); top flange flush with the PC underside at "
            f"Z = {z_pc_bottom:g}; bearing {bearing_l:.2f} mm per side; {bolt_overlap:.1f} mm overlap on the "
            f"inner faces of the front end-frame verticals for bolting",
        ),
        FitCheck(
            "plexi_mounting",
            side_holes_ok and front_holes_ok,
            f"side panels: {len(side_panel_holes(spec))} x O{spec.plexi_hole_diameter_mm:g} holes per side on the "
            f"bottom/top long-rail slots at Z = {rows[0]:g} / {rows[1]:g} mm; lower front panel: 4 holes on the "
            f"front vertical slot centres X = {leg_centres[0]:g} / {leg_centres[1]:g} mm, top edge "
            f"{spec.plexi_front_z_mm[1]:g} mm stays {z_pc_bottom - spec.plexi_front_z_mm[1]:.1f} mm below the PC",
        ),
        FitCheck(
            "junctions_disjoint",
            not overlaps,
            f"all {len(boxes)} sidecar parts (frame, rack rails, plexi, slide rails, Torrent) have disjoint "
            "bounding boxes, touching allowed"
            if not overlaps
            else "overlapping parts: " + ", ".join(overlaps),
        ),
    ]
    if rig_bodies is not None:
        _rig_reference_checks(spec, rig_bodies, checks)

    def r(v: float, n: int = 3) -> float:
        return round(float(v), n)

    dimensions = {
        "sidecar_frame": [r(w), r(length), r(h)],
        "sidecar_with_plexi": [r(w + 2 * spec.plexi_mm), r(length + spec.plexi_mm), r(h)],
        "sidecar_with_torrent": [r(w + 2 * spec.plexi_mm), r(length + spec.plexi_mm), r(h)],
        "world_min": [r(ox - spec.plexi_mm), r(oy), r(oz)],
        "world_max": [r(world_right), r(oy + length + spec.plexi_mm), r(oz + h)],
        "torrent_world": [list(map(r, v)) for v in torrent_bbox_world(spec)],
        "pc_top_z": [r(z_pc_top)],
        "pc_top_below_frame_top": [r(h - z_pc_top)],
        "pc_across": [r(spec.pc_across_mm)],
        "front_opening": [r(rack_open_w), r(rack_open_h)],
        "front_side_clearance": [r(side_clearance)],
        "rack_to_pc_gap": [r(spec.rack_to_pc_gap_mm)],
        "rack_clear_opening": [r(spec.rack_clear_opening_mm)],
        "rack_rail_beam_overlap": [r(beam_overlap)],
        "rig_swept_left_x": [r(spec.rig_swept_left_x_mm)],
        "rig_motion_clearance": [r(spec.rig_motion_clearance_mm)],
        "static_clearance_to_platform": [r(spec.static_clearance_to_platform_mm)],
        "static_clearance_to_chassis": [r(spec.static_clearance_to_chassis_mm)],
        "clearance_to_arm": [r(arm_clr)],
        "clearance_to_monitor_hardware": [r(monitor_clr)],
    }
    rack = {
        "units": spec.rack_units,
        "hole_columns_mm": r(pitch, 4),
        "one_u_mm": 44.45,
        "u_space_mm": r(spec.u_stack_mm),
        "depth_mm": r(spec.rack_depth_mm),
        "hole_columns_x_mm": [r(v, 4) for v in spec.rack_hole_columns_x_mm],
        "depth_mm_z": [r(spec.rack_z0_mm), r(spec.rack_z1_mm)],
        "rack_y_mm": [r(spec.rack_y0_mm), r(spec.rack_y1_mm)],
        "clear_opening_mm": r(spec.rack_clear_opening_mm),
        "rail_size_mm": r(spec.rack_rail_size_mm),
        "rail_thickness_mm": r(spec.rack_rail_thickness_mm),
        "rail_length_mm": r(spec.rack_rail_len_mm),
        "rail_holes": n_holes,
        "rail_hole_mm": r(spec.rack_rail_hole_mm),
        "rail_hole_x_from_bend_mm": r(hole_x, 4),
        "rail_beam_overlap_mm": r(beam_overlap),
        "panel_width_mm": r(EIA_PANEL_WIDTH_MM),
        "back_opening_mm": [r(rack_open_w), r(rack_open_h)],
    }
    return FitReport(
        checks=tuple(checks),
        dimensions_mm=dimensions,
        cut_list=cut,
        rack=rack,
        mass_estimate_kg=mass,
    )


__all__ = [
    "FitCheck",
    "FitReport",
    "check_sidecar",
    "estimate_mass_kg",
    "rack_rail_mass_kg",
    "sidecar_boxes_world",
    "slide_rail_bearing_mm",
    "slide_rail_bolt_overlap_mm",
]
