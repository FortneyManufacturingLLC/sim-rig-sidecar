# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Sim-Rig-Sidecar: 1530 sidecar with rear rack, plexi and an internal Torrent deck.

Quick start::

    from sim_rig_sidecar import (
        SIDECAR, check_sidecar, cut_list, build_sidecar_assembly, estimate_mass_kg,
    )

    spec = SIDECAR                                  # 23.5 x 54.4 in footprint, 27 in tall, 12U rack
    print(cut_list(spec))                           # {1229.36: 4, 596.9: 4, 609.6: 4}: 12-piece 1530 cut list
    report = check_sidecar(spec)                    # 12 design-rule checks (15 with the full sim-rig bodies)
    model = build_sidecar_assembly(spec)            # sidecar + footless Torrent TG inside at the top (world frame)
"""
from .fit import (
    FitCheck,
    FitReport,
    check_sidecar,
    estimate_mass_kg,
    rack_rail_mass_kg,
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
    RIG_CHASSIS_LEFT_X_MM,
    RIG_FLOOR_Z_MM,
    RIG_FRONT_Y_MM,
    RIG_STATIC_PLATFORM_LEFT_X_MM,
    RIG_SWEPT_LEFT_X_MM,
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
from .rack_rails import (
    RACK_RAIL_KEY,
    build_rack_rail,
    rack_rail_hole_centres_z,
    rack_rail_instances,
    rack_rail_key,
)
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
    "HORIZONTAL_ACTUATORS",
    "NEUTRAL",
    "PROFILE_LONG_MM",
    "PROFILE_SHORT_MM",
    "RACK_RAIL_KEY",
    "RIG_CHASSIS_LEFT_X_MM",
    "RIG_FLOOR_Z_MM",
    "RIG_FRONT_Y_MM",
    "RIG_STATIC_PLATFORM_LEFT_X_MM",
    "RIG_SWEPT_LEFT_X_MM",
    "SIDECAR",
    "SIDECAR_NODES",
    "TORRENT_FRAME",
    "TORRENT_VARIANT",
    "VIEWER_NODES",
    "FitCheck",
    "FitReport",
    "Pose",
    "SidecarSpec",
    "StrokeState",
    "SweptEnvelope",
    "bom",
    "bom_from_instances",
    "build_front_panel",
    "build_rack_rail",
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
    "horizontal_extensions",
    "mass_kg_per_m",
    "part_display_name",
    "plexi_instances",
    "pose_feasible",
    "profile_1530",
    "rack_rail_hole_centres_z",
    "rack_rail_instances",
    "rack_rail_key",
    "rack_rail_mass_kg",
    "rig_points",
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
    "strokes",
    "swept_envelope",
    "torrent_bbox_world",
    "torrent_instances_world",
    "torrent_origin_world",
    "total_extrusion_length_mm",
    "upper_points",
    "vertical_strokes",
]
