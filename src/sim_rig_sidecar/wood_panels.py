# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Plywood deck boards: recessed table top + PC base shelf (concept v0.6).

**Table top** - 3/4" (19.05 mm) plywood panel, ``table_top_outer_mm`` =
495.3 x 1229.36 mm (19.5" x 48.4"), sitting inside the top frame between the
top long beams (X 38.1..533.4) and the end-frame top horizontals
(Y 76.2..1305.56) at Z 647.7..666.75.  Its top face is 0.75" (19.05 mm) below
the top of the frame (the top-slot centre line on the inner faces of the top
members), so the frame's 1.5" horizontals / 3.0" long beams make a 0.75" lip
around it; support with T-slot cleats / splines in those top slots (not
modelled).

**PC base shelf** - 1/2" (12.7 mm) plywood deck for the upright Torrent,
Z 76.2..88.9: a full-width back part 571.5 x 544 mm resting on both bottom
long beams under the PC (Y 761.56..1305.56) plus a 495.3 mm wide tongue
through the front end-frame opening (Y 1305.56..1381.76) so the PC can slide
out the front.  Both boards are drawn in the sidecar local frame.
"""
from __future__ import annotations

from build123d import Part

from .geom import AssemblyInstance, box
from .params import SIDECAR, SidecarSpec


def table_top_key(spec: SidecarSpec = SIDECAR) -> str:
    x, y = spec.table_top_outer_mm
    return f"table-top-plywood-{round(x, 3):g}x{round(y, 3):g}x{spec.table_top_mm:g}"


def pc_base_key(spec: SidecarSpec = SIDECAR) -> str:
    y0, y1 = spec.pc_y0_mm, spec.length_mm
    return (
        f"pc-base-shelf-plywood-{round(spec.width_mm, 3):g}x{round(y1 - y0, 3):g}"
        f"x{spec.pc_base_mm:g}"
    )


def build_table_top(spec: SidecarSpec = SIDECAR) -> Part:
    """Recessed 3/4" plywood table top in the sidecar local frame."""
    x0, x1 = spec.table_top_x_mm
    y0, y1 = spec.table_top_y_mm
    z0, z1 = spec.table_top_z_mm
    return box(x0, x1, y0, y1, z0, z1)


def build_pc_base_shelf(spec: SidecarSpec = SIDECAR) -> Part:
    """1/2" plywood PC base shelf (full-width back + front tongue) in the sidecar local frame."""
    t = spec.pc_base_mm
    z0, z1 = spec.pc_base_z0_mm, spec.pc_base_z0_mm + t
    back = box(0.0, spec.width_mm, spec.pc_y0_mm, spec.pc_y1_mm, z0, z1)
    tongue = box(
        spec.rail_short_mm,
        spec.width_mm - spec.rail_short_mm,
        spec.pc_y1_mm,
        spec.length_mm,
        z0,
        z1,
    )
    return back + tongue


def wood_panel_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """Table top and PC base shelf as placed instances in the sidecar local frame."""
    return [
        AssemblyInstance("table-top", table_top_key(spec), "wood_panels", build_table_top(spec)),
        AssemblyInstance("pc-base-shelf", pc_base_key(spec), "wood_panels", build_pc_base_shelf(spec)),
    ]


__all__ = [
    "build_pc_base_shelf",
    "build_table_top",
    "pc_base_key",
    "table_top_key",
    "wood_panel_instances",
]
