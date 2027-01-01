# SPDX-License-Identifier: CERN-OHL-S-2.0
"""3 mm clear plexiglass panels for the sidecar (concept v0.6).

Three panels enclose the sides and the lower front of the frame while leaving
the top open and the rear rack face open for equipment:

* ``plexi-panel-side-*`` (qty 2) - outer left and outer right side sheets on
  the outside faces of the bottom and top long rails, Y 20..length (1361.76
  mm) x Z 30..660 mm.  The right panel is the clear window onto the upright
  Torrent's right glass side (48.1 mm gap);
* ``plexi-panel-front-*`` (qty 1) - lower front sheet across the pedal end,
  mounted on the front faces of the front end-frame verticals: X -3..width+3
  (577.5 mm) x Z 40..395 mm.  It is the **removable clear door**: unbolt it
  to slide the upright PC (242 x 530 mm) out through the 495.3 x 609.6 mm
  front opening on its base-shelf tongue.

Holes (Ø 6.6 mm for 1/4"-20 / M6 button-head bolts into T-nuts) sit on the
T-slot centre lines of the 1530 members they bolt to:

* bottom long rail outer face: slot rows Z = 19.05 and 57.15 mm (panel uses
  the upper row, Z = 57.15 mm);
* top long rail outer face: slot rows Z = 628.65 and 666.75 mm (panel uses
  the lower row, Z = 628.65 mm);
* front end-frame verticals' front faces: one slot at each vertical's centre
  line X = 19.05 / width - 19.05 mm.
"""
from __future__ import annotations

from build123d import Part

from .geom import XZ_TO_NEG_Y, YZ_TO_X, AssemblyInstance, circle, rrect, slab
from .params import SIDECAR, SidecarSpec

PANEL_CORNER_RADIUS_MM = 6.0


def side_panel_hole_rows_z(spec: SidecarSpec = SIDECAR) -> tuple[float, float]:
    """Z rows of the side-panel holes: the inner slot of the bottom / top rail."""
    bottom = spec.rail_long_mm - spec.rail_short_mm / 2.0  # 57.15
    top = spec.height_mm - spec.rail_long_mm + (spec.rail_long_mm - spec.rail_short_mm) / 2.0  # 628.65
    return (bottom, top)


def side_panel_holes(spec: SidecarSpec = SIDECAR) -> list[tuple[float, float]]:
    """(Y, Z) hole centres for one side panel."""
    rows = side_panel_hole_rows_z(spec)
    return [(y, z) for z in rows for y in spec.plexi_side_hole_columns_y_mm]


def front_panel_holes(spec: SidecarSpec = SIDECAR) -> list[tuple[float, float]]:
    """(X, Z) hole centres for the lower front panel (front vertical slot centres)."""
    cols = (spec.rail_short_mm / 2.0, spec.width_mm - spec.rail_short_mm / 2.0)
    return [(x, z) for z in spec.plexi_front_hole_rows_z_mm for x in cols]


def side_panel_size_mm(spec: SidecarSpec = SIDECAR) -> tuple[float, float]:
    """(height along Y, height along Z) of a side panel."""
    return (
        spec.length_mm - spec.plexi_side_inset_y_mm,
        spec.plexi_side_z_mm[1] - spec.plexi_side_z_mm[0],
    )


def front_panel_size_mm(spec: SidecarSpec = SIDECAR) -> tuple[float, float]:
    """(width along X, height along Z) of the lower front panel."""
    return (
        spec.width_mm + 2.0 * spec.plexi_mm,
        spec.plexi_front_z_mm[1] - spec.plexi_front_z_mm[0],
    )


def side_panel_key(spec: SidecarSpec = SIDECAR) -> str:
    w, h = side_panel_size_mm(spec)
    return f"plexi-panel-side-{round(w, 3):g}x{round(h, 3):g}x{spec.plexi_mm:g}"


def front_panel_key(spec: SidecarSpec = SIDECAR) -> str:
    w, h = front_panel_size_mm(spec)
    return f"plexi-panel-front-{round(w, 3):g}x{round(h, 3):g}x{spec.plexi_mm:g}"


def build_side_panel(spec: SidecarSpec = SIDECAR, right: bool = False) -> Part:
    """One 3 mm side panel in the sidecar frame (left by default)."""
    y0 = spec.plexi_side_inset_y_mm
    y1 = spec.length_mm
    z0, z1 = spec.plexi_side_z_mm
    face = rrect(y0, y1, z0, z1, PANEL_CORNER_RADIUS_MM)
    for y, z in side_panel_holes(spec):
        face -= circle(y, z, spec.plexi_hole_diameter_mm)
    x0 = spec.width_mm if right else -spec.plexi_mm
    return slab(face, YZ_TO_X, (x0, 0.0, 0.0), spec.plexi_mm)


def build_front_panel(spec: SidecarSpec = SIDECAR) -> Part:
    """The 3 mm lower front panel in the sidecar frame (proud of the front face)."""
    z0, z1 = spec.plexi_front_z_mm
    face = rrect(-spec.plexi_mm, spec.width_mm + spec.plexi_mm, z0, z1, PANEL_CORNER_RADIUS_MM)
    for x, z in front_panel_holes(spec):
        face -= circle(x, z, spec.plexi_hole_diameter_mm)
    return slab(
        face,
        XZ_TO_NEG_Y,
        (0.0, spec.length_mm + spec.plexi_mm, 0.0),
        spec.plexi_mm,
    )


def plexi_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """The three plexiglass panels as placed instances in the sidecar frame."""
    return [
        AssemblyInstance("plexi-side-left", side_panel_key(spec), "sidecar_plexi", build_side_panel(spec)),
        AssemblyInstance(
            "plexi-side-right", side_panel_key(spec), "sidecar_plexi", build_side_panel(spec, right=True)
        ),
        AssemblyInstance("plexi-front", front_panel_key(spec), "sidecar_plexi", build_front_panel(spec)),
    ]


__all__ = [
    "build_front_panel",
    "build_side_panel",
    "front_panel_holes",
    "front_panel_key",
    "front_panel_size_mm",
    "plexi_instances",
    "side_panel_holes",
    "side_panel_key",
    "side_panel_size_mm",
]
