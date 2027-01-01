# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Sim-Rig-Sidecar: 1530 sidecar with rear rack, plexi and an internal Torrent deck.

Quick start::

    from sim_rig_sidecar import (
        SIDECAR, check_sidecar, cut_list, build_sidecar_assembly, estimate_mass_kg,
    )

    spec = SIDECAR                                  # 26 x 54.4 in footprint, 27 in tall, 12U rack
    print(cut_list(spec))                           # 20-piece 1530 cut list
    report = check_sidecar(spec)                    # 11 design-rule checks (13 with the sim-rig bodies)
    model = build_sidecar_assembly(spec)            # sidecar + Torrent TG inside at the top (world frame)
"""
from .fit import (
    FitCheck,
    FitReport,
    check_sidecar,
    estimate_mass_kg,
    sidecar_boxes_world,
    slide_rail_bearing_mm,
    slide_rail_bolt_overlap_mm,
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
from .slide_rails import (
    build_slide_rail,
    slide_rail_instances,
    slide_rail_key,
    slide_rail_section_pts,
)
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
    "build_slide_rail",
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
    "slide_rail_bearing_mm",
    "slide_rail_bolt_overlap_mm",
    "slide_rail_instances",
    "slide_rail_key",
    "slide_rail_section_pts",
    "torrent_bbox_world",
    "torrent_instances_world",
    "torrent_origin_world",
]
