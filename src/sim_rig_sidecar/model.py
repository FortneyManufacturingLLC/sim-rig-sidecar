# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Assembly, unique-part and BOM views of the Sim-Rig-Sidecar (concept v0.6).

Everything is placed in the **world frame** of the sim rig (X across, +Y
toward the pedals = front, +Z up, origin at the rig's rear-left base-frame
corner, room floor at Z = -220), so the sidecar bodies, the upright Torrent
and the full ``sim-rig`` reference (rig + RS ULTIMATE motion platform +
monitors) can be dropped into the same scene.
"""
from __future__ import annotations

from build123d import Compound, Pos
from fractal_torrent.case import build_case_instances
from fractal_torrent.model import part_display_name as torrent_part_name
from fractal_torrent.params import VARIANTS

from .frame import frame_instances, frame_unique_parts
from .geom import AssemblyInstance
from .params import SIDECAR, SidecarSpec
from .plexi import (
    build_front_panel,
    build_side_panel,
    front_panel_key,
    plexi_instances,
    side_panel_key,
)
from .rack_plate import (
    RACK_PLATE_PREFIX,
    build_rack_plate,
    rack_plate_instances,
    rack_plate_key,
)
from .shelf_rails import build_shelf_rail, shelf_rail_instances, shelf_rail_key
from .torrent_mount import TORRENT_VARIANT, torrent_instances_world
from .wood_panels import (
    build_pc_base_shelf,
    build_table_top,
    pc_base_key,
    table_top_key,
    wood_panel_instances,
)

#: Nodes that belong to the sidecar (frame + rack strips + shelf rails + plexi + wood deck + Torrent).
SIDECAR_NODES: tuple[str, ...] = (
    "sidecar_frame",
    "rack_plate",
    "shelf_rails",
    "sidecar_plexi",
    "wood_panels",
    "torrent_body",
    "torrent_glass",
)
#: Viewer node order: the sim-rig reference first, then the sidecar nodes.
VIEWER_NODES: tuple[str, ...] = ("sim_rig",) + SIDECAR_NODES

_EXTRUSION_PREFIX = "extrusion-1530-"
_SHELF_RAIL_PREFIX = "shelf-rail-angle-"
_PLEXI_NAMES = {
    "plexi-panel-side": "Plexiglass side panel, 3 mm clear",
    "plexi-panel-front": "Plexiglass lower front panel (removable clear door), 3 mm clear",
}


def part_display_name(part_key: str) -> str:
    """Human name for a sidecar or Torrent part key."""
    if part_key.startswith(_EXTRUSION_PREFIX):
        length = float(part_key[len(_EXTRUSION_PREFIX):])
        return f"15-series 1530 T-slot extrusion, {length:g} mm ({length / 25.4:.2f} in), raw silver"
    if part_key.startswith(_SHELF_RAIL_PREFIX):
        return "Aluminium angle server shelf rail, 2 in x 2 in x 1/8 in, raw silver"
    if part_key.startswith(RACK_PLATE_PREFIX):
        dims = part_key[len(RACK_PLATE_PREFIX) + 1 :]
        return (
            "Tapped rear rack plate strip, 1/4 in 6061-T6 aluminium, "
            f"{dims.replace('x', ' x ')} mm, 24 x 10-32 UNF tapped holes"
        )
    if part_key.startswith("table-top-plywood-"):
        dims = part_key[len("table-top-plywood-"):]
        return f"Recessed table top, 3/4 in plywood ({dims.replace('x', ' x ')} mm)"
    if part_key.startswith("pc-base-shelf-plywood-"):
        dims = part_key[len("pc-base-shelf-plywood-"):]
        return f"PC base shelf, 1/2 in plywood ({dims.replace('x', ' x ')} mm)"
    for prefix, name in _PLEXI_NAMES.items():
        if part_key.startswith(prefix):
            dims = part_key[len(prefix) + 1 :]
            return f"{name} ({dims.replace('x', ' x ')} mm)"
    return torrent_part_name(part_key)


def sidecar_instances_local(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """Frame, rack strips, shelf rails, plexi and wood deck instances in the sidecar local frame."""
    return (
        frame_instances(spec)
        + rack_plate_instances(spec)
        + shelf_rail_instances(spec)
        + plexi_instances(spec)
        + wood_panel_instances(spec)
    )


def sidecar_instances_world(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """Frame + strips + shelf rails + plexi + wood deck + upright Torrent, in the world frame."""
    ox, oy, oz = spec.world_origin_mm
    out: list[AssemblyInstance] = []
    for inst in sidecar_instances_local(spec):
        body = inst.body if (ox, oy, oz) == (0.0, 0.0, 0.0) else Pos(ox, oy, oz) * inst.body
        out.append(AssemblyInstance(inst.name, inst.part_key, inst.group, body))
    out.extend(torrent_instances_world(spec))
    return out


def build_sidecar_assembly(spec: SidecarSpec = SIDECAR) -> Compound:
    """Sidecar + Torrent as one compound in the world frame."""
    return Compound(
        children=[inst.body for inst in sidecar_instances_world(spec)],
        label="sim-rig-sidecar",
    )


def build_sidecar_frame_assembly(spec: SidecarSpec = SIDECAR) -> Compound:
    """The 14 cut 1530 extrusions as one compound (sidecar local frame)."""
    return Compound(children=[inst.body for inst in frame_instances(spec)], label="sim-rig-sidecar-frame")


def build_unique_parts(spec: SidecarSpec = SIDECAR) -> dict[str, object]:
    """One representative body per unique part key (local / case frames)."""
    parts: dict[str, object] = dict(frame_unique_parts(spec))
    parts[rack_plate_key(spec)] = build_rack_plate(spec)
    parts[shelf_rail_key(spec)] = build_shelf_rail(spec)
    parts[table_top_key(spec)] = build_table_top(spec)
    parts[pc_base_key(spec)] = build_pc_base_shelf(spec)
    parts[side_panel_key(spec)] = build_side_panel(spec)
    parts[front_panel_key(spec)] = build_front_panel(spec)
    for inst in build_case_instances(VARIANTS[TORRENT_VARIANT]):
        parts.setdefault(inst.part_key, inst.body)
    return parts


def bom_from_instances(instances: list[AssemblyInstance]) -> list[dict]:
    """Bill of materials aggregated by part key from placed instances."""
    rows: dict[str, dict] = {}
    for inst in sorted(instances, key=lambda i: (i.part_key, i.group)):
        group = "torrent" if inst.group.startswith("torrent_") else inst.group
        row = rows.get(inst.part_key)
        if row is None:
            rows[inst.part_key] = {
                "part_key": inst.part_key,
                "name": part_display_name(inst.part_key),
                "group": group,
                "qty": 1,
            }
        else:
            row["qty"] += 1
    return [rows[key] for key in sorted(rows)]


def bom(spec: SidecarSpec = SIDECAR) -> list[dict]:
    """Full BOM: sidecar frame, strips, shelf rails, plexi, wood deck and the upright Torrent."""
    return bom_from_instances(sidecar_instances_world(spec))


__all__ = [
    "SIDECAR_NODES",
    "VIEWER_NODES",
    "bom",
    "bom_from_instances",
    "build_sidecar_assembly",
    "build_sidecar_frame_assembly",
    "build_unique_parts",
    "part_display_name",
    "sidecar_instances_local",
    "sidecar_instances_world",
]
