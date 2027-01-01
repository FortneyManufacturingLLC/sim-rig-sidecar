# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Reference overlay of the Fortney sim rig (the neighbour to the right).

Geometry comes from the pinned ``sim-rig`` package (commit b6874ac: the
current Fortney Sim Rig with the shared wheel/monitor uprights, the 45-degree
LG 27GP83B-B triple-monitor array and the eRacing-Lab RS ULTIMATE Gen 2
viewer-only motion setup).  The sidecar never modifies the rig.  The bodies
are used for three things only:

* the viewer's ``sim_rig`` reference node (all 143 solids: 85 rig CAD bodies
  + 42 RS ULTIMATE bottom-assembly solids + 4 RS vertical actuators + 12
  monitor solids);
* the clearance checks in :mod:`sim_rig_sidecar.fit` against the static rig;
* the swept-envelope check in :func:`sim_rig_sidecar.motion.swept_envelope`
  over the full actuator-feasible 6-DOF motion range.

Motion groups (see :mod:`sim_rig_sidecar.motion`): the 85 rig bodies and the
three monitors ride with the rig (``rig``); the four vertical actuator
cylinders are part of the RS platform's two-piece setup in rs-ultimate but
sim-rig @ b6874ac still vendors the single-piece blockouts, so the vendored
vertical actuators are conservatively treated as riding with the rig (the
real cylinder assemblies do; only the short piston rods stay on the upper
layer).  The bottom-assembly solids are split into ``upper`` (upper-layer
frame, slick tyres, pucks, Omni Pod, pivot bridge, clevises) and ``static`` /
``horizontal`` (bottom layer, brackets, sliding plates, lower mounts and the
three horizontal actuators, which stay inside the static platform footprint).
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from build123d import Location
from OCP.gp import gp_Trsf
from OCP.TopLoc import TopLoc_Location

#: sim-rig commit whose geometry this repository references.
SIM_RIG_COMMIT = "b6874ac0ded6b571b43298ddff0aa73ee215d67a"
#: sim-rig's vendored rs_ultimate commit (viewer-only RS ULTIMATE Gen 2 nodes).
RS_ULTIMATE_VENDORED_COMMIT = "be5ce5f"
#: rs-ultimate commit whose 6-DOF motion model (tools/motion.js) is mirrored.
RS_ULTIMATE_MOTION_COMMIT = "b7fad8a88ec69779dd01e7033debaf442bf89917"

#: RS ULTIMATE solid names grouped by how they move on the platform.
_UPPER_NAMES = frozenset(
    {
        "upper-beam-D-front",
        "upper-beam-D-rear",
        "upper-rail-E-left",
        "upper-rail-E-right",
        "slick-tire-front-left",
        "slick-tire-front-right",
        "slick-tire-rear-left",
        "slick-tire-rear-right",
        "suspension-puck-front-left",
        "suspension-puck-front-right",
        "suspension-puck-rear-left",
        "suspension-puck-rear-right",
        "omni-pod",
        "pivot-bridge",
        "tl-clevis-rear",
        "tl-clevis-front",
        "surge-clevis",
    }
)
_HORIZONTAL_NAMES = frozenset({"tl-actuator-rear", "tl-actuator-front", "surge-actuator"})
_VERTICAL_NAMES = frozenset(
    {
        "vertical-actuator-front-left",
        "vertical-actuator-front-right",
        "vertical-actuator-rear-left",
        "vertical-actuator-rear-right",
    }
)


@dataclass(frozen=True)
class RigBody:
    """One placed solid of the Fortney sim rig with its motion group."""

    name: str
    group: str  # "rig" | "upper" | "static" | "horizontal"
    part_key: str
    body: object


def _placed(shape, origin, ex, ey, ez):
    """Return ``shape`` moved by the rigid frame (origin, ex, ey, ez)."""
    trsf = gp_Trsf()
    trsf.SetValues(
        ex[0], ey[0], ez[0], origin[0],
        ex[1], ey[1], ez[1], origin[1],
        ex[2], ey[2], ez[2], origin[2],
    )
    return shape.moved(Location(TopLoc_Location(trsf)))


def _rs_motion_group(name: str) -> str:
    if name in _VERTICAL_NAMES:
        return "rig"
    if name in _HORIZONTAL_NAMES:
        return "horizontal"
    if name in _UPPER_NAMES:
        return "upper"
    return "static"


@lru_cache(maxsize=1)
def rig_bodies() -> tuple[RigBody, ...]:
    """Every placed body of the Fortney sim rig with its motion group."""
    from lg_27gp83b import SPEC as MONITOR_SPEC
    from lg_27gp83b.body import build_head_instances as build_monitor_instances
    from rs_ultimate.attach import TK_RACING_PRO_OFFSET_MM
    from rs_ultimate.model import build_instances as rs_build_instances
    from rs_ultimate.params import RS
    from sim_rig import build_instances, monitor_array_layout
    from sim_rig.params import VARIANTS

    out: list[RigBody] = []
    for inst in build_instances():
        out.append(RigBody(inst.name, "rig", inst.part_key, inst.body))

    offset = Location(tuple(float(v) for v in TK_RACING_PRO_OFFSET_MM))
    for inst in rs_build_instances(RS, include_electronics=False, validate=True):
        out.append(
            RigBody(
                f"rs-{inst.name}",
                _rs_motion_group(inst.name),
                inst.part_key,
                inst.body.moved(offset),
            )
        )

    layout = monitor_array_layout(VARIANTS["standard"])
    for side, place in layout.placements.items():
        for inst in build_monitor_instances(MONITOR_SPEC):
            body = _placed(inst.body, place.monitor_origin, *place.monitor_frame)
            out.append(RigBody(f"monitor-{side}-{inst.name}", "rig", f"lg27gp83b-{inst.part_key}", body))
    return tuple(out)


def rig_reference_bodies() -> tuple:
    """All placed bodies of the Fortney sim rig (world = sim-rig frame)."""
    return tuple(rb.body for rb in rig_bodies())


def bbox_of(body):
    """Axis-aligned bounding box as ``(lo, hi)`` tuples."""
    bb = body.bounding_box()
    return ((bb.min.X, bb.min.Y, bb.min.Z), (bb.max.X, bb.max.Y, bb.max.Z))


def rig_bboxes() -> list[tuple[tuple[float, float, float], tuple[float, float, float]]]:
    """World bounding boxes of every sim-rig body."""
    return [bbox_of(body) for body in rig_reference_bodies()]


def rig_motion_bodies() -> tuple[tuple[str, str, object], ...]:
    """``(name, motion_group, shape)`` triples for :func:`motion.swept_envelope`."""
    return tuple((rb.name, rb.group, rb.body) for rb in rig_bodies())


__all__ = [
    "RS_ULTIMATE_MOTION_COMMIT",
    "RS_ULTIMATE_VENDORED_COMMIT",
    "SIM_RIG_COMMIT",
    "RigBody",
    "bbox_of",
    "rig_bboxes",
    "rig_bodies",
    "rig_motion_bodies",
    "rig_reference_bodies",
]
