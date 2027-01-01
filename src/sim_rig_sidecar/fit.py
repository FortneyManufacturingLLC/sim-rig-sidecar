# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Fit, clearance and mass checks for the Sim-Rig-Sidecar (concept v0.7).

:func:`check_sidecar` is the single source of truth for the design rules:

* the four 48.4" long rails, the 22.0" wide end frames, the 24.0" corner
  verticals, the two 21.0" mid uprights and the 27.0" overall height
  (14 extrusions total); inner opening 482.6 mm (19.0") = the 19" panel width;
* the 8U rear rack carried by two 1/4" 6061-T6 rear rack plate strips with
  10-32 UNF tapped EIA holes (clear opening 450.0 mm);
* the provisional 2" x 2" x 1/8" angle-stock server shelf rails bolted to the
  rear verticals and the mid uprights;
* the Torrent upright at the front-right, feet on, front grille forward,
  rear cables/exhaust toward the rack bay, right glass side on the open right
  side, standing on a 1/2" plywood base shelf and sliding straight out the open
  front;
* the 1/4" clear plexiglass top panel set into the top T-slot, its mid-plane
  0.75" below the top of the frame (no side/front plexi panels in this revision);
* the sidecar standing on the same room floor as the RS ULTIMATE platform
  (world Z = -300) and clearing the static rig and the rig's **swept envelope
  over the full actuator-feasible 6-DOF motion range** by 25 mm at the default
  752 x 1020 mm actuator spacing.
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
    PLYWOOD_DENSITY_G_CM3,
    PMMA_DENSITY_G_CM3,
    RACK_CLEAR_OPENING_MM,
    RACK_TAPPED_HOLE_MM,
    RACK_THREAD,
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
    TORRENT_DEPTH_MM,
    TORRENT_HEIGHT_MM,
    TORRENT_WIDTH_MM,
    SidecarSpec,
)
from .profiles import mass_kg_per_m
from .rack_plate import rack_plate_key, rack_plate_tapped_holes_xz
from .shelf_rails import shelf_rail_key
from .torrent_mount import TORRENT_FRAME, TORRENT_VARIANT, torrent_bbox_world

ALUMINIUM_DENSITY_G_CM3 = 2.70
MIN_MONITOR_ARM_CLEARANCE_MM = 50.0
MIN_MOTION_CLEARANCE_MM = 5.0
MIN_PC_TOP_CLEARANCE_MM = 10.0
MIN_RAIL_BOLT_OVERLAP_MM = 30.0
MIN_SHELF_BEARING_MM = 5.0
MIN_PLATE_HOLE_MARGIN_MM = 2.0
MIN_TOP_PANEL_ENGAGEMENT_MM = 3.0

#: Top frame members whose upper T-slot captures the top panel edges; their
#: AABBs intentionally overlap the panel by the 6.35 mm engagement.
_TOP_SLOT_CAPTURE = frozenset(
    (
        "long-rail-top-left",
        "long-rail-top-right",
        "end-back-horizontal-top",
        "end-front-horizontal-top",
    )
)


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


def shelf_rail_bolt_overlap_mm(spec: SidecarSpec = SIDECAR) -> float:
    """Bolt overlap of a shelf rail on the rear verticals / mid uprights (mm)."""
    mid_y0, mid_y1 = spec.mid_upright_y_mm
    return mid_y1 - mid_y0  # 76.2


def shelf_rail_bearing_mm(spec: SidecarSpec = SIDECAR) -> tuple[float, float]:
    """Bearing of a chassis filling the strip opening on the shelf flanges (mm)."""
    size = spec.shelf_rail_size_mm
    ox0, ox1 = spec.rack_plate_opening_x_mm
    left_inner = spec.rail_short_mm + size  # 88.9
    right_inner = spec.width_mm - spec.rail_short_mm - size  # 469.9
    return (max(0.0, left_inner - ox0), max(0.0, ox1 - right_inner))  # (34.5, 34.5)


def _angle_section_mm2(size: float, thickness: float) -> float:
    """Area of a true size x size x thickness equal-leg angle."""
    return size * size - (size - thickness) ** 2


def rack_plate_mass_kg(spec: SidecarSpec = SIDECAR) -> float:
    """Planning mass of the two 1/4" 6061-T6 tapped rack plate strips (kg)."""
    w, h = spec.rack_plate_strip_mm
    t = spec.rack_plate_mm
    r = spec.rack_plate_corner_mm
    corner_loss = (4.0 - math.pi) * r * r
    tapped_area = math.pi * (RACK_TAPPED_HOLE_MM / 2.0) ** 2
    bolt_area = math.pi * (spec.rack_plate_bolt_hole_mm / 2.0) ** 2
    n_holes_per_strip = len(spec.rack_hole_z_mm)  # 24 per strip (8U)
    n_bolts_per_strip = len(spec.rack_plate_bolt_z_per_strip_mm)  # 6 per strip
    area_per_strip = (w * h - corner_loss) - n_holes_per_strip * tapped_area - n_bolts_per_strip * bolt_area
    return 2.0 * area_per_strip * t / 1000.0 * ALUMINIUM_DENSITY_G_CM3 / 1000.0


def shelf_rail_mass_kg(spec: SidecarSpec = SIDECAR) -> float:
    """Planning mass of the provisional pair of aluminium angle shelf rails (kg)."""
    area = _angle_section_mm2(spec.shelf_rail_size_mm, spec.shelf_rail_thickness_mm)
    return 2.0 * area * spec.shelf_rail_len_mm / 1000.0 * ALUMINIUM_DENSITY_G_CM3 / 1000.0


def top_panel_mass_kg(spec: SidecarSpec = SIDECAR) -> float:
    """Planning mass of the 1/4" clear plexiglass top panel (kg)."""
    w, length = spec.top_panel_outer_mm
    return w * length * spec.top_panel_mm / 1000.0 * PMMA_DENSITY_G_CM3 / 1000.0


def base_shelf_mass_kg(spec: SidecarSpec = SIDECAR) -> float:
    """Planning mass of the 1/2" plywood PC base shelf (full-width back + tongue) (kg)."""
    y0, y1 = spec.pc_base_y_mm
    back = spec.width_mm * (y1 - y0)
    tongue = spec.inner_width_mm * (spec.length_mm - y1)
    return (back + tongue) * spec.pc_base_mm / 1000.0 * PLYWOOD_DENSITY_G_CM3 / 1000.0


def sidecar_boxes_world(
    spec: SidecarSpec = SIDECAR,
) -> list[tuple[str, tuple[float, float, float], tuple[float, float, float]]]:
    """World axis-aligned bounding boxes of every sidecar part (from the layout)."""
    ox, oy, oz = spec.world_origin_mm
    w, length, h = spec.width_mm, spec.length_mm, spec.height_mm
    s, l = spec.rail_short_mm, spec.rail_long_mm
    end = spec.end_frame_depth_mm

    def add(name: str, x0, x1, y0, y1, z0, z1) -> None:
        boxes.append((name, (ox + x0, oy + y0, oz + z0), (ox + x1, oy + y1, oz + z1)))

    boxes: list[tuple[str, tuple[float, float, float], tuple[float, float, float]]] = []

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

    # 2 mid uprights, half way along, between the bottom and top long rails
    my0, my1 = spec.mid_upright_y_mm
    add("mid-upright-left", 0.0, s, my0, my1, spec.rack_z0_mm, h - l)
    add("mid-upright-right", w - s, w, my0, my1, spec.rack_z0_mm, h - l)

    # two narrow rack plate strips (on the back face of the rear end frame)
    pt = spec.rack_plate_mm
    pw = spec.rack_strip_width_mm
    add("rack-plate-left", 0.0, pw, -pt, 0.0, 0.0, h)
    add("rack-plate-right", w - pw, w, -pt, 0.0, 0.0, h)

    # provisional angle-stock server shelf rails
    sy0, sy1 = spec.shelf_rail_y_mm
    sz0, sz1 = spec.shelf_rail_z_mm
    shelf = spec.shelf_rail_size_mm
    add("shelf-rail-left", s, s + shelf, sy0, sy1, sz0, sz1)
    add("shelf-rail-right", w - s - shelf, w - s, sy0, sy1, sz0, sz1)

    # 1/4" plexiglass top panel set into the top T-slot (edges overlap the top members' slots)
    tx0, tx1 = spec.top_panel_x_mm
    ty0, ty1 = spec.top_panel_y_mm
    tz0, tz1 = spec.top_panel_z_mm
    add("top-panel", tx0, tx1, ty0, ty1, tz0, tz1)

    # 1/2" plywood PC base shelf: full-width back + front tongue
    bz0, bz1 = spec.pc_base_z0_mm, spec.pc_z_bottom_mm
    by0, by1 = spec.pc_base_y_mm
    add("pc-base-rear", 0.0, w, by0, by1, bz0, bz1)
    add("pc-base-tongue", s, w - s, by1, length, bz0, bz1)

    # Torrent (upright at the front-right)
    add("torrent", spec.pc_x0_mm, spec.pc_x1_mm, spec.pc_y0_mm, spec.pc_y1_mm, spec.pc_z_bottom_mm, spec.pc_z_top_mm)
    return boxes


def estimate_mass_kg(spec: SidecarSpec = SIDECAR) -> dict[str, float]:
    """Planning mass estimate (kg) of the sidecar and its Torrent."""
    extrusions = total_extrusion_length_mm(spec) / 1000.0 * mass_kg_per_m()
    plate = rack_plate_mass_kg(spec)
    shelves = shelf_rail_mass_kg(spec)
    top_panel = top_panel_mass_kg(spec)
    base_shelf = base_shelf_mass_kg(spec)
    torrent = VARIANTS[TORRENT_VARIANT].net_weight_kg
    sidecar = extrusions + plate + shelves + top_panel + base_shelf
    return {
        "extrusions_kg": round(extrusions, 2),
        "rack_plate_kg": round(plate, 2),
        "shelf_rails_kg": round(shelves, 2),
        "top_panel_kg": round(top_panel, 2),
        "base_shelf_kg": round(base_shelf, 2),
        "torrent_kg": round(torrent, 2),
        "sidecar_kg": round(sidecar, 2),
        "total_kg": round(sidecar + torrent, 2),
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
        and groups.get("rig") == 98
        and groups.get("upper") == 17
        and groups.get("static") == 22
        and groups.get("horizontal") == 6
        and near(rig_lo[0], -580.73)
        and near(rig_hi[0], 1160.73)
        and near(rig_lo[1], 0.0)
        and near(rig_hi[1], 1450.0)
        and near(rig_lo[2], RIG_FLOOR_Z_MM)
        and near(rig_hi[2], 1210.0)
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
    y_window = (oy - spec.rack_plate_mm, oy + spec.length_mm)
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
    world_right = spec.world_right_face_x_mm
    sidecar_top_world = oz + h

    # rack numbers
    pitch = spec.rack_hole_columns_mm
    col_l, col_r = spec.rack_hole_columns_x_mm
    rack_open_w = spec.inner_width_mm
    rack_open_h = h - 2.0 * s
    rack_opening = spec.rack_opening_width_mm

    # PC upright at the front-right
    pc_w, pc_d, pc_h = TORRENT_WIDTH_MM, TORRENT_DEPTH_MM, TORRENT_HEIGHT_MM
    front_top_underside = h - s  # 647.7
    front_bottom_top = s  # 38.1
    top_clearance = spec.pc_top_clearance_mm
    bottom_clearance = spec.pc_z_bottom_mm - front_bottom_top  # 50.8
    side_clear_l = spec.pc_x_left_clear_mm  # 230.6
    side_clear_r = (w - s) - spec.pc_x1_mm  # 10.0

    # 1/4" plexiglass top panel in the top T-slot
    tp_t = spec.top_panel_mm
    tp_e = spec.top_panel_engagement_mm
    tp_x0, tp_x1 = spec.top_panel_x_mm
    tp_y0, tp_y1 = spec.top_panel_y_mm
    tp_z0, tp_z1 = spec.top_panel_z_mm
    tp_center = spec.top_panel_z_center_mm
    inner_x0, inner_x1 = spec.top_panel_inner_x_mm
    inner_y0, inner_y1 = spec.top_panel_inner_y_mm
    tp_top_below = spec.top_panel_top_below_frame_top_mm  # 15.875
    tp_under_below = h - tp_z0  # 22.225
    tp_pc_clearance = spec.top_panel_to_pc_mm  # 44.675
    tp_w, tp_len = spec.top_panel_outer_mm  # 495.3, 1242.06

    boxes = sidecar_boxes_world(spec)

    # forward sweep of the upright PC out the open front (no front door in v0.7)
    swept = (
        (spec.pc_x0_mm, spec.pc_y1_mm, spec.pc_z_bottom_mm),
        (spec.pc_x1_mm, length + 1.0, spec.pc_z_top_mm),
    )
    blockers = []
    for name, lo, hi in boxes:
        if name in ("torrent", "pc-base-rear", "pc-base-tongue"):
            continue
        local_lo = (lo[0] - ox, lo[1] - oy, lo[2] - oz)
        local_hi = (hi[0] - ox, hi[1] - oy, hi[2] - oz)
        if _bbox_overlap((local_lo, local_hi), swept, tol=0.05):
            blockers.append(name)

    # junction disjointness (touching allowed; top-panel edges sit in the four top slots)
    overlaps = []
    slot_pairs = 0
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i][0], boxes[j][0]
            if (a == "top-panel" and b in _TOP_SLOT_CAPTURE) or (
                b == "top-panel" and a in _TOP_SLOT_CAPTURE
            ):
                slot_pairs += 1
                continue
            if _bbox_overlap((boxes[i][1], boxes[i][2]), (boxes[j][1], boxes[j][2]), tol=0.05):
                overlaps.append(f"{a}/{b}")

    # rack plate strips
    strip_w, strip_h = spec.rack_plate_strip_mm
    pt = spec.rack_plate_mm
    tapped = rack_plate_tapped_holes_xz(spec)
    bolt_holes = spec.rack_plate_bolt_holes_xz_mm
    hole_edge_margin = strip_w - (col_l + RACK_TAPPED_HOLE_MM / 2.0)  # 5.5431
    plate_ok = (
        len(tapped) == 2 * spec.rack_units * 3  # 24 per strip for 8U
        and len(bolt_holes) == 12
        and abs(col_r - col_l - EIA_HOLE_COLUMNS_MM) < 0.01
        and abs(rack_opening - RACK_CLEAR_OPENING_MM) < 0.01
        and abs(pt - 6.35) < 0.01
        and abs(strip_w - 54.4) < 0.01
        and abs(strip_h - h) < 1e-9
        and abs(spec.rack_hole_z_mm[0] - (spec.rack_z0_mm + 6.35)) < 1e-9
        and abs(spec.rack_hole_z_mm[-1] - (spec.rack_z1_mm - 6.35)) < 1e-9
        and hole_edge_margin >= MIN_PLATE_HOLE_MARGIN_MM
        and spec.rack_plate_y_mm == (-pt, 0.0)
    )

    # provisional shelf rails
    sh_size = spec.shelf_rail_size_mm
    sh_y0, sh_y1 = spec.shelf_rail_y_mm
    sh_z0, sh_z1 = spec.shelf_rail_z_mm
    sh_overlap = shelf_rail_bolt_overlap_mm(spec)
    sh_bearing_l, sh_bearing_r = shelf_rail_bearing_mm(spec)
    my0, my1 = spec.mid_upright_y_mm
    shelf_ok = (
        abs(spec.shelf_rail_len_mm - sh_y1) < 1e-9
        and sh_y0 == 0.0
        and abs(sh_y1 - my1) < 1e-9  # ends flush with the mid uprights' front face
        and abs(sh_z1 - spec.shelf_rail_top_z_mm) < 1e-9
        and abs(spec.shelf_rail_top_z_mm - (spec.rack_z0_mm + 44.45)) < 1e-9
        and abs(sh_z0 - (sh_z1 - sh_size)) < 1e-9
        and sh_z0 > s
        and abs(sh_size - 50.8) < 0.01
        and abs(spec.shelf_rail_thickness_mm - 3.175) < 0.01
        and sh_overlap >= MIN_RAIL_BOLT_OVERLAP_MM
        and min(sh_bearing_l, sh_bearing_r) >= MIN_SHELF_BEARING_MM
    )

    # top panel in the top T-slot
    top_ok = (
        abs(tp_t - 6.35) < 0.01
        and abs(tp_e - 6.35) < 0.01
        and tp_e >= MIN_TOP_PANEL_ENGAGEMENT_MM
        and tp_e <= 11.0  # 1530 slot total depth
        and abs(spec.top_panel_centre_below_top_mm - 19.05) < 0.01
        and abs(tp_center - (h - 19.05)) < 1e-9
        and abs(tp_top_below - 15.875) < 1e-9  # top face 0.625" below frame top
        and abs(tp_under_below - 22.225) < 1e-9  # underside 0.875" below frame top
        and abs(tp_x0 - (inner_x0 - tp_e)) < 1e-9
        and abs(tp_x1 - (inner_x1 + tp_e)) < 1e-9
        and abs(tp_y0 - (inner_y0 - tp_e)) < 1e-9
        and abs(tp_y1 - (inner_y1 + tp_e)) < 1e-9
        and abs(tp_w - 495.3) < 0.01
        and abs(tp_len - 1242.06) < 0.01
        and tp_z0 > spec.pc_z_top_mm
    )

    # PC base shelf
    base_ok = (
        abs(spec.pc_base_mm - 12.7) < 0.01
        and abs(spec.pc_z_bottom_mm - (spec.rack_z0_mm + spec.pc_base_mm)) < 1e-9
        and abs(spec.pc_base_y_mm[0] - spec.pc_y0_mm) < 1e-9
        and abs(spec.pc_base_y_mm[1] - spec.pc_y1_mm) < 1e-9
        and abs((spec.pc_base_y_mm[1] - spec.pc_base_y_mm[0]) - TORRENT_DEPTH_MM) < 1e-9
        and abs((spec.width_mm - 2.0 * s) - spec.inner_width_mm) < 1e-9
    )

    cut = {f"{k:g}": v for k, v in cut_list(spec).items()}
    mass = estimate_mass_kg(spec)
    monitor_lowest_static = min(
        RIG_MONITOR_ARM_Z_MM[0], RIG_LEFT_VESA_Z_MM[0], RIG_MONITOR_SHELL_Z_MM[0]
    )
    monitor_clr = monitor_lowest_static - sidecar_top_world
    arm_clr = RIG_MONITOR_ARM_Z_MM[0] - sidecar_top_world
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
                round(spec.mid_upright_len_mm, 3): 2,
            }
            and sum(cut_list(spec).values()) == 14
            and abs(s - 38.1) < 1e-9
            and abs(l - 76.2) < 1e-9
            and abs(length - 1381.76) < 0.01
            and abs(h - 685.8) < 0.01
            and abs(total_extrusion_length_mm(spec) - 10657.84) < 0.01,
            f"4 x 1530 x {spec.long_rail_mm:.2f} mm (48.4 in) left/right beams, {s:g} mm (1.5 in) wide x "
            f"{l:g} mm (3.0 in) tall, butted between the front and back end frames; overall length "
            f"{length:.2f} mm (54.4 in), height {h:.2f} mm (27.0 in); complete 1530 cut list = 14 pieces: "
            f"4 x 48.4 in, 4 x 22.0 in (end-frame horizontals), 4 x 24.0 in (corner verticals), 2 x 21.0 in "
            f"(mid uprights), {total_extrusion_length_mm(spec) / 1000.0:.3f} m",
        ),
        FitCheck(
            "end_frames",
            cut_list(spec)[round(w, 3)] == 4
            and cut_list(spec)[round(spec.end_vertical_len_mm, 3)] == 4
            and abs(w - 558.8) < 0.01
            and abs(spec.inner_width_mm - 482.6) < 0.01
            and abs(end - 76.2) < 1e-9,
            f"front + back end frames each: 2 horizontals {w:g} mm (22.0 in) x {s:g} mm tall x {end:g} mm deep "
            f"+ 2 verticals {spec.end_vertical_len_mm:g} mm (24.0 in) x {s:g} mm wide butted between them -> a "
            f"1.5 in bezel all the way around; clear width between the uprights {spec.inner_width_mm:g} mm "
            f"(19.0 in = the 19 in EIA panel width; 1.5 + 19 + 1.5 = 22.0 in)",
        ),
        FitCheck(
            "mid_uprights",
            cut_list(spec)[round(spec.mid_upright_len_mm, 3)] == 2
            and abs(spec.mid_upright_len_mm - 533.4) < 0.01
            and abs(spec.mid_upright_centre_y_mm - length / 2.0) < 1e-9
            and abs(spec.mid_upright_len_mm - (h - 2.0 * l)) < 1e-9
            and sh_overlap >= MIN_RAIL_BOLT_OVERLAP_MM,
            f"2 x 1530 x {spec.mid_upright_len_mm:g} mm (21.0 in = 12U) mid uprights, 1.5 in wide x 3.0 in deep, "
            f"centred half way along the sidecar at Y {spec.mid_upright_centre_y_mm:g} mm (Y {my0:g}..{my1:g}), "
            f"X 0..{s:g} and {w - s:g}..{w:g}, butted between the bottom/top long beams (Z {spec.rack_z0_mm:g}.."
            f"{h - l:g}); inner faces give the mid bolt station for the server shelf rails ({sh_overlap:.1f} mm overlap)",
        ),
        FitCheck(
            "rack_19inch",
            abs(pitch - EIA_HOLE_COLUMNS_MM) < 0.01
            and spec.rack_units == 8
            and abs(spec.rack_z1_mm - spec.rack_z0_mm - 355.6) < 0.01
            and abs(rack_opening - RACK_CLEAR_OPENING_MM) < 0.01
            and abs(rack_open_w - EIA_PANEL_WIDTH_MM) < 0.01
            and rack_open_h >= spec.rack_z1_mm - spec.rack_z0_mm
            and abs(spec.rack_depth_mm - 767.91) < 0.01
            and abs(spec.rack_frame_depth_mm - 685.36) < 0.01,
            f"{spec.rack_units}U rack space (U space {spec.rack_units * 44.45:g} mm) Z {spec.rack_z0_mm:g}.."
            f"{spec.rack_z1_mm:g} (4U of open bay above it to the top beams at Z {h - l:g}); EIA hole columns "
            f"{pitch:.4f} mm (18.312 in) apart at local X {col_l:.4f} / {col_r:.4f} on the plate strips; "
            f"mounting face Y {spec.rack_mounting_face_y_mm:g} (strip rear face) to the PC rear face Y "
            f"{spec.rack_y1_mm:g} = {spec.rack_depth_mm:g} mm ({spec.rack_depth_mm / 25.4:.2f} in) usable depth "
            f"(frame bay behind the back end frame {spec.rack_frame_depth_mm:g} mm = {spec.rack_frame_depth_mm / 25.4:.2f} in); "
            f"back opening {rack_open_w:g} x {rack_open_h:g} mm = 19.0 in wide between the rear uprights: the "
            f"19 in panel ({EIA_PANEL_WIDTH_MM:g} mm) spans exactly upright to upright and bolts onto the strip "
            f"rear faces; clear opening between the plate strips {rack_opening:g} mm (17.72 in)",
        ),
        FitCheck(
            "rack_plate",
            plate_ok,
            f"two narrow tapped rear rack plate strips ({rack_plate_key(spec)}): 1/4 in (6.35 mm) 6061-T6 aluminium, "
            f"{strip_w:g} x {strip_h:g} mm each - left X 0..{strip_w:g}, right X {w - strip_w:g}..{w:g} - bolted "
            f"onto the back face of the rear end frame (Y {spec.rack_plate_y_mm[0]:g}..{spec.rack_plate_y_mm[1]:g}); "
            f"{len(bolt_holes)} x O{spec.rack_plate_bolt_hole_mm:g} mounting holes on the slot centres "
            f"({len(spec.rack_plate_bolt_z_per_strip_mm)} per strip: X {s / 2.0:g} / {w - s / 2.0:g} at Z "
            f"{' / '.join(f'{z:g}' for z in spec.rack_plate_bolt_z_per_strip_mm)}); clear opening between the "
            f"strips {rack_opening:g} mm (17.72 in, the 19 in rack's ~17.75 in opening) full height, nothing across "
            f"the top/bottom; {len(tapped) // 2} x {RACK_THREAD} tapped EIA holes per strip ({len(tapped)} total, "
            f"3 per U per column, 8U, modelled at the {RACK_TAPPED_HOLE_MM:.2f} mm tap drill) at X {col_l:.4f} / "
            f"{col_r:.4f}, {hole_edge_margin:.2f} mm of strip inboard of the hole - no cage nuts",
        ),
        FitCheck(
            "shelf_rails",
            shelf_ok,
            f"provisional angle-stock server shelf rails ({shelf_rail_key(spec)}): 2 x 2 x 1/8 in aluminium angle, "
            f"{spec.shelf_rail_len_mm:g} mm (28.7 in) long, Y {sh_y0:g}..{sh_y1:g} (strip inner face to the mid "
            f"uprights' front face), at X {s:g}..{s + sh_size:g} and {w - s - sh_size:g}..{w - s:g}; shelf top face "
            f"Z {sh_z1:g} (bottom of U1; vertical leg Z {sh_z0:g}..{sh_z1 - spec.shelf_rail_thickness_mm:g}, clears "
            f"the bottom end-frame horizontals at Z 0..{s:g}); bolted to the rear end-frame verticals and the mid "
            f"uprights ({sh_overlap:.1f} mm overlap each); bearing {sh_bearing_l:.2f} mm per side under a "
            f"{rack_opening:g} mm-wide chassis; add one pair per server U",
        ),
        FitCheck(
            "monitor_clearance",
            monitor_clr >= MIN_MONITOR_ARM_CLEARANCE_MM and arm_clr >= MIN_MONITOR_ARM_CLEARANCE_MM,
            f"sidecar top at world Z = {sidecar_top_world:g} mm on the room floor ({RIG_FLOOR_Z_MM:g}); left monitor "
            f"hardware starts at Z = {monitor_lowest_static:g} mm (VESA plate / monitor shell) and the arm "
            f"underside at {RIG_MONITOR_ARM_Z_MM[0]:g} mm (sim-rig @ e2d9fb7): {monitor_clr:.1f} / "
            f"{arm_clr:.1f} mm above the sidecar top at rest; motion envelopes are covered by rig_motion_swept",
        ),
        FitCheck(
            "rig_motion_clearance",
            swept_gap >= MIN_MOTION_CLEARANCE_MM - 1e-9
            and abs(spec.rig_motion_clearance_mm - 25.0) < 1e-9
            and abs(world_right - (spec.rig_swept_left_x_mm - spec.rig_motion_clearance_mm)) < 1e-9
            and abs(spec.world_origin_mm[2] - RIG_FLOOR_Z_MM) < 1e-9
            and abs(spec.static_clearance_to_platform_mm - 93.0) < 0.01
            and abs(spec.static_clearance_to_chassis_mm - 313.0) < 0.01,
            f"sidecar right face X = {world_right:.2f} mm, rig swept left reach X = "
            f"{spec.rig_swept_left_x_mm:.1f} mm (full actuator-feasible 6-DOF range, sidecar Y/Z window): "
            f"{swept_gap:.1f} mm motion clearance; at rest: {spec.static_clearance_to_platform_mm:.1f} mm to "
            f"the static RS platform footprint (X {RIG_STATIC_PLATFORM_LEFT_X_MM:.0f}) and "
            f"{spec.static_clearance_to_chassis_mm:.1f} mm to the rig's left uprights (X "
            f"{RIG_CHASSIS_LEFT_X_MM:.0f}); floor Z = {spec.world_origin_mm[2]:g}",
        ),
        FitCheck(
            "pc_upright_inside",
            abs(spec.pc_x1_mm - (w - s - spec.pc_right_inset_mm)) < 1e-9
            and abs((spec.pc_x1_mm - spec.pc_x0_mm) - pc_w) < 1e-9
            and abs(spec.pc_y1_mm - (length - end)) < 1e-9
            and abs((spec.pc_y1_mm - spec.pc_y0_mm) - pc_d) < 1e-9
            and abs((spec.pc_z_top_mm - spec.pc_z_bottom_mm) - pc_h) < 1e-9
            and abs(spec.pc_z_bottom_mm - 88.9) < 1e-9
            and base_ok,
            f"Torrent TG upright at the front-right, feet on: X {spec.pc_x0_mm:g}..{spec.pc_x1_mm:g} ({pc_w:g} mm "
            f"wide, {spec.pc_right_inset_mm:g} mm clear of the right uprights, {side_clear_l:.1f} mm to the "
            f"left ones), Y {spec.pc_y0_mm:g}..{spec.pc_y1_mm:g} ({pc_d:g} mm deep; front grille flush with the "
            f"inner face of the front end frame, rear panel/cables at Y {spec.pc_y0_mm:g} facing the rack bay, "
            f"which runs flush up to it), Z {spec.pc_z_bottom_mm:g}..{spec.pc_z_top_mm:g} ({pc_h:g} mm tall on its "
            f"feet on the 1/2 in plywood base shelf at Z {spec.pc_z_bottom_mm:g}); top clearance "
            f"{top_clearance:.2f} mm below the front top bezel underside at Z {front_top_underside:g} and "
            f"{tp_pc_clearance:.2f} mm below the top panel underside at Z {tp_z0:g}",
        ),
        FitCheck(
            "torrent_orientation",
            tuple(tuple(v) for v in TORRENT_FRAME) == ((-1.0, 0.0, 0.0), (0.0, -1.0, 0.0), (0.0, 0.0, 1.0))
            and VARIANTS[TORRENT_VARIANT].left_panel_material == "glass"
            and VARIANTS[TORRENT_VARIANT].right_panel_material == "glass",
            "Torrent TG upright, turned 180 deg about Z: case front grille faces +Y (the front / pedal end, open "
            "intake); rear panel, exhaust and all cables face -Y straight into the rack bay toward the servers; "
            "case top lid with the I/O panel is up (I/O to be relocated onto the rig); right glass side faces +X, "
            "the open right side, so the glass side is visible from the right; no side or lower front plexi "
            "panels are modelled in v0.7",
        ),
        FitCheck(
            "pc_slides_out_front",
            top_clearance >= MIN_PC_TOP_CLEARANCE_MM
            and bottom_clearance > 0.0
            and side_clear_l > 0.0
            and side_clear_r > 0.0
            and not blockers,
            f"front opening {rack_open_w:g} x {rack_open_h:g} mm; the upright PC passes with {side_clear_l:.1f} mm "
            f"left / {side_clear_r:.1f} mm right, {top_clearance:.2f} mm above (top under the bezel underside at "
            f"Z {front_top_underside:g}); forward sweep Y {spec.pc_y1_mm:g}..{length + 1.0:g} clear of everything "
            f"in the model"
            + ("" if not blockers else " EXCEPT: " + ", ".join(blockers))
            + " - the front is open (no front door panel in this revision); the PC and its base-shelf tongue "
            "slide straight out",
        ),
        FitCheck(
            "pc_base_shelf",
            base_ok,
            f"1/2 in (12.7 mm) plywood PC base shelf at Z {spec.pc_base_z0_mm:g}..{spec.pc_z_bottom_mm:g}: back part "
            f"{w:g} x {spec.pc_base_y_mm[1] - spec.pc_base_y_mm[0]:g} mm (Y {spec.pc_base_y_mm[0]:g}.."
            f"{spec.pc_base_y_mm[1]:g}) resting on both bottom long beams under the whole PC, plus a "
            f"{spec.inner_width_mm:g} mm wide tongue (X {s:g}..{w - s:g}) through the front opening to the front "
            f"face (Y {spec.pc_base_y_mm[1]:g}..{length:g}); the PC's feet rest on it and it carries the PC out "
            f"the front",
        ),
        FitCheck(
            "top_panel",
            top_ok,
            f"1/4 in (6.35 mm) clear plexiglass top panel {tp_w:g} x {tp_len:g} mm ({tp_w / 25.4:.1f} x "
            f"{tp_len / 25.4:.1f} in), X {tp_x0:g}..{tp_x1:g}, Y {tp_y0:g}..{tp_y1:g}, Z {tp_z0:g}..{tp_z1:g}: "
            f"edges set {tp_e:g} mm into the upper T-slot of the top long beams (inner faces X {inner_x0:g} / "
            f"{inner_x1:g}) and the top end-frame horizontals (inner faces Y {inner_y0:g} / {inner_y1:g}); "
            f"mid-plane Z {tp_center:g} = 0.75 in (19.05 mm) below the top of the frame on the T-slot centre line, "
            f"top face Z {tp_z1:g} = 0.625 in ({tp_top_below:g} mm) below the frame top, underside Z {tp_z0:g} = "
            f"0.875 in ({tp_under_below:g} mm) below the frame top = {tp_pc_clearance:.3f} mm above the upright PC "
            f"top; the 7.6 mm slot mouth / 11 mm depth take the 6.35 mm sheet; no cleats or fasteners modelled; "
            f"no side or lower front plexi panels",
        ),
        FitCheck(
            "junctions_disjoint",
            not overlaps and slot_pairs == 4,
            f"all {len(boxes)} sidecar parts/boxes (frame, rack strips, shelf rails, top panel, PC base shelf, "
            f"Torrent) have disjoint bounding boxes, touching allowed; the top panel overlaps only the four top "
            f"frame members' slot zones (intentional {tp_e:g} mm T-slot capture, {slot_pairs} pairs)"
            if not overlaps and slot_pairs == 4
            else "overlapping parts: " + ", ".join(overlaps)
            + (f"; slot pairs {slot_pairs} != 4" if slot_pairs != 4 else ""),
        ),
    ]
    if rig_bodies is not None:
        _rig_reference_checks(spec, rig_bodies, checks)

    def r(v: float, n: int = 3) -> float:
        return round(float(v), n)

    dimensions = {
        "sidecar_frame": [r(w), r(length), r(h)],
        "sidecar_overall": [r(w), r(length + pt), r(h)],  # frame + rear rack strips (no side/front panels)
        "world_min": [r(ox), r(oy - pt), r(oz)],
        "world_max": [r(world_right), r(oy + length), r(oz + h)],
        "inner_width": [r(spec.inner_width_mm)],
        "torrent_world": [list(map(r, v)) for v in torrent_bbox_world(spec)],
        "pc_top_z": [r(spec.pc_z_top_mm)],
        "pc_top_clearance": [r(top_clearance)],
        "pc_top_panel_clearance": [r(tp_pc_clearance)],
        "pc_across": [r(pc_w)],
        "front_opening": [r(rack_open_w), r(rack_open_h)],
        "front_side_clearance": [r(side_clear_l)],
        "rack_to_pc_gap": [r(spec.rack_y1_mm - spec.rack_y1_mm)],
        "rack_opening_width": [r(rack_opening)],
        "rack_depth": [r(spec.rack_depth_mm)],
        "rack_frame_depth": [r(spec.rack_frame_depth_mm)],
        "rack_plate_thickness": [r(pt)],
        "rack_plate_strip_width": [r(strip_w)],
        "rack_plate_strip_height": [r(strip_h)],
        "mid_upright_centre_y": [r(spec.mid_upright_centre_y_mm)],
        "mid_upright_len": [r(spec.mid_upright_len_mm)],
        "top_panel_x": [r(tp_x0), r(tp_x1)],
        "top_panel_y": [r(tp_y0), r(tp_y1)],
        "top_panel_z": [r(tp_z0), r(tp_z1)],
        "top_panel_centre_z": [r(tp_center)],
        "top_panel_size": [r(tp_w), r(tp_len), r(tp_t)],
        "top_panel_engagement": [r(tp_e)],
        "pc_base_z": [r(spec.pc_base_z0_mm), r(spec.pc_z_bottom_mm)],
        "pc_base_size": [r(w), r(spec.length_mm - spec.pc_y0_mm), r(spec.pc_base_mm)],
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
        "u_space_mm": r(spec.rack_units * 44.45),
        "depth_mm": r(spec.rack_depth_mm),
        "frame_bay_depth_mm": r(spec.rack_frame_depth_mm),
        "hole_columns_x_mm": [r(v, 4) for v in spec.rack_hole_columns_x_mm],
        "depth_mm_z": [r(spec.rack_z0_mm), r(spec.rack_z1_mm)],
        "rack_y_mm": [r(spec.rack_y0_mm), r(spec.rack_y1_mm)],
        "clear_opening_mm": r(rack_opening),
        "opening_mm": [r(rack_opening), r(spec.rack_units * 44.45)],
        "plate_strips": 2,
        "plate_strip_mm": [r(strip_w), r(strip_h)],
        "plate_thickness_mm": r(pt),
        "plate_holes": len(tapped),
        "hole_mm": r(RACK_TAPPED_HOLE_MM),
        "plate_hole_thread": RACK_THREAD,
        "plate_bolt_holes": len(bolt_holes),
        "plate_bolt_hole_mm": r(spec.rack_plate_bolt_hole_mm),
        "panel_width_mm": r(EIA_PANEL_WIDTH_MM),
        "back_opening_mm": [r(rack_open_w), r(rack_open_h)],
        "shelf_top_z_mm": r(spec.shelf_rail_top_z_mm),
        "shelf_bearing_mm": [r(sh_bearing_l), r(sh_bearing_r)],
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
    "base_shelf_mass_kg",
    "check_sidecar",
    "estimate_mass_kg",
    "rack_plate_mass_kg",
    "shelf_rail_bearing_mm",
    "shelf_rail_bolt_overlap_mm",
    "shelf_rail_mass_kg",
    "sidecar_boxes_world",
    "top_panel_mass_kg",
]
