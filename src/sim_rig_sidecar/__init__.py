# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Sim-Rig-Sidecar: 1530 extrusion sidecar with rear rack, plexi and a Torrent deck.

Quick start::

    from sim_rig_sidecar import (
        SIDECAR, check_sidecar, cut_list, build_sidecar_assembly, estimate_mass_kg,
    )

    spec = SIDECAR                                  # 23 x 48.4 in, 27 in deck, 12U rack
    print(cut_list(spec))                           # 1530 cut list (17 pieces)
    report = check_sidecar(spec)                    # design-rule checks
    model = build_sidecar_assembly(spec)            # sidecar + Torrent TG (world frame)
"""
from .fit import (
    FitCheck,
    FitReport,
    check_sidecar,
    estimate_mass_kg,
    sidecar_boxes_world,
)
from .frame import (
    cut_list,
    extrusion_key,
    frame_assembly,
    frame_instances,
    frame_unique_parts,
)
from .model import (
    SIDECAR_NODES,
    VIEWER_NODES,
    bom,
    bom_from_instances,
    build_sidecar_assembly,
    build_sidecar_frame_assembly,
    build_unique_parts,
    part_display_name,
    sidecar_instances_local,
    sidecar_instances_world,
)
from .params import (
    EIA_HOLE_COLUMNS_MM,
    EIA_PANEL_WIDTH_MM,
    EIA_U_MM,
    PROFILE_LONG_MM,
    PROFILE_SHORT_MM,
    RIG_LEFT_FLOOR_X_MM,
    SIDECAR,
    SidecarSpec,
)
from .plexi import (
    build_front_panel,
    build_side_panel,
    front_panel_holes,
    plexi_instances,
    side_panel_holes,
)
from .profiles import mass_kg_per_m, profile_1530, section_1530
from .torrent_mount import (
    TORRENT_FRAME,
    TORRENT_VARIANT,
    torrent_bbox_world,
    torrent_instances_world,
    torrent_origin_world,
)

__all__ = [
    "EIA_HOLE_COLUMNS_MM",
    "EIA_PANEL_WIDTH_MM",
    "EIA_U_MM",
    "PROFILE_LONG_MM",
    "PROFILE_SHORT_MM",
    "RIG_LEFT_FLOOR_X_MM",
    "SIDECAR",
    "SIDECAR_NODES",
    "TORRENT_FRAME",
    "TORRENT_VARIANT",
    "VIEWER_NODES",
    "FitCheck",
    "FitReport",
    "SidecarSpec",
    "bom",
    "bom_from_instances",
    "build_front_panel",
    "build_side_panel",
    "build_sidecar_assembly",
    "build_sidecar_frame_assembly",
    "build_unique_parts",
    "check_sidecar",
    "cut_list",
    "estimate_mass_kg",
    "extrusion_key",
    "frame_assembly",
    "frame_instances",
    "frame_unique_parts",
    "front_panel_holes",
    "mass_kg_per_m",
    "part_display_name",
    "plexi_instances",
    "profile_1530",
    "section_1530",
    "side_panel_holes",
    "sidecar_boxes_world",
    "sidecar_instances_local",
    "sidecar_instances_world",
    "torrent_bbox_world",
    "torrent_instances_world",
    "torrent_origin_world",
]
