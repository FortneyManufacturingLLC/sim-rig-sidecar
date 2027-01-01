# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Provisional angle-stock server shelf rails (concept v0.5).

Two **2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm) aluminium angle** rails - the
same stock as the PC slide rails - run front-to-back as dirt-cheap server
shelves.  The modelled pair is a placeholder shelf with its top face at the
bottom of U1 (Z 120.65 mm, the lowest full 2" angle shelf that clears the
bottom end-frame horizontals at Z 0..38.1):

* left rail: X 38.1..88.9 (vertical leg X 38.1..41.275 against the uprights'
  inner faces, horizontal flange X 38.1..88.9 at Z 117.475..120.65);
  right rail mirrored at X 520.7..571.5;
* Y 0..1381.76 (54.4" long): from the rack plate's inner face (Y = 0) to the
  frame front face, overlapping the inner faces of the **rear end-frame
  verticals** (Y 0..76.2), the **mid uprights** (Y 652.78..728.98) and the
  **front end-frame verticals** (Y 1305.56..1381.76) by 76.2 mm each for
  bolting;
* 9.1 mm bearing under each bottom edge of a 450 mm-wide chassis (the plate
  opening edges at X 79.8 / 529.8 sit 9.1 mm inboard of the flange inner
  edges 88.9 / 520.7).

Add one pair per server at its U height; each pair is two cuts of the same
part key.
"""
from __future__ import annotations

from build123d import Part

from .geom import XZ_TO_NEG_Y, AssemblyInstance, polygon, slab
from .params import SIDECAR, SidecarSpec


def shelf_rail_key(spec: SidecarSpec = SIDECAR) -> str:
    return f"shelf-rail-angle-2x2x1-8-{round(spec.shelf_rail_len_mm, 2):g}"


def shelf_rail_section_pts(spec: SidecarSpec = SIDECAR, right: bool = False):
    """(X, Z) polygon of the angle section in the sidecar frame."""
    t = spec.shelf_rail_thickness_mm
    size = spec.shelf_rail_size_mm
    z_top = spec.shelf_rail_top_z_mm
    z_under = z_top - t
    z_leg_bottom = z_top - size
    if right:
        x_out = spec.width_mm - spec.rail_short_mm
        x_in = x_out - size
        x_leg_in = x_out - t
    else:
        x_out = spec.rail_short_mm
        x_in = x_out + size
        x_leg_in = x_out + t
    return [
        (x_out, z_top),
        (x_in, z_top),
        (x_in, z_under),
        (x_leg_in, z_under),
        (x_leg_in, z_leg_bottom),
        (x_out, z_leg_bottom),
    ]


def build_shelf_rail(spec: SidecarSpec = SIDECAR, right: bool = False) -> Part:
    """One angle shelf rail in the sidecar local frame (left by default)."""
    y0, y1 = spec.shelf_rail_y_mm
    return slab(polygon(shelf_rail_section_pts(spec, right)), XZ_TO_NEG_Y, (0.0, y1, 0.0), y1 - y0)


def shelf_rail_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    key = shelf_rail_key(spec)
    return [
        AssemblyInstance("shelf-rail-left", key, "shelf_rails", build_shelf_rail(spec)),
        AssemblyInstance("shelf-rail-right", key, "shelf_rails", build_shelf_rail(spec, right=True)),
    ]


__all__ = [
    "build_shelf_rail",
    "shelf_rail_instances",
    "shelf_rail_key",
    "shelf_rail_section_pts",
]
