# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Sim-Rig-Sidecar: upright-PC 22 in 1530 sidecar with tapped rack strips, angle shelves and a 1/4" plexi top panel in the top T-slot.

Quick start::

    from sim_rig_sidecar import (
        SIDECAR, check_sidecar, cut_list, build_sidecar_assembly, estimate_mass_kg,
    )

    spec = SIDECAR                                  # 22.0 x 54.4 in footprint, 27 in tall, 8U rack
    print(cut_list(spec))                           # 14-piece 1530 cut list
    report = check_sidecar(spec)                    # 14 design-rule checks (17 with the full sim-rig bodies)
    model = build_sidecar_assembly(spec)            # sidecar + upright Torrent TG (world frame)
"""
from .base_shelf import (
    base_shelf_instances,
    build_pc_base_shelf,
    pc_base_key,
)
from .fit import (
    FitCheck,
    FitReport,
    base_shelf_mass_kg,
    check_sidecar,
    estimate_mass_kg,
    rack_plate_mass_kg,
    shelf_rail_bearing_mm,
    shelf_rail_bolt_overlap_mm,
    shelf_rail_mass_kg,
    sidecar_boxes_world,
    top_panel_mass_kg,
)
from .frame import (
    cut_list,
    extrusion_key,
    frame_assembly,
    frame_instances,
    frame_unique_parts,
    total_extrusion_length_mm,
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
from .motion import (
    HORIZONTAL_ACTUATORS,
    NEUTRAL,
    Pose,
    StrokeState,
    SweptEnvelope,
    horizontal_extensions,
    pose_feasible,
    rig_points,
    strokes,
    swept_envelope,
    upper_points,
    vertical_strokes,
)
from .params import (
    EIA_HOLE_COLUMNS_MM,
    EIA_PANEL_WIDTH_MM,
    EIA_U_MM,
    PROFILE_LONG_MM,
    PROFILE_SHORT_MM,
    RACK_THREAD,
    RIG_CHASSIS_LEFT_X_MM,
    RIG_FLOOR_Z_MM,
    RIG_FRONT_Y_MM,
    RIG_STATIC_PLATFORM_LEFT_X_MM,
    RIG_SWEPT_LEFT_X_MM,
    SIDECAR,
    SidecarSpec,
)
from .profiles import mass_kg_per_m, profile_1530, section_1530
from .rack_plate import (
    RACK_PLATE_PREFIX,
    build_rack_plate,
    rack_plate_instances,
    rack_plate_key,
    rack_plate_tapped_holes_xz,
)
from .shelf_rails import (
    build_shelf_rail,
    shelf_rail_instances,
    shelf_rail_key,
    shelf_rail_section_pts,
)
from .top_panel import (
    TOP_PANEL_PREFIX,
    build_top_panel,
    top_panel_instances,
    top_panel_key,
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
    "HORIZONTAL_ACTUATORS",
    "NEUTRAL",
    "PROFILE_LONG_MM",
    "PROFILE_SHORT_MM",
    "RACK_PLATE_PREFIX",
    "RACK_THREAD",
    "RIG_CHASSIS_LEFT_X_MM",
    "RIG_FLOOR_Z_MM",
    "RIG_FRONT_Y_MM",
    "RIG_STATIC_PLATFORM_LEFT_X_MM",
    "RIG_SWEPT_LEFT_X_MM",
    "SIDECAR",
    "SIDECAR_NODES",
    "TOP_PANEL_PREFIX",
    "TORRENT_FRAME",
    "TORRENT_VARIANT",
    "VIEWER_NODES",
    "FitCheck",
    "FitReport",
    "Pose",
    "SidecarSpec",
    "StrokeState",
    "SweptEnvelope",
    "base_shelf_instances",
    "base_shelf_mass_kg",
    "bom",
    "bom_from_instances",
    "build_pc_base_shelf",
    "build_rack_plate",
    "build_shelf_rail",
    "build_sidecar_assembly",
    "build_sidecar_frame_assembly",
    "build_top_panel",
    "build_unique_parts",
    "check_sidecar",
    "cut_list",
    "estimate_mass_kg",
    "extrusion_key",
    "frame_assembly",
    "frame_instances",
    "frame_unique_parts",
    "horizontal_extensions",
    "mass_kg_per_m",
    "part_display_name",
    "pc_base_key",
    "pose_feasible",
    "profile_1530",
    "rack_plate_instances",
    "rack_plate_key",
    "rack_plate_mass_kg",
    "rack_plate_tapped_holes_xz",
    "rig_points",
    "section_1530",
    "shelf_rail_bearing_mm",
    "shelf_rail_bolt_overlap_mm",
    "shelf_rail_instances",
    "shelf_rail_key",
    "shelf_rail_mass_kg",
    "shelf_rail_section_pts",
    "sidecar_boxes_world",
    "sidecar_instances_local",
    "sidecar_instances_world",
    "strokes",
    "swept_envelope",
    "top_panel_instances",
    "top_panel_key",
    "top_panel_mass_kg",
    "torrent_bbox_world",
    "torrent_instances_world",
    "torrent_origin_world",
    "total_extrusion_length_mm",
    "upper_points",
    "vertical_strokes",
]
