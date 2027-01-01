# SPDX-License-Identifier: CERN-OHL-S-2.0
"""15-series 1530 T-slot extrusion used for the whole sidecar frame.

Local frame of :func:`profile_1530`: the section is centred on the origin in
XY, with **X = the 1.5" side (38.1 mm)** and **Y = the 3.0" side (76.2 mm)**,
extruded along +Z from 0 to ``length_mm``.

The section is a first-party parametric simplification of a 1530 profile:
6 T-slots (two on each 3" face, one on each 1.5" face), a 1/2" centre bore and
four small corner voids. It is a clean visual and volumetric stand-in for the
real extrusion, not a vendor section drawing. All cutters are built with
translations only (no rotations) so the exported STEP bytes are deterministic.
"""
from __future__ import annotations

from functools import cache

from build123d import Circle, Part, Pos, Rectangle, RectangleRounded, extrude

from .params import PROFILE_LONG_MM, PROFILE_SHORT_MM

PROFILE_MM = (PROFILE_SHORT_MM, PROFILE_LONG_MM)
HALF_SHORT_MM = PROFILE_SHORT_MM / 2.0  # 19.05
HALF_LONG_MM = PROFILE_LONG_MM / 2.0  # 38.1
CORNER_ROUND_MM = 3.2  # 1/8"
SLOT_MOUTH_MM = 7.6  # 0.30" T-slot opening
SLOT_MOUTH_DEPTH_MM = 4.5
SLOT_CAVITY_MM = 15.0
SLOT_TOTAL_DEPTH_MM = 11.0  # surface to cavity floor
CENTRE_BORE_DIAMETER_MM = 12.7  # 1/2"
CORNER_VOID_DIAMETER_MM = 5.0
CORNER_VOID_XY_MM = (11.5, 30.5)
ALUMINIUM_DENSITY_G_CM3 = 2.70


@cache
def section_1530():
    """2-D cross-section of the 1530 profile, centred on the origin."""
    face = RectangleRounded(PROFILE_SHORT_MM, PROFILE_LONG_MM, CORNER_ROUND_MM)

    mouth_d = SLOT_MOUTH_DEPTH_MM
    cavity_d = SLOT_TOTAL_DEPTH_MM - mouth_d
    for side in (-1.0, 1.0):
        # two slots on each 3" face (planes x = +/-19.05) at y = +/-19.05
        for yc in (-HALF_SHORT_MM, HALF_SHORT_MM):
            mouth = Pos(side * (HALF_SHORT_MM - mouth_d / 2.0 + 0.5), yc) * Rectangle(
                mouth_d + 1.0, SLOT_MOUTH_MM
            )
            cavity = Pos(side * (HALF_SHORT_MM - mouth_d - cavity_d / 2.0), yc) * Rectangle(
                cavity_d, SLOT_CAVITY_MM
            )
            face -= mouth + cavity
        # one slot on each 1.5" face (planes y = +/-38.1) at x = 0
        mouth = Pos(0.0, side * (HALF_LONG_MM - mouth_d / 2.0 + 0.5)) * Rectangle(
            SLOT_MOUTH_MM, mouth_d + 1.0
        )
        cavity = Pos(0.0, side * (HALF_LONG_MM - mouth_d - cavity_d / 2.0)) * Rectangle(
            SLOT_CAVITY_MM, cavity_d
        )
        face -= mouth + cavity

    face -= Circle(CENTRE_BORE_DIAMETER_MM / 2.0)
    vx, vy = CORNER_VOID_XY_MM
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            face -= Pos(sx * vx, sy * vy) * Circle(CORNER_VOID_DIAMETER_MM / 2.0)
    return face


def profile_1530(length_mm: float) -> Part:
    """Extrude the 1530 section to ``length_mm`` along +Z (local frame)."""
    if length_mm <= 0:
        raise ValueError("length_mm must be positive")
    return extrude(section_1530(), amount=float(length_mm))


def section_area_mm2() -> float:
    """Area of the simplified 1530 section (used for the mass estimate)."""
    return float(section_1530().area)


def mass_kg_per_m() -> float:
    """Planning mass of the simplified 1530 section in aluminium (kg per metre)."""
    return section_area_mm2() * ALUMINIUM_DENSITY_G_CM3 / 1000.0


__all__ = [
    "ALUMINIUM_DENSITY_G_CM3",
    "PROFILE_MM",
    "mass_kg_per_m",
    "profile_1530",
    "section_1530",
    "section_area_mm2",
]
