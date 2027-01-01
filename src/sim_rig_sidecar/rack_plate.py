# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Flat laser-cut rear rack plate for the sidecar's 12U rack (concept v0.5).

One 1/8" (3.175 mm) aluminium plate, ``width x height`` (609.6 x 685.8 mm on
the default 24" frame), bolted onto the **back face of the rear end frame**
(local Y -3.175..0): the two rear corner verticals and the bottom/top
horizontals.  It replaces the v0.4 vertical angle rack rails and carries the
EIA mounting holes itself.

Features (all cut through the plate):

* **equipment opening** 450.0 x 533.4 mm (17.72" x 21.0", 12U), centred in X
  and at Z 76.2..609.6 between the bottom and top long beams, 6 mm corner
  radius - the server chassis passes through it;
* **72 square cage-nut holes** 9.5 x 9.5 mm (1.2 mm corner radius), 36 per
  side / 3 per U per column on the EIA-310 pattern at Z = 76.2 + u * 44.45 +
  {6.35, 22.225, 38.1} mm, on the 465.1248 mm hole columns (local X 72.2376 /
  537.3624; 7.5624 mm outboard of the opening edge, 2.81 mm of material
  between hole and opening);
* **16 mounting holes** O6.6 on the rear end frame's T-slot centres: four per
  rear corner vertical at X 19.05 / 590.55 (Z 110 / 265 / 420 / 575) and four
  per horizontal at Z 19.05 / 666.75 (X 96.35 / 236.35 / 373.25 / 513.25).

Plate frame = the sidecar local frame: X 0..width, Z 0..height, thickness
towards -Y (Y -t..0), so the plate's rear face at Y = -3.175 is the rack's
mounting face.
"""
from __future__ import annotations

from build123d import Part

from .geom import XZ_TO_NEG_Y, AssemblyInstance, circle, rrect, slab
from .params import SIDECAR, SidecarSpec

RACK_PLATE_PREFIX = "rack-plate-rear"
RACK_PLATE_INSTANCE_NAME = "rack-plate-rear"


def rack_plate_key(spec: SidecarSpec = SIDECAR) -> str:
    """Part key of the rear laser-cut rack plate."""
    w, h = spec.rack_plate_outer_mm
    return f"{RACK_PLATE_PREFIX}-{round(w, 3):g}x{round(h, 3):g}x{spec.rack_plate_mm:g}"


def rack_plate_square_holes_xz(spec: SidecarSpec = SIDECAR) -> list[tuple[float, float]]:
    """(X, Z) centres of the 2 x 3 x 12U = 72 EIA square cage-nut holes."""
    return [(x, z) for x in spec.rack_hole_columns_x_mm for z in spec.rack_hole_z_mm]


def build_rack_plate(spec: SidecarSpec = SIDECAR) -> Part:
    """The rear rack plate in the sidecar local frame (X 0..W, Y -t..0, Z 0..H)."""
    w, h = spec.rack_plate_outer_mm
    t = spec.rack_plate_mm
    face = rrect(0.0, w, 0.0, h, spec.rack_plate_corner_mm)

    # equipment opening (450.0 x 533.4 mm, centred in X, Z 76.2..609.6)
    ox0, ox1 = spec.rack_plate_opening_x_mm
    oz0, oz1 = spec.rack_plate_opening_z_mm
    face -= rrect(ox0, ox1, oz0, oz1, spec.rack_plate_corner_mm)

    # 36 square cage-nut holes on the EIA pattern
    hole = spec.rack_hole_mm
    hc = spec.rack_hole_corner_mm
    for x, z in rack_plate_square_holes_xz(spec):
        face -= rrect(x - hole / 2.0, x + hole / 2.0, z - hole / 2.0, z + hole / 2.0, hc)

    # 16 mounting holes into the rear end-frame members
    for x, z in spec.rack_plate_bolt_holes_xz_mm:
        face -= circle(x, z, spec.rack_plate_bolt_hole_mm)

    return slab(face, XZ_TO_NEG_Y, (0.0, 0.0, 0.0), t)


def rack_plate_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """The rear rack plate as a placed instance in the sidecar local frame."""
    return [
        AssemblyInstance(
            RACK_PLATE_INSTANCE_NAME,
            rack_plate_key(spec),
            "rack_plate",
            build_rack_plate(spec),
        )
    ]


__all__ = [
    "RACK_PLATE_INSTANCE_NAME",
    "RACK_PLATE_PREFIX",
    "build_rack_plate",
    "rack_plate_instances",
    "rack_plate_key",
    "rack_plate_square_holes_xz",
]
