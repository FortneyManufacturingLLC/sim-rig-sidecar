# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Fit, clearance and mass checks for the Sim-Rig-Sidecar (concept v0.2).

:func:`check_sidecar` is the single source of truth for the design rules:

* the four 48.4" long rails, the 1.5" bezel end frames and overall 54.4" length;
* the 19-inch, 12U, 24-inch-deep rear rack;
* the Torrent seated **inside** the frame at the very top: top face 1.5" below
  the top of the frame, glass panel up, controls toward the rig, rear at the
  front (pedal end) so it **slides out the front**;
* the provisional 2" x 2" x 1/8" angle slide rails carrying it;
* the plexiglass hole rows on the 1530 slot centres;
* clearance to the sim rig and its left monitor hardware - and, when the rig
  bodies from the pinned ``sim-rig`` package are supplied, an actual
  bounding-box overlap test against every rig body.
"""
from __future__ import annotations

from dataclasses import dataclass

from fractal_torrent.params import VARIANTS

from .frame import cut_list, total_extrusion_length_mm
from .params import (
    EIA_HOLE_COLUMNS_MM,
    EIA_PANEL_WIDTH_MM,
    RIG_LEFT_FLOOR_X_MM,
    RIG_LEFT_VESA_Y_MM,
    RIG_LEFT_VESA_Z_MM,
    RIG_MONITOR_ARM_Z_MM,
    RIG_MONITOR_PIVOT_Y_MM,
    RIG_MONITOR_PIVOT_Z_MM,
    SIDECAR,
    TORRENT_HEIGHT_MM,
    SidecarSpec,
)
from .plexi import front_panel_holes, side_panel_hole_rows_z, side_panel_holes
from .profiles import mass_kg_per_m
from .slide_rails import slide_rail_section_pts
from .torrent_mount import TORRENT_FRAME, TORRENT_VARIANT, torrent_bbox_world

PMMA_DENSITY_G_CM3 = 1.19
ALUMINIUM_DENSITY_G_CM3 = 2.70
MIN_MONITOR_ARM_CLEARANCE_MM = 50.0
MIN_RIG_GAP_MM = 20.0
MIN_FRONT_SIDE_CLEARANCE_MM = 10.0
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

    # rear rack: 4 posts, 2 flat top rails (full width), 2 flat bottom rails
    post_x = spec.rack_post_centres_x_mm
    for row, y0 in (("rear", spec.rack_y0_mm), ("front", spec.rack_y1_mm - l)):
        add(f"rack-top-rail-{row}", 0.0, w, y0, y0 + l, spec.z_rack_top_bottom_mm, spec.z_rack_top_top_mm)
        add(f"rack-bottom-rail-{row}", s, w - s, y0, y0 + l, 0.0, s)
        for side, xc in (("left", post_x[0]), ("right", post_x[1])):
            add(
                f"rack-post-{row}-{side}",
                xc - s / 2.0,
                xc + s / 2.0,
                y0,
                y0 + l,
                spec.z_rack_bottom_top_mm,
                spec.z_rack_top_bottom_mm,
            )

    # plexiglass panels
    sz0, sz1 = spec.plexi_side_z_mm
    add("plexi-side-left", -p, 0.0, spec.plexi_side_inset_y_mm, length, sz0, sz1)
    add("plexi-side-right", w, w + p, spec.plexi_side_inset_y_mm, length, sz0, sz1)
    fz0, fz1 = spec.plexi_front_z_mm
    add("plexi-front-lower", -p, w + p, length, length + p, fz0, fz1)

    # angle slide rails
    size = spec.slide_rail_size_mm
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
    size, t = spec.slide_rail_size_mm, spec.slide_rail_thickness_mm
    angle_area = size * size - (size - t) * (size - t)
    rails = angle_area * 2.0 * spec.slide_rail_len_mm / 1000.0 * ALUMINIUM_DENSITY_G_CM3 / 1000.0
    torrent = VARIANTS[TORRENT_VARIANT].net_weight_kg
    return {
        "extrusions_kg": round(extrusions, 2),
        "plexi_kg": round(plexi, 2),
        "slide_rails_kg": round(rails, 2),
        "torrent_kg": round(torrent, 2),
        "sidecar_kg": round(extrusions + plexi + rails, 2),
        "total_kg": round(extrusions + plexi + rails + torrent, 2),
    }


def _bbox_overlap(a, b, tol: float = 0.5) -> bool:
    (alo, ahi), (blo, bhi) = a, b
    return all(min(ahi[k], bhi[k]) - max(alo[k], blo[k]) > tol for k in range(3))


def _bounds(boxes):
    lo = [min(b[0][k] for b in boxes) for k in range(3)]
    hi = [max(b[1][k] for b in boxes) for k in range(3)]
    return lo, hi


def _rig_reference_checks(spec: SidecarSpec, rig_boxes, checks: list[FitCheck]) -> None:
    """Checks that need the sim-rig reference bodies."""
    rig_lo, rig_hi = _bounds(rig_boxes)
    floor_parts = [b for b in rig_boxes if b[0][2] < 900.0]
    left_floor_x = min(b[0][0] for b in floor_parts)

    arm_boxes = [b for b in rig_boxes if b[0][0] < -600.0 and b[0][2] > 900.0]
    vesa_boxes = [b for b in rig_boxes if b[0][0] < -430.0 and b[1][2] > 1150.0]
    pivot_boxes = [
        b for b in rig_boxes if -450.0 < b[0][0] < -430.0 and b[0][2] > 900.0 and b[1][0] < -430.0
    ]
    arm_lo, arm_hi = _bounds(arm_boxes)
    vesa_lo, vesa_hi = _bounds(vesa_boxes)
    pivot_lo, pivot_hi = _bounds(pivot_boxes)

    def near(a, b, tol=1.0):
        return abs(a - b) <= tol

    constants_ok = (
        near(left_floor_x, RIG_LEFT_FLOOR_X_MM, 0.1)
        and near(arm_lo[0], -624.7)
        and near(arm_hi[0], -388.7)
        and near(arm_lo[1], 447.4)
        and near(arm_hi[1], 1006.1)
        and near(arm_lo[2], RIG_MONITOR_ARM_Z_MM[0])
        and near(arm_hi[2], RIG_MONITOR_ARM_Z_MM[1])
        and near(vesa_lo[1], RIG_LEFT_VESA_Y_MM[0])
        and near(vesa_hi[1], RIG_LEFT_VESA_Y_MM[1])
        and near(pivot_hi[1], RIG_MONITOR_PIVOT_Y_MM[1])
    )
    checks.append(
        FitCheck(
            "rig_reference",
            constants_ok,
            f"sim-rig bodies: {len(rig_boxes)} solids, envelope X {rig_lo[0]:.1f}..{rig_hi[0]:.1f}; "
            f"left floor body X {left_floor_x:.1f}; left arm X {arm_lo[0]:.1f}..{arm_hi[0]:.1f} "
            f"Z {arm_lo[2]:.1f}..{arm_hi[2]:.1f}; left VESA plate Y {vesa_lo[1]:.1f}..{vesa_hi[1]:.1f}; "
            f"pivot Y {pivot_lo[1]:.1f}..{pivot_hi[1]:.1f}",
        )
    )
    clashes = []
    for name, lo, hi in sidecar_boxes_world(spec):
        for rig_box in rig_boxes:
            if _bbox_overlap((lo, hi), rig_box):
                clashes.append(name)
                break
    checks.append(
        FitCheck(
            "rig_no_overlap",
            not clashes,
            "no sidecar part overlaps any sim-rig body"
            if not clashes
            else "overlaps sim-rig: " + ", ".join(sorted(set(clashes))),
        )
    )


def check_sidecar(
    spec: SidecarSpec = SIDECAR,
    *,
    rig_boxes: list | None = None,
) -> FitReport:
    """Run every sidecar design-rule check (plus rig checks when supplied)."""
    spec.validate()
    ox, oy, _oz = spec.world_origin_mm
    s, l = spec.rail_short_mm, spec.rail_long_mm
    w, length, h = spec.width_mm, spec.length_mm, spec.height_mm
    end = spec.end_frame_depth_mm
    z_pc_top = spec.pc_z_top_mm
    z_pc_bottom = spec.pc_z_bottom_mm
    arm_under = RIG_MONITOR_ARM_Z_MM[0]
    arm_clearance = arm_under - z_pc_top
    monitor_lowest = min(arm_under, RIG_LEFT_VESA_Z_MM[0], RIG_MONITOR_PIVOT_Z_MM[0])
    monitor_clearance = monitor_lowest - h
    world_right = ox + w + spec.plexi_mm
    rig_gap = RIG_LEFT_FLOOR_X_MM - world_right

    # rack numbers
    pitch = spec.rack_hole_columns_mm
    post_outer_span = pitch + s
    clear_between_posts = pitch - s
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
        local_lo = (lo[0] - ox, lo[1] - oy, lo[2])
        local_hi = (hi[0] - ox, hi[1] - oy, hi[2])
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

    # plexi
    rows = side_panel_hole_rows_z(spec)
    bottom_slots = (l / 2.0 - s / 2.0, l / 2.0 + s / 2.0)
    top_centre = spec.z_rack_top_top_mm + l / 2.0
    top_slots = (top_centre - s / 2.0, top_centre + s / 2.0)
    side_cols = spec.plexi_side_hole_columns_y_mm
    side_holes_ok = (
        round(rows[0], 4) in [round(v, 4) for v in bottom_slots]
        and round(rows[1], 4) in [round(v, 4) for v in top_slots]
        and all(end < y < end + spec.long_rail_mm for y in side_cols)
    )
    leg_centres = (s / 2.0, w - s / 2.0)
    front_hole_xs = [round(x, 4) for x in sorted({x for x, _ in front_panel_holes(spec)})]
    front_holes_ok = front_hole_xs == [round(v, 4) for v in leg_centres] and all(
        s < z < h - s for _, z in front_panel_holes(spec)
    ) and spec.plexi_front_z_mm[1] <= z_pc_bottom - 5.0

    cut = {f"{k:g}": v for k, v in cut_list(spec).items()}
    mass = estimate_mass_kg(spec)

    checks: list[FitCheck] = [
        FitCheck(
            "long_rails",
            abs(spec.long_rail_mm - 1229.36) < 0.01
            and cut_list(spec)[round(spec.long_rail_mm, 3)] == 4
            and abs(s - 38.1) < 1e-9
            and abs(l - 76.2) < 1e-9
            and abs(length - 1381.76) < 0.01,
            f"4 x 1530 x {spec.long_rail_mm:.2f} mm (48.4 in) left/right beams, {s:g} mm (1.5 in) wide x "
            f"{l:g} mm (3.0 in) tall, butted between the front and back end frames; overall length "
            f"{length:.2f} mm (54.4 in)",
        ),
        FitCheck(
            "end_frames",
            cut_list(spec)[round(w, 3)] == 6
            and cut_list(spec)[round(spec.end_vertical_len_mm, 3)] == 4
            and abs(w - 660.4) < 0.01
            and abs(h - 685.8) < 0.01
            and abs(spec.end_vertical_len_mm - 609.6) < 0.01
            and abs(end - 76.2) < 1e-9,
            f"front + back end frames each: 2 horizontals {w:g} mm (26.0 in) x {s:g} mm tall x {end:g} mm deep "
            f"+ 2 verticals {spec.end_vertical_len_mm:g} mm (24.0 in) x {s:g} mm wide butted between them "
            f"-> a 1.5 in bezel all the way around seen from the front/back",
        ),
        FitCheck(
            "rack_19inch",
            abs(pitch - EIA_HOLE_COLUMNS_MM) < 0.01
            and abs(spec.u_stack_mm - 533.4) < 0.01
            and post_outer_span <= spec.inner_width_mm + 1e-6
            and clear_between_posts > EIA_PANEL_WIDTH_MM - 2 * s
            and abs(spec.rack_y1_mm - spec.rack_y0_mm - 609.6) < 0.01
            and rack_open_w >= EIA_PANEL_WIDTH_MM
            and rack_open_h >= spec.u_stack_mm,
            f"{spec.rack_units}U (U space {spec.u_stack_mm:g} mm), 19 in EIA hole columns {pitch:.2f} mm "
            f"(18.312 in) apart, 4 posts 38.1 mm wide seen from the back, flat top/bottom rails 38.1 mm tall, "
            f"{spec.rack_depth_mm:g} mm (24 in) deep bay Y {spec.rack_y0_mm:g}..{spec.rack_y1_mm:g}; post outer "
            f"span {post_outer_span:.1f} mm inside the {spec.inner_width_mm:g} mm clear width; back opening "
            f"{rack_open_w:g} x {rack_open_h:g} mm",
        ),
        FitCheck(
            "monitor_arm_clearance",
            arm_clearance >= MIN_MONITOR_ARM_CLEARANCE_MM
            and monitor_clearance >= MIN_MONITOR_ARM_CLEARANCE_MM,
            f"frame top at Z = {h:g} mm (PC top {z_pc_top:g} mm); left monitor hardware starts at "
            f"Z = {monitor_lowest:g} mm (VESA plate) / {arm_under:g} mm (arm underside): "
            f"{monitor_clearance:.1f} / {arm_clearance:.1f} mm above the sidecar, so the PC no longer "
            f"lives under the left monitor arm",
        ),
        FitCheck(
            "rig_gap",
            rig_gap >= MIN_RIG_GAP_MM,
            f"sidecar right face at X = {world_right:g} mm, rig left floor body at X = "
            f"{RIG_LEFT_FLOOR_X_MM:g} mm: {rig_gap:g} mm gap",
        ),
        FitCheck(
            "pc_inside_at_top",
            abs((h - z_pc_top) - spec.pc_top_below_top_mm) < 1e-9
            and abs((h - z_pc_top) - 38.1) < 0.01
            and spec.pc_x0_mm > s
            and spec.pc_x1_mm < w - s
            and z_pc_bottom > s
            and z_pc_top < h
            and spec.pc_y0_mm > spec.rack_y1_mm
            and spec.pc_y1_mm < length,
            f"PC top at Z = {z_pc_top:g} mm = {h:g} - 38.1 (1.5 in below the very top); PC inside the "
            f"frame at X {spec.pc_x0_mm:g}..{spec.pc_x1_mm:g}, Y {spec.pc_y0_mm:g}..{spec.pc_y1_mm:g}, "
            f"Z {z_pc_bottom:g}..{z_pc_top:g} mm",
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
            f"front opening {rack_open_w:g} x {rack_open_h:g} mm; PC {TORRENT_HEIGHT_MM:g} wide passes with "
            f"{side_clearance:.1f} mm each side and flush under the 1.5 in top bezel (top clearance "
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
            and rail_rear <= spec.pc_y0_mm
            and all(abs(top - z_pc_bottom) < 1e-9 for top in rail_tops)
            and abs(spec.slide_rail_size_mm - 50.8) < 0.01
            and abs(t - 3.175) < 0.01,
            f"2 x 2 in x 1/8 in angle rails, {spec.slide_rail_len_mm:g} mm long, Y {rail_rear:g}..{rail_front:g}; "
            f"top flange flush with the PC underside at Z = {z_pc_bottom:g}; bearing {bearing_l:.1f} mm per side; "
            f"{bolt_overlap:.1f} mm overlap on the front end-frame verticals for bolting",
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
            f"all {len(boxes)} sidecar parts (frame, plexi, slide rails, Torrent) have disjoint bounding boxes, "
            "touching allowed"
            if not overlaps
            else "overlapping parts: " + ", ".join(overlaps),
        ),
    ]
    if rig_boxes is not None:
        _rig_reference_checks(spec, rig_boxes, checks)

    def r(v: float, n: int = 3) -> float:
        return round(float(v), n)

    dimensions = {
        "sidecar_frame": [r(w), r(length), r(h)],
        "sidecar_with_plexi": [r(w + 2 * spec.plexi_mm), r(length + spec.plexi_mm), r(h)],
        "sidecar_with_torrent": [r(w + 2 * spec.plexi_mm), r(length + spec.plexi_mm), r(h)],
        "world_min": [r(ox - spec.plexi_mm), r(oy), 0.0],
        "world_max": [r(world_right), r(oy + length + spec.plexi_mm), r(h)],
        "torrent_world": [list(map(r, v)) for v in torrent_bbox_world(spec)],
        "pc_top_z": [r(z_pc_top)],
        "pc_top_below_frame_top": [r(h - z_pc_top)],
        "front_opening": [r(rack_open_w), r(rack_open_h)],
        "front_side_clearance": [r(side_clearance)],
        "rack_to_pc_gap": [r(spec.rack_to_pc_gap_mm)],
        "clearance_to_arm": [r(arm_clearance)],
        "clearance_to_monitor_hardware": [r(monitor_clearance)],
        "gap_to_rig": [r(rig_gap)],
    }
    rack = {
        "units": spec.rack_units,
        "hole_columns_mm": r(pitch, 4),
        "one_u_mm": 44.45,
        "u_space_mm": r(spec.u_stack_mm),
        "depth_mm": r(spec.rack_depth_mm),
        "post_x_centres_mm": [r(v) for v in spec.rack_post_centres_x_mm],
        "post_section_mm": [r(s), r(l)],
        "flat_rail_height_mm": r(spec.rack_rail_mm),
        "clear_between_posts_mm": r(clear_between_posts),
        "z_bottom_u_mm": [r(spec.z_rack_bottom_top_mm), r(spec.z_rack_top_bottom_mm)],
        "rack_y_mm": [r(spec.rack_y0_mm), r(spec.rack_y1_mm)],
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
    "sidecar_boxes_world",
    "slide_rail_bearing_mm",
    "slide_rail_bolt_overlap_mm",
]
