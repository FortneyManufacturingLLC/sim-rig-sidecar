# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Seat the Fractal Design Torrent TG *inside* the sidecar at the very top.

The Torrent reference model comes from the pinned ``fractal-torrent`` package
(``VARIANTS["tg"]``: 4 mm tempered glass on both sides, 544 x 242 x 530 mm).
Concept v0.3 places it **inside the enclosure at the top** (not on top of
it): its top face is 1.5" (38.1 mm) below the top of the frame, so it passes
under the 1.5" front top bezel and **slides out the front** (the pedal end of
the rig, world +Y).  It is pushed all the way forward: the case rear (I/O)
face is flush with the sidecar's front face (local Y = length), and the
server rack bay behind it runs flush up to the case's inner face.

Orientation (a 180-degree turn relative to v0.1):

* **left glass panel up** (case x = 0 at the top, case x = 242 on the slide
  rails) - "glass side panel pointing up";
* **top panel controls / I/O at +X, toward the rig** (case +Z -> world +X);
* **case rear (I/O) at +Y, the front of the sidecar** (case +Y -> world +Y),
  so the PC slides out the front under the top bezel; the case front grille
  faces the rack-side gap (world -Y).

World placement maps a case-frame point ``(xc, yc, zc)`` to::

    world = origin + xc * (0, 0, -1) + yc * (0, 1, 0) + zc * (1, 0, 0)
    origin = (X_left + pc_x0, Y_back + pc_y0, pc_z_top)

i.e. world X = origin.x + zc, world Y = origin.y + yc, world Z = origin.z - xc.
"""
from __future__ import annotations

from fractal_torrent.case import build_case_instances
from fractal_torrent.params import VARIANTS

from .geom import AssemblyInstance, place
from .params import (
    SIDECAR,
    TORRENT_DEPTH_MM,
    TORRENT_HEIGHT_MM,
    TORRENT_WIDTH_MM,
    SidecarSpec,
)

#: Torrent variant seated inside the frame (tempered glass on both sides).
TORRENT_VARIANT = "tg"

#: World images of the case axes: case x -> -Z (left panel up), case y -> +Y
#: (rear at the sidecar front), case z -> +X (controls toward the rig).
TORRENT_FRAME = ((0.0, 0.0, -1.0), (0.0, 1.0, 0.0), (1.0, 0.0, 0.0))

#: Torrent node groups that carry the tempered glass side panels.
GLASS_GROUPS = ("left_panel", "right_panel")


def torrent_origin_world(spec: SidecarSpec = SIDECAR) -> tuple[float, float, float]:
    """World position of the Torrent case-frame origin (case corner 0, 0, 0)."""
    wx, wy, wz = spec.world_origin_mm
    ox = wx + spec.pc_x0_mm
    oy = wy + spec.pc_y0_mm
    oz = wz + spec.pc_z_top_mm
    return (ox, oy, oz)


def torrent_bbox_world(spec: SidecarSpec = SIDECAR):
    """World axis-aligned bounding box ``(lo, hi)`` of the seated Torrent."""
    ox, oy, oz = torrent_origin_world(spec)
    return (
        (ox, oy, oz - TORRENT_WIDTH_MM),
        (ox + TORRENT_HEIGHT_MM, oy + TORRENT_DEPTH_MM, oz),
    )


def torrent_instances_world(
    spec: SidecarSpec = SIDECAR, variant: str = TORRENT_VARIANT
) -> list[AssemblyInstance]:
    """The Torrent reference bodies seated inside the frame (world frame).

    Groups are ``torrent_body`` for the case, fans and internals and
    ``torrent_glass`` for the two tempered glass side panels.
    """
    case_spec = VARIANTS[variant]
    origin = torrent_origin_world(spec)
    out: list[AssemblyInstance] = []
    for inst in build_case_instances(case_spec):
        body = place(inst.body, origin, *TORRENT_FRAME)
        glass = inst.part_key == "glass-panel" and inst.group in GLASS_GROUPS
        group = "torrent_glass" if glass else "torrent_body"
        out.append(AssemblyInstance(f"torrent-{inst.name}", inst.part_key, group, body))
    return out


__all__ = [
    "GLASS_GROUPS",
    "TORRENT_FRAME",
    "TORRENT_VARIANT",
    "torrent_bbox_world",
    "torrent_instances_world",
    "torrent_origin_world",
]
