# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Seat the Fractal Design Torrent TG on top of the sidecar.

The Torrent reference model comes from the pinned ``fractal-torrent`` package
(``VARIANTS["tg"]``: 4 mm tempered glass on both sides, 544 x 242 x 530 mm).
It lies on the sidecar deck with:

* its **right side panel down** (resting on the deck) and the **left glass
  panel up** - "glass side panel pointing up";
* its **top panel controls facing the rig** (case +Z -> world +X, the rig is
  to the right of the sidecar);
* its **rear (I/O) at the rear of the sidecar** (case +Y -> world -Y) so it
  slides out the back (world -Y) over the top long rails.

World placement maps a case-frame point ``(xc, yc, zc)`` to::

    world = origin + xc * (0, 0, 1) + yc * (0, -1, 0) + zc * (1, 0, 0)
    origin = (X_left + torrent_local_x0, Y_rear + torrent_local_y1, z_deck)

i.e. world X = origin.x + zc (case top/controls at the largest X, toward the
rig), world Y = origin.y - yc (case rear at the smallest Y), world Z =
origin.z + xc (right side panel at the top).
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

#: Torrent variant seated on the deck (tempered glass on both sides).
TORRENT_VARIANT = "tg"

#: World images of the case axes: case x -> +Z, case y -> -Y, case z -> +X.
TORRENT_FRAME = ((0.0, 0.0, 1.0), (0.0, -1.0, 0.0), (1.0, 0.0, 0.0))

#: Torrent node groups that carry the tempered glass side panels.
GLASS_GROUPS = ("left_panel", "right_panel")


def torrent_origin_world(spec: SidecarSpec = SIDECAR) -> tuple[float, float, float]:
    """World position of the Torrent case-frame origin (case corner 0, 0, 0)."""
    ox = spec.world_origin_mm[0] + spec.torrent_local_x0_mm
    oy = spec.world_origin_mm[1] + spec.torrent_local_y1_mm
    oz = spec.z_deck_mm
    return (ox, oy, oz)


def torrent_bbox_world(spec: SidecarSpec = SIDECAR):
    """World axis-aligned bounding box ``(lo, hi)`` of the seated Torrent."""
    ox, oy, oz = torrent_origin_world(spec)
    return (
        (ox, oy - TORRENT_DEPTH_MM, oz),
        (ox + TORRENT_HEIGHT_MM, oy, oz + TORRENT_WIDTH_MM),
    )


def torrent_instances_world(
    spec: SidecarSpec = SIDECAR, variant: str = TORRENT_VARIANT
) -> list[AssemblyInstance]:
    """The Torrent reference bodies placed on the sidecar deck (world frame).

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
