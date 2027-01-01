# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Two narrow laser-cut rear rack plate strips (concept v0.5).

Two identical 1/8" (3.175 mm) aluminium strips, each **3-1/8" (79.375 mm)
wide x 27.0" (685.8 mm) tall** - full frame height, just a few inches wide so
the laser-cut bill stays small.  They are bolted onto the **back face of the
rear end frame** (local Y -3.175..0): the left strip spans X 0..79.375, the
right strip X 530.225..609.6.  Nothing spans across the top or bottom between
them - the clear opening between the strips is **450.85 mm (17.75")**, full
height (the standard 19" rack clear opening).

Each strip carries:

* its **EIA hole column**: 36 square cage-nut holes 9.5 x 9.5 mm (1.2 mm
  corner radius), 3 per U per column on the EIA pattern at
  Z = 76.2 + u * 44.45 + {6.35, 22.225, 38.1} mm (u = 0..11, first hole 82.55,
  last 603.25) at local X 72.2376 (left strip) / 537.3624 (right strip);
* **6 mounting holes** O6.6 on the 1530 slot centres of the members behind
  the strip: four into the rear corner upright (X 19.05 / 590.55, Z 150 / 300
  / 450 / 600) and one each into the bottom and top horizontals (Z 19.05 /
  666.75).

The strip frame is the sidecar local frame: X across the strip, Y -t..0
(thickness towards the frame), Z 0..height.
"""
from __future__ import annotations

from build123d import Part

from .geom import XZ_TO_NEG_Y, AssemblyInstance, circle, rrect, slab
from .params import SIDECAR, SidecarSpec

RACK_PLATE_PREFIX = "rack-plate-strip"


def rack_plate_key(spec: SidecarSpec = SIDECAR) -> str:
    """Part key of one rear rack plate strip (both sides share it)."""
    w, h = spec.rack_plate_strip_mm
    return f"{RACK_PLATE_PREFIX}-{round(w, 3):g}x{round(h, 3):g}x{spec.rack_plate_mm:g}"


def rack_plate_square_holes_xz(spec: SidecarSpec = SIDECAR) -> list[tuple[float, float]]:
    """(X, Z) centres of the 2 columns x 36 = 72 EIA square cage-nut holes."""
    return [(x, z) for x in spec.rack_hole_columns_x_mm for z in spec.rack_hole_z_mm]


def build_rack_plate(spec: SidecarSpec = SIDECAR, right: bool = False) -> Part:
    """One rear rack plate strip in the sidecar local frame (left by default)."""
    strip_w, h = spec.rack_plate_strip_mm
    t = spec.rack_plate_mm
    x0 = spec.width_mm - strip_w if right else 0.0
    x1 = x0 + strip_w
    hole_col = spec.rack_hole_columns_x_mm[1 if right else 0]

    face = rrect(x0, x1, 0.0, h, spec.rack_plate_corner_mm)
    # 36 square cage-nut holes on this strip's EIA column
    hole = spec.rack_hole_mm
    hc = spec.rack_hole_corner_mm
    for z in spec.rack_hole_z_mm:
        face -= rrect(hole_col - hole / 2.0, hole_col + hole / 2.0, z - hole / 2.0, z + hole / 2.0, hc)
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
    "rack_plate_square_holes_xz",
]
