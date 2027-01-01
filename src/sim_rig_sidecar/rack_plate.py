# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Two narrow 1/4" tapped rear rack plate strips (concept v0.7).

Two identical **1/4" (6.35 mm) 6061-T6 aluminium** strips, each
``rack_strip_width_mm`` wide (54.4 mm / 2.14" on the 22.0" frame) x 27.0"
(685.8 mm) tall, bolted onto the **back face of the rear end frame** (local
Y -6.35..0): the left strip spans X 0..54.4, the right strip X 504.4..558.8.
Nothing spans the top or bottom between them - the clear opening between the
strips is **450.0 mm (17.72")**, full height.  The 19" panel (482.6 mm) spans
exactly between the inner faces of the rear uprights (X 38.1..520.7) and
bolts onto the rear faces of these strips.

Each strip carries:

* its **EIA hole column tapped 10-32 UNF** (no cage nuts): 3 holes per U per
  column x 8U = **24 tapped holes per strip** (48 total), modelled at the
  10-32 tap drill 4.04 mm, at local X 46.8376 (left) / 511.9624 (right),
  Z = 76.2 + u * 44.45 + {6.35, 22.225, 38.1} mm for u = 0..7 (first hole
  82.55, last 425.45); 5.54 mm of strip inboard of the hole;
* **6 mounting holes** O6.6 on the 1530 slot centres of the members behind
  the strip: four into the rear corner upright (X 19.05 / 539.75, Z 150 / 300
  / 450 / 600) and one each into the bottom and top horizontals (Z 19.05 /
  666.75).

Strip frame = the sidecar local frame: X across the strip, Y -t..0
(thickness towards the frame), Z 0..height.
"""
from __future__ import annotations

from build123d import Part

from .geom import XZ_TO_NEG_Y, AssemblyInstance, circle, rrect, slab
from .params import RACK_TAPPED_HOLE_MM, SIDECAR, SidecarSpec

RACK_PLATE_PREFIX = "rack-plate-strip"


def rack_plate_key(spec: SidecarSpec = SIDECAR) -> str:
    """Part key of one 1/4" tapped rear rack plate strip (both sides share it)."""
    w, h = spec.rack_plate_strip_mm
    return f"{RACK_PLATE_PREFIX}-{round(w, 3):g}x{round(h, 3):g}x{spec.rack_plate_mm:g}"


def rack_plate_tapped_holes_xz(spec: SidecarSpec = SIDECAR) -> list[tuple[float, float]]:
    """(X, Z) centres of the 2 columns x 24 = 48 tapped EIA holes (8U)."""
    return [(x, z) for x in spec.rack_hole_columns_x_mm for z in spec.rack_hole_z_mm]


def build_rack_plate(spec: SidecarSpec = SIDECAR, right: bool = False) -> Part:
    """One tapped rack plate strip in the sidecar local frame (left by default)."""
    strip_w, h = spec.rack_plate_strip_mm
    t = spec.rack_plate_mm
    x0 = spec.width_mm - strip_w if right else 0.0
    x1 = x0 + strip_w
    hole_col = spec.rack_hole_columns_x_mm[1 if right else 0]

    face = rrect(x0, x1, 0.0, h, spec.rack_plate_corner_mm)
    # 24 tapped 10-32 UNF holes (modelled at the 4.04 mm tap drill) on this column
    for z in spec.rack_hole_z_mm:
        face -= circle(hole_col, z, RACK_TAPPED_HOLE_MM)
    # 6 mounting holes into the rear end-frame members behind the strip
    bolt_x = spec.width_mm - spec.rail_short_mm / 2.0 if right else spec.rail_short_mm / 2.0
    for z in spec.rack_plate_bolt_z_per_strip_mm:
        face -= circle(bolt_x, z, spec.rack_plate_bolt_hole_mm)

    return slab(face, XZ_TO_NEG_Y, (0.0, 0.0, 0.0), t)


def rack_plate_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """The left and right rear rack plate strips (sidecar local frame)."""
    key = rack_plate_key(spec)
    return [
        AssemblyInstance("rack-plate-left", key, "rack_plate", build_rack_plate(spec)),
        AssemblyInstance("rack-plate-right", key, "rack_plate", build_rack_plate(spec, right=True)),
    ]


__all__ = [
    "RACK_PLATE_PREFIX",
    "build_rack_plate",
    "rack_plate_instances",
    "rack_plate_key",
    "rack_plate_tapped_holes_xz",
]
