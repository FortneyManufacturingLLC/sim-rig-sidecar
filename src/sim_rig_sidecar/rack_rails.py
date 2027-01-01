# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Angle-iron rack rails for the sidecar's 12U rear rack (concept v0.4).

No separate off-the-shelf rack rails: the rack is carried by **four
2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm) aluminium angle rails** - the same
stock as the PC slide rails - cut to 12U (533.4 mm).  The 1530 frame supplies
the rack's top and bottom rails: between the bottom beams (top face Z 76.2)
and the top beams (underside Z 609.6) there is exactly 12U.

Local part frame (built as the left-hand rail):

* X across the 50.8 mm hole leg, 0 = outboard bend edge .. 50.8 = inboard
  (bay-side) edge; the EIA hole row sits at X = ``rack_rail_hole_x_from_bend``
  (43.2376 mm from the bend, 7.5624 mm from the inboard edge);
* Y depth: 0 = mounting-face plane (the side facing the aisle / back
  opening), the 3.175 mm hole leg runs Y 0..3.175 and the 3.175 mm side
  flange Y 0..50.8;
* Z: 0 = bottom .. 533.4 = top; 36 rounded-square cage-nut holes (9.5 mm,
  1.2 mm corner radius) at the EIA 3-per-U pattern ``u * 44.45 + {6.35,
  22.225, 38.1}`` for u = 0..11.

Placement in the sidecar local frame (one unique part, four instances via
exact 180-degree axis permutations - the 3-hole EIA pattern is symmetric
about the rail mid-height, so no mirrored part is needed):

* ``rack-rail-back-left`` / ``rack-rail-back-right``: hole face plane at
  Y = 76.2 (flush with the inner face of the back end frame), facing the
  back opening (-Y), flange turning into the bay (+Y) on the outboard edge.
* ``rack-rail-pc-left`` / ``rack-rail-pc-right``: outer rail face flush with
  the PC inner face at Y = 837.76, flange turning into the bay (-Y) on the
  outboard edge.

Each rail spans Z 76.2..609.6 (12U).  Its outboard end overlaps the bottom
long beam's top face and the top long beam's underside by
``rack_rail_beam_overlap_mm`` (15.45 mm on a 23.5" frame), so the flange foot
and hole-leg edge stand on the bottom beam and pick up the top beam.  The
clear opening between the left and right hole legs is
``rack_clear_opening_mm`` = 450.0 mm, the standard 19-inch rack opening, with
the EIA hole columns 465.1248 mm apart.
"""
from __future__ import annotations

from build123d import Part, extrude

from .geom import XZ_TO_NEG_Y, AssemblyInstance, place, rrect
from .params import EIA_HOLE_OFFSETS_MM, EIA_U_MM, SIDECAR, SidecarSpec

RACK_RAIL_KEY = "rack-rail-angle-2x2x1-8-533.4"

_IDENTITY = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
#: 180 deg about Y: left-hand part -> right-hand rail (X and Z flipped).
_ROT_Y180 = ((-1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, -1.0))
#: 180 deg about X: flange runs toward -Y instead of +Y (Y and Z flipped).
_ROT_X180 = ((1.0, 0.0, 0.0), (0.0, -1.0, 0.0), (0.0, 0.0, -1.0))
#: 180 deg about Z: both flips together (X and Y flipped).
_ROT_Z180 = ((-1.0, 0.0, 0.0), (0.0, -1.0, 0.0), (0.0, 0.0, 1.0))


def rack_rail_key() -> str:
    """Part key of the shared 12U angle rack rail."""
    return RACK_RAIL_KEY


def rack_rail_hole_centres_z(spec: SidecarSpec = SIDECAR) -> list[float]:
    """Z centres of the 3 x 12U square holes, measured from the rail bottom."""
    return [
        u * EIA_U_MM + offset
        for u in range(spec.rack_units)
        for offset in EIA_HOLE_OFFSETS_MM
    ]


def build_rack_rail(spec: SidecarSpec = SIDECAR) -> Part:
    """Left-hand 12U angle rack rail in its local frame (outboard bend at x = y = 0)."""
    size = spec.rack_rail_size_mm
    t = spec.rack_rail_thickness_mm
    length = spec.rack_rail_len_mm
    # L-section in the XY plane: hole leg along +X (Y 0..t), side flange along +Y (X 0..t).
    section = rrect(0.0, size, 0.0, t) + rrect(0.0, t, 0.0, size)
    rail = extrude(section, amount=length)

    # 36 rounded-square cage-nut holes through the hole leg (3 per U).
    hole = spec.rack_rail_hole_mm
    corner = spec.rack_rail_hole_corner_mm
    hole_x = spec.rack_rail_hole_x_from_bend_mm
    hole_face = rrect(hole_x - hole / 2.0, hole_x + hole / 2.0, -hole / 2.0, hole / 2.0, corner)
    for zc in rack_rail_hole_centres_z(spec):
        cutter = place(extrude(hole_face, amount=t + 2.0), (0.0, t + 1.0, zc), *XZ_TO_NEG_Y)
        rail -= cutter
    return rail


def rack_rail_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """Four 12U angle rack rails placed in the sidecar local frame."""
    spec.validate()
    key = rack_rail_key()
    hole_x = spec.rack_rail_hole_x_from_bend_mm
    col_l, col_r = spec.rack_hole_columns_x_mm
    x_left_out = col_l - hole_x  # 22.65
    x_right_out = col_r + hole_x  # 574.25 (origin before the 180 deg flip)
    y_back = spec.rack_y0_mm  # 76.2: inner face of the back end frame
    y_pc = spec.rack_y1_mm  # 837.76: PC inner face
    z0, z1 = spec.rack_z0_mm, spec.rack_z1_mm
    base = build_rack_rail(spec)
    out: list[AssemblyInstance] = []
    for name, origin, frame in (
        ("rack-rail-back-left", (x_left_out, y_back, z0), _IDENTITY),
        ("rack-rail-back-right", (x_right_out, y_back, z1), _ROT_Y180),
        ("rack-rail-pc-left", (x_left_out, y_pc, z1), _ROT_X180),
        ("rack-rail-pc-right", (x_right_out, y_pc, z0), _ROT_Z180),
    ):
        out.append(AssemblyInstance(name, key, "rack_rails", place(base, origin, *frame)))
    return out


__all__ = [
    "RACK_RAIL_KEY",
    "build_rack_rail",
    "rack_rail_hole_centres_z",
    "rack_rail_instances",
    "rack_rail_key",
]
