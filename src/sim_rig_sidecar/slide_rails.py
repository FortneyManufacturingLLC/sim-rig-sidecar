# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Provisional aluminium-angle slide rails that carry the Torrent inside the frame.

With the PC now sitting **inside** the enclosure at the top (top face 1.5"
below the top of the frame), it needs something to rest on: two pieces of
**2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm) aluminium angle**, 544 mm long,
running front-to-back under the PC's long edges.

* Top flange face at Z = ``pc_z_bottom_mm`` (405.7): the PC rests on it and
  slides out the front (+Y) along it.
* Left rail: a true 2" x 2" x 1/8" angle (50.8 x 50.8 x 3.175 mm overall).
  Vertical leg against the inner face of the front left corner vertical
  (X 38.1..41.275, Z 354.9..402.525), horizontal leg inboard (X 38.1..88.9,
  Z 402.525..405.7). Right rail mirrored about the centre.
* Local Y 837.76..1381.76: starts flush with the PC's inner face and ends
  flush with the sidecar front face. The front 76.2 mm overlaps the inner
  faces of the front end-frame verticals (Y 1305.56..1381.76) where it bolts
  on (2 bolts each).

These are a first-pass placeholder for the planned angle-stock rails; they
are their own viewer layer (``slide_rails``) and their own part key so they
are easy to swap.
"""
from __future__ import annotations

from build123d import Part

from .geom import XZ_TO_NEG_Y, AssemblyInstance, polygon, slab
from .params import SIDECAR, SidecarSpec


def slide_rail_key(spec: SidecarSpec = SIDECAR) -> str:
    return f"slide-rail-angle-2x2x1-8-{spec.slide_rail_len_mm:g}"


def slide_rail_section_pts(spec: SidecarSpec = SIDECAR, right: bool = False):
    """(X, Z) polygon of the angle section in the sidecar frame."""
    t = spec.slide_rail_thickness_mm
    size = spec.slide_rail_size_mm
    z_top = spec.pc_z_bottom_mm
    z_under = z_top - t
    z_leg_bottom = z_top - size  # true 2" x 2" x 1/8" angle: 50.8 mm overall in Z too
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


def build_slide_rail(spec: SidecarSpec = SIDECAR, right: bool = False) -> Part:
    """One angle rail in the sidecar local frame (left by default)."""
    y0 = spec.slide_rail_y0_mm
    y1 = y0 + spec.slide_rail_len_mm
    return slab(polygon(slide_rail_section_pts(spec, right)), XZ_TO_NEG_Y, (0.0, y1, 0.0), y1 - y0)


def slide_rail_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    key = slide_rail_key(spec)
    return [
        AssemblyInstance("slide-rail-left", key, "slide_rails", build_slide_rail(spec)),
        AssemblyInstance("slide-rail-right", key, "slide_rails", build_slide_rail(spec, right=True)),
    ]


__all__ = [
    "build_slide_rail",
    "slide_rail_instances",
    "slide_rail_key",
    "slide_rail_section_pts",
]
