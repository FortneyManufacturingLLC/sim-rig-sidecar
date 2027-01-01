# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Off-the-shelf 19-inch vertical rack rails for the sidecar's 12U rear rack.

Four identical 12U vertical rack rails (1.75" hole face, 2" side flange,
2.5 mm sheet steel, 36 square cage-nut holes on the EIA-310 pattern) replace
the 1530 rack members of v0.2.  The 1530 frame itself only supplies the four
long beams as the rack's top and bottom rails: between the bottom beams
(top face Z = 76.2) and the top beams (underside Z = 609.6) there is exactly
12U (533.4 mm).

Local part frame (built as the left-hand rail):

* X across the 44.45 mm hole face, centred on the EIA hole column (x = 0);
  the 2.5 mm side flange stands on the outboard (-X) edge;
* Y depth: 0 = mounting-face plane (the side facing the aisle / back
  opening), the 2.5 mm face plate runs Y 0..2.5 and the flange Y 0..50.8;
* Z: 0 = bottom of the rail .. 533.4 = top, holes at the EIA pattern
  ``u * 44.45 + {6.35, 22.225, 38.1}`` for U = 0..11.

Placement in the sidecar local frame (one unique part, four instances via
exact 180-degree axis permutations - the 3-hole EIA pattern is symmetric
about the rail mid-height, so no mirrored part is needed):

* ``rack-rail-back-left`` / ``rack-rail-back-right``: hole face plane at
  Y = 76.2 (flush with the inner face of the back end frame), facing the
  back opening (-Y), flange running into the bay (+Y) on the outboard edge.
* ``rack-rail-pc-left`` / ``rack-rail-pc-right``: outer rail face flush with
  the PC inner face at Y = 837.76, flange running into the bay (-Y) on the
  outboard edge.
"""
from __future__ import annotations

from build123d import Part, extrude

from .geom import XZ_TO_NEG_Y, AssemblyInstance, place, rrect
from .params import EIA_HOLE_OFFSETS_MM, EIA_U_MM, SIDECAR, SidecarSpec

RACK_RAIL_KEY = "rack-rail-19in-12u-vertical"

_IDENTITY = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
#: 180 deg about Y: left-hand part -> right-hand rail (X and Z flipped).
_ROT_Y180 = ((-1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, -1.0))
#: 180 deg about X: flange runs toward -Y instead of +Y (Y and Z flipped).
_ROT_X180 = ((1.0, 0.0, 0.0), (0.0, -1.0, 0.0), (0.0, 0.0, -1.0))
#: 180 deg about Z: both flips together (X and Y flipped).
_ROT_Z180 = ((-1.0, 0.0, 0.0), (0.0, -1.0, 0.0), (0.0, 0.0, 1.0))


def rack_rail_key() -> str:
    """Part key of the shared 12U vertical rack rail."""
    return RACK_RAIL_KEY


def rack_rail_hole_centres_z(spec: SidecarSpec = SIDECAR) -> list[float]:
    """Z centres of the 3 x 12U square holes, measured from the rail bottom."""
    return [
        u * EIA_U_MM + offset
        for u in range(spec.rack_units)
        for offset in EIA_HOLE_OFFSETS_MM
    ]


def build_rack_rail(spec: SidecarSpec = SIDECAR) -> Part:
    """Left-hand 12U vertical rack rail in its local frame (hole column x = 0)."""
    face = spec.rack_rail_face_mm
    flange = spec.rack_rail_flange_mm
    t = spec.rack_rail_thickness_mm
    length = spec.rack_rail_len_mm
    # L-section in the XY plane (X across the face, Y depth), extruded +Z.
    section = rrect(-face / 2.0, face / 2.0, 0.0, t) + rrect(-face / 2.0 - t, -face / 2.0, 0.0, flange)
    rail = extrude(section, amount=length)

    # 36 rounded-square cage-nut holes through the face plate (3 per U).
    hole = spec.rack_rail_hole_mm
    corner = spec.rack_rail_hole_corner_mm
    hole_face = rrect(-hole / 2.0, hole / 2.0, -hole / 2.0, hole / 2.0, corner)
    for zc in rack_rail_hole_centres_z(spec):
        cutter = place(extrude(hole_face, amount=t + 2.0), (0.0, t + 1.0, zc), *XZ_TO_NEG_Y)
        rail -= cutter
    return rail


def rack_rail_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """Four 12U vertical rack rails placed in the sidecar local frame."""
    spec.validate()
    key = rack_rail_key()
    x_left, x_right = spec.rack_hole_columns_x_mm
    y_back = spec.rack_y0_mm  # 76.2: inner face of the back end frame
    y_pc = spec.rack_y1_mm  # 837.76: PC inner face
    z0, z1 = spec.rack_z0_mm, spec.rack_z1_mm
    base = build_rack_rail(spec)
    out: list[AssemblyInstance] = []
    for name, origin, frame in (
        ("rack-rail-back-left", (x_left, y_back, z0), _IDENTITY),
        ("rack-rail-back-right", (x_right, y_back, z1), _ROT_Y180),
        ("rack-rail-pc-left", (x_left, y_pc, z1), _ROT_X180),
        ("rack-rail-pc-right", (x_right, y_pc, z0), _ROT_Z180),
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
