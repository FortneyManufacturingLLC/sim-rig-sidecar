# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Fit, clearance and mass checks for the Sim-Rig-Sidecar.

:func:`check_sidecar` is the single source of truth for the design rules:

* the four 48.4" long rails, deck width and height;
* the 19-inch, 12U, 24-inch-deep rear rack;
* the seated Torrent (bearing on the top rails, orientation, slide-out path);
* the plexiglass panel mounting holes on the 1530 slot lines;
* clearance to the sim rig and its left monitor arm - and, when the rig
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
    RIG_LEFT_VESA_X_MM,
    RIG_LEFT_VESA_Y_MM,
    RIG_LEFT_VESA_Z_MM,
    RIG_MONITOR_ARM_LEFT_X_MM,
    RIG_MONITOR_ARM_Y_MM,
    RIG_MONITOR_ARM_Z_MM,
    RIG_MONITOR_PIVOT_X_MM,
    RIG_MONITOR_PIVOT_Y_MM,
    RIG_MONITOR_PIVOT_Z_MM,
    SIDECAR,
    TORRENT_DEPTH_MM,
    TORRENT_HEIGHT_MM,
    TORRENT_WIDTH_MM,
    SidecarSpec,
)
from .plexi import front_panel_holes, side_panel_hole_rows_z, side_panel_holes
from .profiles import mass_kg_per_m
from .torrent_mount import TORRENT_VARIANT, torrent_bbox_world

PMMA_DENSITY_G_CM3 = 1.19
MIN_MONITOR_ARM_CLEARANCE_MM = 50.0
MIN_RIG_GAP_MM = 20.0
MIN_TORRENT_BEARING_MM = 8.0
MIN_FRONT_MARGIN_MM = 20.0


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


def sidecar_boxes_world(
    spec: SidecarSpec = SIDECAR,
) -> list[tuple[str, tuple[float, float, float], tuple[float, float, float]]]:
    """World axis-aligned bounding boxes of every sidecar part (from the layout)."""
    ox, oy, oz = spec.world_origin_mm
    w, length = spec.width_mm, spec.length_mm
    s, l = spec.rail_short_mm, spec.rail_long_mm
    p = spec.plexi_mm
    boxes: list[tuple[str, tuple[float, float, float], tuple[float, float, float]]] = []

    def add(name: str, x0, x1, y0, y1, z0, z1) -> None:
        boxes.append((name, (ox + x0, oy + y0, oz + z0), (ox + x1, oy + y1, oz + z1)))

    # long rails
    for row, z0, z1 in (
        ("bottom", 0.0, l),
        ("top", spec.z_deck_underside_mm, spec.z_deck_mm),
    ):
        add(f"long-rail-{row}-left", 0.0, s, 0.0, length, z0, z1)
        add(f"long-rail-{row}-right", w - s, w, 0.0, length, z0, z1)

    # verticals: front legs and rack posts
    for side, x0 in (("left", 0.0), ("right", w - s)):
        add(f"front-leg-{side}", x0, x0 + s, length - l, length, l, spec.z_deck_underside_mm)
    post_x = spec.rack_post_centres_x_mm
    for row, y0 in (("rear", 0.0), ("front", spec.rack_depth_mm - l)):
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

    # flat crossbars (3.0" deep in Y, 1.5" tall in Z)
    half_long = l / 2.0
    for row, y0 in (("rear", 0.0), ("front", spec.rack_depth_mm - l)):
        add(f"rack-top-crossbar-{row}", 0.0, w, y0, y0 + l, spec.z_rack_top_bottom_mm, spec.z_rack_top_top_mm)
        add(f"rack-bottom-crossbar-{row}", s, w - s, y0, y0 + l, 0.0, s)
    add("front-bottom-crossbar", s, w - s, length - l, length, 0.0, s)
    add("front-top-tie", s, w - s, length - l, length, spec.z_deck_mm - s, spec.z_deck_mm)
    yc_support = spec.torrent_local_y0_mm + spec.support_bar_inset_mm + half_long
    add(
        "torrent-support-crossbar",
        s,
        w - s,
        yc_support - half_long,
        yc_support + half_long,
        spec.z_deck_mm - s,
        spec.z_deck_mm,
    )

    # plexiglass panels
    sz0, sz1 = spec.plexi_side_z_mm
    add("plexi-side-left", -p, 0.0, spec.plexi_side_inset_y_mm, length, sz0, sz1)
    add("plexi-side-right", w, w + p, spec.plexi_side_inset_y_mm, length, sz0, sz1)
    fz0, fz1 = spec.plexi_front_z_mm
    add("plexi-front", -p, w + p, length, length + p, fz0, fz1)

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
    torrent = VARIANTS[TORRENT_VARIANT].net_weight_kg
    return {
        "extrusions_kg": round(extrusions, 2),
        "plexi_kg": round(plexi, 2),
        "torrent_kg": round(torrent, 2),
        "sidecar_kg": round(extrusions + plexi, 2),
        "total_kg": round(extrusions + plexi + torrent, 2),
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

    # the left monitor hardware, picked out of the 91 rig bodies by position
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
    )
    checks.append(
        FitCheck(
            "rig_reference",
            constants_ok,
            f"sim-rig bodies: {len(rig_boxes)} solids, envelope X {rig_lo[0]:.1f}..{rig_hi[0]:.1f}; "
            f"left floor body X {left_floor_x:.1f}; left arm X {arm_lo[0]:.1f}..{arm_hi[0]:.1f} "
            f"Z {arm_lo[2]:.1f}..{arm_hi[2]:.1f}; left VESA plate Y {vesa_lo[1]:.1f}..{vesa_hi[1]:.1f} "
            f"Z {vesa_lo[2]:.1f}..{vesa_hi[2]:.1f}; pivot Y {pivot_lo[1]:.1f}..{pivot_hi[1]:.1f}",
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
    w, length = spec.width_mm, spec.length_mm
    z_deck = spec.z_deck_mm
    torrent_top = z_deck + TORRENT_WIDTH_MM
    arm_under = RIG_MONITOR_ARM_Z_MM[0]
    arm_clearance = arm_under - torrent_top
    torrent_rear_world_y = torrent_bbox_world(spec)[0][1]
    vesa_gap = torrent_rear_world_y - RIG_LEFT_VESA_Y_MM[1]
    pivot_gap = torrent_rear_world_y - RIG_MONITOR_PIVOT_Y_MM[1]
    world_right = ox + w + spec.plexi_mm
    rig_gap = RIG_LEFT_FLOOR_X_MM - world_right

    # Torrent bearing on the top long rails
    tx0, tx1 = spec.torrent_local_x0_mm, spec.torrent_local_x1_mm
    bearing_left = min(tx1, s) - max(tx0, 0.0)
    bearing_right = min(tx1, w) - max(tx0, w - s)
    front_margin = length - spec.torrent_local_y1_mm
    support_y0 = spec.torrent_local_y0_mm + spec.support_bar_inset_mm
    support_y1 = support_y0 + l
    support_under_torrent = support_y0 >= spec.torrent_local_y0_mm and support_y1 <= spec.torrent_local_y1_mm
    tie_y0 = length - l
    tie_overlap = spec.torrent_local_y1_mm - tie_y0

    # rack numbers
    pitch = spec.rack_hole_columns_mm
    post_outer_span = pitch + s
    clear_between_posts = pitch - s

    # plexi holes
    rows = side_panel_hole_rows_z(spec)
    bottom_slots = (spec.rail_long_mm / 2.0 - s / 2.0, spec.rail_long_mm / 2.0 + s / 2.0)
    top_centre = spec.z_deck_underside_mm + spec.rail_long_mm / 2.0
    top_slots = (top_centre - s / 2.0, top_centre + s / 2.0)
    side_holes_ok = (
        round(rows[0], 4) in [round(v, 4) for v in bottom_slots]
        and round(rows[1], 4) in [round(v, 4) for v in top_slots]
        and all(spec.plexi_side_inset_y_mm < y < length for y in spec.plexi_side_hole_columns_y_mm)
    )
    leg_centres = (s / 2.0, w - s / 2.0)
    front_hole_xs = [round(x, 4) for x in sorted({x for x, _ in front_panel_holes(spec)})]
    front_holes_ok = front_hole_xs == [round(v, 4) for v in leg_centres] and all(
        l < z < spec.z_deck_underside_mm for _, z in front_panel_holes(spec)
    )

    # junction disjointness from layout boxes (touching allowed)
    boxes = sidecar_boxes_world(spec)
    overlaps = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if _bbox_overlap((boxes[i][1], boxes[i][2]), (boxes[j][1], boxes[j][2]), tol=0.05):
                overlaps.append(f"{boxes[i][0]}/{boxes[j][0]}")

    cut = {f"{k:g}": v for k, v in cut_list(spec).items()}
    mass = estimate_mass_kg(spec)

    checks: list[FitCheck] = [
        FitCheck(
            "long_rails",
            abs(length - 1229.36) < 0.01
            and cut_list(spec)[round(length, 3)] == 4
            and abs(s - 38.1) < 1e-9
            and abs(l - 76.2) < 1e-9,
            f"4 x 1530 x {length:.2f} mm (48.4 in) long rails, {s:g} mm (1.5 in) wide x "
            f"{l:g} mm (3.0 in) tall, running the full length through all corners",
        ),
        FitCheck(
            "deck_and_width",
            abs(w - 584.2) < 0.01 and abs(z_deck - 685.8) < 0.01 and abs(spec.inner_width_mm - 508.0) < 0.01,
            f"sidecar {w:g} mm (23.0 in) wide, deck top at Z = {z_deck:g} mm (27.0 in), "
            f"{spec.inner_width_mm:g} mm (20.0 in) clear between the long rails",
        ),
        FitCheck(
            "rack_19inch",
            abs(pitch - EIA_HOLE_COLUMNS_MM) < 0.01
            and abs(spec.u_stack_mm - 533.4) < 0.01
            and post_outer_span <= spec.inner_width_mm + 1e-6
            and clear_between_posts > EIA_PANEL_WIDTH_MM - 2 * s
            and l <= spec.rack_depth_mm / 2.0,
            f"{spec.rack_units}U (U space {spec.u_stack_mm:g} mm), 19 in EIA hole columns "
            f"{pitch:.2f} mm (18.312 in) apart, posts 1.5 in wide seen from the back, flat top/bottom "
            f"rails 1.5 in tall, {spec.rack_depth_mm:g} mm (24 in) deep bay; post outer span "
            f"{post_outer_span:.1f} mm inside the {spec.inner_width_mm:g} mm clear width; "
            f"{clear_between_posts:.1f} mm clear between posts",
        ),
        FitCheck(
            "monitor_arm_clearance",
            arm_clearance >= MIN_MONITOR_ARM_CLEARANCE_MM and vesa_gap >= MIN_MONITOR_ARM_CLEARANCE_MM and pivot_gap >= 25.0,
            f"Torrent top at Z = {torrent_top:g} mm, left monitor arm underside at Z = {arm_under:g} mm: "
            f"{arm_clearance:.1f} mm above the Torrent; Torrent rear face at Y = {torrent_rear_world_y:g} mm is "
            f"{vesa_gap:.1f} mm in front of the left VESA plate and {pivot_gap:.1f} mm in front of the pivot bolt",
        ),
        FitCheck(
            "rig_gap",
            rig_gap >= MIN_RIG_GAP_MM,
            f"sidecar right face at X = {world_right:g} mm, rig left floor body at "
            f"X = {RIG_LEFT_FLOOR_X_MM:g} mm: {rig_gap:g} mm gap",
        ),
        FitCheck(
            "torrent_seat",
            bearing_left >= MIN_TORRENT_BEARING_MM
            and bearing_right >= MIN_TORRENT_BEARING_MM
            and front_margin >= MIN_FRONT_MARGIN_MM
            and spec.torrent_local_x0_mm > 0.0
            and spec.torrent_local_x1_mm < w
            and spec.torrent_local_y0_mm > spec.rack_depth_mm
            and support_under_torrent
            and tie_overlap > 0.0,
            f"Torrent {TORRENT_DEPTH_MM:g} x {TORRENT_HEIGHT_MM:g} mm footprint centred on the deck: "
            f"{bearing_left:.1f} mm bearing on each top long rail, {front_margin:g} mm front margin, "
            f"{spec.rack_to_torrent_gap_mm:.1f} mm to the rack bay, support crossbar and front tie under it",
        ),
        FitCheck(
            "torrent_orientation",
            VARIANTS[TORRENT_VARIANT].left_panel_material == "glass"
            and VARIANTS[TORRENT_VARIANT].right_panel_material == "glass",
            "Torrent TG: right glass panel down, left glass panel up (glass side pointing up); "
            "case top / I/O controls face +X (the rig); case rear faces -Y (sidecar rear), "
            "so the PC slides out the back",
        ),
        FitCheck(
            "slide_out_path",
            all(b[2][2] <= z_deck + 1e-6 or b[0].startswith("torrent") for b in boxes)
            and abs(spec.z_deck_mm - (spec.z_deck_underside_mm + l)) < 1e-9,
            f"nothing on the sidecar rises above the deck (Z = {z_deck:g} mm); the top long rails run "
            f"the full {length:g} mm, so the Torrent slides out the back (-Y) at deck level "
            f"(angle-stock slide rails to be added on the top long rails)",
        ),
        FitCheck(
            "plexi_mounting",
            side_holes_ok and front_holes_ok,
            f"side panels: {len(side_panel_holes(spec))} x O{spec.plexi_hole_diameter_mm:g} holes per side on the "
            f"bottom/top rail slots at Z = {rows[0]:g} / {rows[1]:g} mm; front panel: 4 holes on the "
            f"front leg slot centres X = {leg_centres[0]:g} / {leg_centres[1]:g} mm",
        ),
        FitCheck(
            "junctions_disjoint",
            not overlaps,
            f"all {len(boxes)} sidecar parts (frame, plexi, Torrent) have disjoint bounding boxes, "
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
        "sidecar_frame": [r(w), r(length), r(z_deck)],
        "sidecar_with_plexi": [r(w + 2 * spec.plexi_mm), r(length + spec.plexi_mm), r(z_deck)],
        "sidecar_with_torrent": [r(w + 2 * spec.plexi_mm), r(length + spec.plexi_mm), r(torrent_top)],
        "world_min": [r(ox - spec.plexi_mm), r(oy), 0.0],
        "world_max": [r(world_right), r(oy + length + spec.plexi_mm), r(torrent_top)],
        "torrent_world": [list(map(r, v)) for v in torrent_bbox_world(spec)],
        "deck_z": [r(z_deck)],
        "clearance_to_arm": [r(arm_clearance)],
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
        "panel_width_mm": r(EIA_PANEL_WIDTH_MM),
    }
    return FitReport(
        checks=tuple(checks),
        dimensions_mm=dimensions,
        cut_list=cut,
        rack=rack,
        mass_estimate_kg=mass,
    )


__all__ = [
    "PMMA_DENSITY_G_CM3",
    "FitCheck",
    "FitReport",
    "check_sidecar",
    "estimate_mass_kg",
    "sidecar_boxes_world",
]
