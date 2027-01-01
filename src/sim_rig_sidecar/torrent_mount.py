# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Seat the Fractal Design Torrent TG *upright* at the front-right of the sidecar.

The Torrent reference model comes from the pinned ``fractal-torrent`` package
(``VARIANTS["tg"]``: 4 mm tempered glass both sides, 242 x 544 x 530 mm with
its 35 mm feet).  Concept v0.7 stands it **upright, feet on**, at the front
right of the sidecar:

* **case front grille faces +Y** (the front / pedal end), so the intake has
  the open front through the end-frame opening;
* **case rear panel, exhaust and cables face -Y**, straight into the rack bay
  toward the servers;
* **case right glass side faces +X**, the open right side of the sidecar
  (10 mm gap to the right uprights; no side plexi panels are modelled in
  v0.7) so the PC's glass side is visible from the right;
* it stands on its own feet on the 1/2" plywood base shelf at Z 88.9, so its
  top lid is at Z 618.9 - 28.8 mm below the underside of the top front
  horizontal and 44.675 mm below the 1/4" plexiglass top panel (underside
  Z 663.575); it slides out the open front through the 482.6 x 609.6 mm
  end-frame opening (left 230.6 mm, right 10.0 mm, top 28.8 mm clearance).

Placement maps a case-frame point ``(xc, yc, zc)`` (xc 0..242 width, yc 0..544
front->rear, zc 0..530 feet->top) to::

    world = origin + xc * (-1, 0, 0) + yc * (0, -1, 0) + zc * (0, 0, 1)
    origin = (world_x + pc_x1, world_y + pc_y1, world_z + pc_z_bottom)

i.e. world X = origin.x - xc (right side at origin.x), world Y = origin.y - yc
(front grille at origin.y), world Z = origin.z + zc.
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

#: World images of the case axes (upright, turned 180 deg about Z):
#: case x -> -X (right glass side toward +X), case y -> -Y (front grille at +Y,
#: cables at -Y toward the rack), case z -> +Z (feet down, top lid up).
TORRENT_FRAME = ((-1.0, 0.0, 0.0), (0.0, -1.0, 0.0), (0.0, 0.0, 1.0))

#: Torrent node groups that carry the tempered glass side panels.
GLASS_GROUPS = ("left_panel", "right_panel")
#: Part key of the four feet (kept installed: the PC stands upright on them).
FOOT_PART_KEY = "foot"


def torrent_origin_world(spec: SidecarSpec = SIDECAR) -> tuple[float, float, float]:
    """World position of the Torrent case-frame origin (case corner 0, 0, 0)."""
    wx, wy, wz = spec.world_origin_mm
    ox = wx + spec.pc_x1_mm
    oy = wy + spec.pc_y1_mm
    oz = wz + spec.pc_z_bottom_mm
    return (ox, oy, oz)


def torrent_bbox_world(spec: SidecarSpec = SIDECAR):
    """World axis-aligned bounding box ``(lo, hi)`` of the seated upright Torrent."""
    ox, oy, oz = torrent_origin_world(spec)
    return (
        (ox - TORRENT_WIDTH_MM, oy - TORRENT_DEPTH_MM, oz),
        (ox, oy, oz + TORRENT_HEIGHT_MM),
    )


def torrent_instances_world(
    spec: SidecarSpec = SIDECAR, variant: str = TORRENT_VARIANT
) -> list[AssemblyInstance]:
    """The Torrent reference bodies seated upright at the front-right (world frame).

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
    "FOOT_PART_KEY",
    "GLASS_GROUPS",
    "TORRENT_FRAME",
    "TORRENT_VARIANT",
    "torrent_bbox_world",
    "torrent_instances_world",
    "torrent_origin_world",
]
