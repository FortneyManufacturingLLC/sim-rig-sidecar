# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Every dimension the Sim-Rig-Sidecar depends on (concept v0.4).

The sidecar is built from **15-series 1530** T-slot extrusion (1.5" x 3.0" =
38.1 x 76.2 mm, raw silver), 3 mm clear plexiglass panels, **2" x 2" x 1/8"
aluminium angle** for both the PC slide rails and the rack rails, and the
Torrent TG **with its feet removed**.  It parks to the left of the Fortney
sim rig (``sim-rig`` @ b6874ac) with its full eRacing-Lab RS ULTIMATE Gen 2
motion setup.

**v0.4 (narrowest yet, angle-iron rack):**

* **Frame width 23.0" -> 23.5" (584.2 -> 596.9 mm)**: clear opening between
  the end-frame verticals is 520.7 mm (20.5").  The Torrent's 35 mm feet
  stick 16 mm past the front grille, so with **the feet removed** the PC is
  514 mm across and passes with 3.35 mm (0.13") each side.  (With the feet
  on it is 530 mm and would need a 612.9 mm / 24.13" frame.)
* **12 extrusions**: 4 x 48.4" long beams + 4 x 23.5" end-frame horizontals
  + 4 x 24.0" corner verticals.  Overall length stays 48.4" + 2 x 3.0" =
  **54.4"**; height stays **27.0"**.
* **No separate off-the-shelf rack rails.**  The 12U rack is carried by
  **four 2" x 2" x 1/8" aluminium angle rails** (same stock as the PC slide
  rails), 533.4 mm (12U) long, one part cut four times: the 50.8 mm hole leg
  stands on the bottom long beam and under the top long beam (15.45 mm
  overlap with the beams, flange foot resting on the beam) and carries 36
  square cage-nut holes on the EIA 3-per-U pattern; the 3.175 mm flange
  turns into the bay on the outboard edge.  Back pair flush with the inner
  face of the back end frame (Y 76.2); PC-side pair flush with the PC inner
  face (Y 837.76).  The clear opening between the left/right angle rails is
  **450.0 mm** (standard 19" rack opening) and the bay is **761.56 mm
  (30.0") deep**.  Between the bottom beams (top face Z 76.2) and top beams
  (underside Z 609.6) is exactly 12U (533.4 mm).
* **Torrent TG inside at the very top, pushed all the way forward, feet
  removed**: rear (I/O) face flush with the frame front face (Y = length),
  top face 1.5" below the top of the frame, left glass panel up, top-panel
  controls facing the rig; slides out the front on two 2" x 2" x 1/8"
  aluminium angle slide rails (544 mm, flush from the PC inner face to the
  front face).

Frames:

* **Sidecar frame** (local): X 0..width (0 = outer/left face, width = face
  toward the rig), Y 0 = back .. length = front (pedal end), Z 0 = floor.
* **World frame** = the ``sim-rig`` frame: X across (left negative), +Y
  toward the pedals, +Z up, origin at the rig's rear-left base-frame corner
  (room floor = bottom of the RS ULTIMATE platform, world Z = -220).
"""
from __future__ import annotations

from dataclasses import dataclass

IN = 25.4

#: 15-series 1530 T-slot profile: 1.5" x 3.0".
PROFILE_SHORT_MM = 1.5 * IN  # 38.1
PROFILE_LONG_MM = 3.0 * IN  # 76.2

#: EIA-310 19-inch rack dimensions.
EIA_U_MM = 44.45  # 1 rack unit
EIA_PANEL_WIDTH_MM = 19.0 * IN  # 482.6 equipment front panel
EIA_HOLE_COLUMNS_MM = 18.312 * IN  # 465.1248 hole-column spacing
#: The 3-hole repeating pattern inside one U: 5/8", 5/8", 1/2" (from U bottom).
EIA_HOLE_OFFSETS_MM = (0.25 * IN, 0.875 * IN, 1.5 * IN)  # 6.35, 22.225, 38.1
#: Standard clear opening between the left/right 19-inch mounting rails.
RACK_CLEAR_OPENING_MM = 450.0  # 17.72 in between the two rack angle rails

# ---------------------------------------------------------------------------
# Reference geometry measured from sim-rig @ b6874ac0ded6b571b43298ddff0aa73ee215d67a
# (the live "Fortney Sim Rig" model with the RS ULTIMATE Gen 2 motion setup).
# ---------------------------------------------------------------------------
#: Bottom of the RS ULTIMATE bottom layer = the room floor (rig base frame at Z 0).
RIG_FLOOR_Z_MM = -220.0
#: Front uprights Y 1450..1530 (the pedal end = the front of the rig).
RIG_FRONT_Y_MM = 1530.0
#: Static footprint of the RS ULTIMATE bottom layer, X -260..840, Y 30..1420.
RIG_STATIC_PLATFORM_LEFT_X_MM = -260.0
#: Leftmost chassis body at rest: left uprights X -40..0 (Z 0..1210).
RIG_CHASSIS_LEFT_X_MM = -40.0
#: Worst-case left reach of the whole rig over its actuator-feasible 6-DOF
#: range, within the sidecar's Y/Z window (floor..floor+685.8 mm): the left
#: vertical actuator's cylinder at full roll (-11.43 deg) + yaw (-11.46 deg) +
#: sway (-3.49 mm) + surge (-48.8 mm) reaches X = -325.47 mm.  Rounded up to
#: -325.5 mm.  Checked against the real rig geometry by ``motion.swept_envelope``.
RIG_SWEPT_LEFT_X_MM = -325.5
#: Left monitor arm beam bounding box (sim-rig @ b6874ac, 45 deg monitor array).
RIG_MONITOR_ARM_LEFT_X_MM = (-580.73, -142.32)
RIG_MONITOR_ARM_Y_MM = (272.91, 711.32)
RIG_MONITOR_ARM_Z_MM = (1020.0, 1100.0)
#: Left VESA plate.
RIG_LEFT_VESA_X_MM = (-358.49, -200.10)
RIG_LEFT_VESA_Y_MM = (392.19, 550.59)
RIG_LEFT_VESA_Z_MM = (950.0, 1170.0)
#: Left monitor pivot bolt.
RIG_MONITOR_PIVOT_X_MM = (-229.64, -217.64)
RIG_MONITOR_PIVOT_Y_MM = (624.0, 636.0)
RIG_MONITOR_PIVOT_Z_MM = (970.0, 1066.0)
#: Monitor shell underside (LG 27GP83B-B array).
RIG_MONITOR_SHELL_Z_MM = (877.6, 1242.4)

#: Torrent TG (the reference model from fractal-torrent @ 39f40fe) envelope.
TORRENT_WIDTH_MM = 242.0  # case width -> thickness lying on its side (vertical, Z)
TORRENT_HEIGHT_MM = 530.0  # case height incl. 35 mm feet -> across the sidecar (X)
TORRENT_DEPTH_MM = 544.0  # case depth incl. 19 mm front grille -> along the sidecar (Y)
TORRENT_FEET_HEIGHT_MM = 35.0  # feet underside (z 0) to body bottom (z 35)
#: The front grille / front filter hang 19 mm below the body bottom (case z 35)
#: down to case z = 16, so with the feet (case z 0..35) removed the case still
#: spans case z 16..530 = 514 mm across X (not 495 mm).
TORRENT_GRILLE_BOTTOM_Z_MM = 16.0  # lowest remaining case-frame z without feet
TORRENT_FRONT_DROP_MM = TORRENT_FEET_HEIGHT_MM - TORRENT_GRILLE_BOTTOM_Z_MM  # 19.0
TORRENT_FOOTLESS_ACROSS_MM = TORRENT_HEIGHT_MM - TORRENT_GRILLE_BOTTOM_Z_MM  # 514.0
TORRENT_BODY_HEIGHT_MM = 495.0  # without feet / front protrusion (reference only)


@dataclass(frozen=True)
class SidecarSpec:
    """Dimensions and placement of the Sim-Rig-Sidecar (mm unless noted)."""

    # --- 1530 stock (12 pieces total) ----------------------------------------
    #: The four left/right beams: 97" cut in half minus 0.1" kerf = 48.4".
    long_rail_mm: float = 48.4 * IN  # 1229.36
    #: Depth of the front and back end frames (3.0" 1530 lying flat / on edge).
    end_frame_depth_mm: float = 3.0 * IN  # 76.2
    #: Outer width of the sidecar across X (23.5"): 520.7 mm clear between the
    #: end-frame verticals -> the footless Torrent (514 mm) passes with 3.35 mm
    #: each side, and the 19" rack fits with its 450 mm clear opening.
    width_mm: float = 23.5 * IN  # 596.9
    rail_short_mm: float = PROFILE_SHORT_MM  # the 1.5" side of the 1530
    rail_long_mm: float = PROFILE_LONG_MM  # the 3.0" side of the 1530

    # --- rear server rack: 12U between the existing beams --------------------
    rack_units: int = 12  # 12U between the bottom and top long beams
    rack_hole_columns_mm: float = EIA_HOLE_COLUMNS_MM  # 465.1248
    rack_clear_opening_mm: float = RACK_CLEAR_OPENING_MM  # 450.0 between the angle rails

    # --- rack rails: 2" x 2" x 1/8" aluminium angle, same stock as the PC slides
    rack_rail_size_mm: float = 2.0 * IN  # 50.8 legs
    rack_rail_thickness_mm: float = 0.125 * IN  # 3.175
    rack_rail_hole_mm: float = 9.5  # 0.375" square cage-nut hole
    rack_rail_hole_corner_mm: float = 1.2

    # --- Torrent inside at the very top, pushed flush with the front --------
    #: Gap from the top of the frame down to the top face of the PC: 1.5".
    pc_top_below_top_mm: float = 1.5 * IN  # 38.1
    #: The PC rear (I/O) face is flush with the sidecar front face.
    pc_rear_flush: bool = True
    #: Feet removed: the 35 mm feet stick out sideways on the PC's left side
    #: and the front fascia hangs to 19 mm, so the PC is 514 mm across instead
    #: of 530 mm - that is what lets the frame shrink to 23.5".
    pc_feet_installed: bool = False

    # --- aluminium angle slide rails (2" x 2" x 1/8") ------------------------
    slide_rail_size_mm: float = 2.0 * IN  # 50.8
    slide_rail_thickness_mm: float = 0.125 * IN  # 3.175
    slide_rail_len_mm: float = TORRENT_DEPTH_MM  # 544.0: PC inner face to front face

    # --- plexiglass panels ----------------------------------------------------
    plexi_mm: float = 3.0
    plexi_side_inset_y_mm: float = 20.0
    plexi_side_z_mm: tuple[float, float] = (30.0, 660.0)
    plexi_side_hole_columns_y_mm: tuple[float, ...] = (150.0, 500.0, 850.0, 1200.0)
    plexi_hole_diameter_mm: float = 6.6
    plexi_front_z_mm: tuple[float, float] = (40.0, 395.0)
    plexi_front_hole_rows_z_mm: tuple[float, ...] = (110.0, 330.0)

    # --- placement beside the rig (world = sim-rig frame) -------------------
    #: Worst-case left reach of the rig over its full motion range (constants above).
    rig_swept_left_x_mm: float = RIG_SWEPT_LEFT_X_MM
    #: Design clearance between the sidecar's right face and the swept rig envelope.
    rig_motion_clearance_mm: float = 10.0
    rig_front_y_mm: float = RIG_FRONT_Y_MM
    rig_floor_z_mm: float = RIG_FLOOR_Z_MM

    # ------------------------------------------------------------------ checks
    def validate(self) -> None:
        if self.long_rail_mm <= 0.0 or self.end_frame_depth_mm <= 0.0:
            raise ValueError("long rails and end frames must have positive size")
        if self.width_mm <= 2.0 * self.rail_short_mm:
            raise ValueError("sidecar width must exceed two 1530 rail widths")
        if self.rack_units < 1:
            raise ValueError("rack needs at least 1U")
        if self.plexi_mm <= 0.0 or self.rig_motion_clearance_mm < 0.0:
            raise ValueError("plexi thickness must be positive and the motion clearance non-negative")
        if self.pc_top_below_top_mm <= 0.0:
            raise ValueError("PC top clearance must be positive")
        if self.slide_rail_thickness_mm <= 0.0 or self.slide_rail_size_mm <= self.slide_rail_thickness_mm:
            raise ValueError("slide rail angle section is invalid")
        if self.rack_rail_thickness_mm <= 0.0 or self.rack_rail_size_mm <= self.rack_rail_thickness_mm:
            raise ValueError("rack rail angle section is invalid")
        if self.rack_clear_opening_mm >= self.rack_hole_columns_mm or self.rack_clear_opening_mm <= 0.0:
            raise ValueError("rack clear opening must be smaller than the EIA hole columns")
        if self.rack_clear_opening_mm / 2.0 + self.rack_rail_hole_mm / 2.0 > self.rack_hole_columns_mm / 2.0:
            raise ValueError("rack rail hole row does not fit in the angle leg")

    # ------------------------------------------------------- overall / derived
    @property
    def length_mm(self) -> float:
        """Overall length: 48.4" long beams + the two 3.0" end frames = 54.4"."""
        return self.long_rail_mm + 2.0 * self.end_frame_depth_mm  # 1381.76

    @property
    def inner_width_mm(self) -> float:
        """Clear width between the left and right end-frame verticals."""
        return self.width_mm - 2.0 * self.rail_short_mm  # 520.7

    @property
    def u_stack_mm(self) -> float:
        """Rack height: 12U = 533.4 mm between the bottom and top long beams."""
        return self.rack_units * EIA_U_MM  # 533.4

    @property
    def height_mm(self) -> float:
        """Overall height: bottom beams 3" + 12U + top beams 3" = 27.0"."""
        return 2.0 * self.rail_long_mm + self.u_stack_mm  # 685.8

    @property
    def end_vertical_len_mm(self) -> float:
        """Corner verticals butted between the end-frame horizontals: 24.0"."""
        return self.height_mm - 2.0 * self.rail_short_mm  # 609.6

    # --------------------------------------------------------------- rack bay
    @property
    def rack_hole_columns_x_mm(self) -> tuple[float, float]:
        """X centres of the 19-inch EIA hole columns (left, right)."""
        half = self.rack_hole_columns_mm / 2.0
        return (self.width_mm / 2.0 - half, self.width_mm / 2.0 + half)  # 65.8876, 531.0124

    @property
    def rack_z0_mm(self) -> float:
        """Bottom of the rack space = top face of the bottom long beams."""
        return self.rail_long_mm  # 76.2

    @property
    def rack_z1_mm(self) -> float:
        """Top of the rack space = underside of the top long beams."""
        return self.height_mm - self.rail_long_mm  # 609.6

    @property
    def rack_rail_len_mm(self) -> float:
        """Height of each vertical rack angle rail = 12U."""
        return self.rack_z1_mm - self.rack_z0_mm  # 533.4

    @property
    def rack_rail_inboard_edge_x_mm(self) -> tuple[float, float]:
        """X of the inboard (bay-side) edges of the left/right rack rails."""
        half = self.rack_clear_opening_mm / 2.0
        return (self.width_mm / 2.0 - half, self.width_mm / 2.0 + half)  # 73.45, 523.45

    @property
    def rack_rail_outboard_edge_x_mm(self) -> tuple[float, float]:
        """X of the outboard (bend) edges of the left/right rack rails."""
        size = self.rack_rail_size_mm
        li, ri = self.rack_rail_inboard_edge_x_mm
        return (li - size, ri + size)  # 22.65, 574.25

    @property
    def rack_rail_hole_x_from_bend_mm(self) -> float:
        """Distance from the outboard bend edge to the hole row (same both sides)."""
        return self.rack_hole_columns_x_mm[0] - self.rack_rail_outboard_edge_x_mm[0]  # 43.2376

    @property
    def rack_rail_beam_overlap_mm(self) -> float:
        """Length of each rack rail's hole leg that stands on / under a long beam."""
        return self.rail_short_mm - self.rack_rail_outboard_edge_x_mm[0]  # 15.45

    @property
    def rack_y0_mm(self) -> float:
        """Back of the rack bay = inner face of the back end frame."""
        return self.end_frame_depth_mm  # 76.2

    @property
    def rack_y1_mm(self) -> float:
        """Front of the rack bay = the PC's inner face (flush)."""
        return self.pc_y0_mm  # 837.76

    @property
    def rack_depth_mm(self) -> float:
        """Rack bay depth: back end frame inner face to the PC inner face."""
        return self.rack_y1_mm - self.rack_y0_mm  # 761.56 (30.0")

    # ------------------------------------------------- Torrent inside at top
    @property
    def pc_across_mm(self) -> float:
        """PC extent across the sidecar (X): 530 with feet, 514 footless."""
        return TORRENT_HEIGHT_MM if self.pc_feet_installed else TORRENT_FOOTLESS_ACROSS_MM

    @property
    def pc_case_origin_offset_mm(self) -> float:
        """Case-frame origin (case z = 0, the feet underside) offset from pc_x0."""
        return 0.0 if self.pc_feet_installed else TORRENT_GRILLE_BOTTOM_Z_MM  # 0 or 16.0

    @property
    def pc_x0_mm(self) -> float:
        """Left face of the seated Torrent (centred across the clear opening)."""
        return (self.width_mm - self.pc_across_mm) / 2.0  # 41.45

    @property
    def pc_x1_mm(self) -> float:
        return self.pc_x0_mm + self.pc_across_mm  # 555.45

    @property
    def pc_z_top_mm(self) -> float:
        """Top face of the PC: 1.5" below the top of the frame."""
        return self.height_mm - self.pc_top_below_top_mm  # 647.7

    @property
    def pc_z_bottom_mm(self) -> float:
        """Underside of the PC = top of the slide rail flanges."""
        return self.pc_z_top_mm - TORRENT_WIDTH_MM  # 405.7

    @property
    def pc_y1_mm(self) -> float:
        """Local Y of the PC's rear face: flush with the sidecar front face."""
        return self.length_mm if self.pc_rear_flush else self.length_mm - self.end_frame_depth_mm

    @property
    def pc_y0_mm(self) -> float:
        """Local Y of the PC's front face (faces the rack bay)."""
        return self.pc_y1_mm - TORRENT_DEPTH_MM  # 837.76

    @property
    def rack_to_pc_gap_mm(self) -> float:
        """Gap between the rack bay and the seated PC (flush = 0)."""
        return self.pc_y0_mm - self.rack_y1_mm

    @property
    def slide_rail_y0_mm(self) -> float:
        """Slide rails run from the PC's inner face to the front face."""
        return self.pc_y1_mm - self.slide_rail_len_mm  # 837.76

    @property
    def front_opening_clearance_x_mm(self) -> float:
        """Side clearance each side of the PC through the front opening."""
        return (self.inner_width_mm - self.pc_across_mm) / 2.0  # 3.35 footless

    # -------------------------------------------------------------- world frame
    @property
    def world_right_face_x_mm(self) -> float:
        """World X of the right face of the right plexi panel (toward the rig)."""
        return self.rig_swept_left_x_mm - self.rig_motion_clearance_mm  # -335.5

    @property
    def world_origin_mm(self) -> tuple[float, float, float]:
        """World position of the sidecar's local (0, 0, 0).

        The sidecar's right face sits ``rig_motion_clearance_mm`` left of the
        rig's swept envelope over its full actuator-feasible motion range; its
        front face is flush with the rig front uprights (Y 1530); it stands on
        the room floor (the RS ULTIMATE bottom layer, Z = -220).
        """
        x_left = self.world_right_face_x_mm - self.plexi_mm - self.width_mm  # -935.4
        y_back = self.rig_front_y_mm - self.length_mm  # 148.24
        return (x_left, y_back, self.rig_floor_z_mm)

    @property
    def static_clearance_to_platform_mm(self) -> float:
        """Rest gap from the sidecar right face to the static RS platform footprint."""
        return RIG_STATIC_PLATFORM_LEFT_X_MM - self.world_right_face_x_mm  # 75.5

    @property
    def static_clearance_to_chassis_mm(self) -> float:
        """Rest gap from the sidecar right face to the rig's left uprights."""
        return RIG_CHASSIS_LEFT_X_MM - self.world_right_face_x_mm  # 295.5


#: Default product: the sidecar as parked to the left of the rig.
SIDECAR = SidecarSpec()
