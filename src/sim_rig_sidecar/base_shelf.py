# SPDX-License-Identifier: CERN-OHL-S-2.0
"""1/2" plywood PC base shelf (concept v0.7).

A single **1/2" (12.7 mm) plywood** deck at **Z 76.2..88.9** on the bottom
long beams:

* a full-width back part **558.8 x 544 mm** under the upright Torrent
  (X 0..width, Y 761.56..1305.56); the PC's four feet rest on it;
* a **482.6 mm wide tongue** (X 38.1..520.7) through the front end-frame
  opening to the front face (Y 1305.56..1381.76) so the PC can slide straight
  out the open front.

Overall blank **558.8 x 620.2 x 12.7 mm** (22.0" x 24.4" x 1/2") with the
two front corners notched back 38.1 x 76.2 mm.
"""
from __future__ import annotations

from build123d import Part

from .geom import AssemblyInstance, box
from .params import SIDECAR, SidecarSpec


def pc_base_key(spec: SidecarSpec = SIDECAR) -> str:
    """Part key of the 1/2" plywood PC base shelf (overall blank size)."""
    y0 = spec.pc_y0_mm
    return (
        f"pc-base-shelf-plywood-{round(spec.width_mm, 3):g}x{round(spec.length_mm - y0, 3):g}"
        f"x{spec.pc_base_mm:g}"
    )


def build_pc_base_shelf(spec: SidecarSpec = SIDECAR) -> Part:
    """The 1/2" plywood PC base shelf (full-width back + front tongue) in the sidecar local frame."""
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


def base_shelf_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """The PC base shelf as a placed instance in the sidecar local frame."""
    return [
        AssemblyInstance("pc-base-shelf", pc_base_key(spec), "base_shelf", build_pc_base_shelf(spec))
    ]


__all__ = [
    "base_shelf_instances",
    "build_pc_base_shelf",
    "pc_base_key",
]
