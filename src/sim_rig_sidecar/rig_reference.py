# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Reference overlay of the Fortney sim rig (the neighbour to the right).

Geometries come from the pinned ``sim-rig`` package (commit a689f7a, the live
``sim-rig`` model); the sidecar never modifies the rig. The bodies are used
for two things only:

* the viewer's ``sim_rig`` reference node, and
* the clearance check in :mod:`sim_rig_sidecar.fit` (the sidecar must not
  touch the rig or its left monitor arm).
"""
from __future__ import annotations

from functools import lru_cache

#: sim-rig commit whose geometry this repository references.
SIM_RIG_COMMIT = "a689f7af4d9314f2658df5bb32a210ffe03ab1f9"


@lru_cache(maxsize=1)
def rig_reference_bodies() -> tuple:
    """All placed bodies of the Fortney sim rig (world = sim-rig frame)."""
    from sim_rig import build_instances

    return tuple(inst.body for inst in build_instances())


def bbox_of(body):
    """Axis-aligned bounding box as ``(lo, hi)`` tuples."""
    bb = body.bounding_box()
    return ((bb.min.X, bb.min.Y, bb.min.Z), (bb.max.X, bb.max.Y, bb.max.Z))


def rig_bboxes() -> list[tuple[tuple[float, float, float], tuple[float, float, float]]]:
    """World bounding boxes of every sim-rig body."""
    return [bbox_of(body) for body in rig_reference_bodies()]


__all__ = ["SIM_RIG_COMMIT", "bbox_of", "rig_bboxes", "rig_reference_bodies"]
