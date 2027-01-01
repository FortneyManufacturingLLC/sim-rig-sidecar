# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Every dimension the Sim-Rig-Sidecar depends on (concept v0.5).

The sidecar is built from **15-series 1530** T-slot extrusion (1.5" x 3.0" =
38.1 x 76.2 mm, raw silver), 3 mm clear plexiglass panels, **2" x 2" x 1/8"
aluminium angle** for the PC slide rails and the provisional server shelf
rails, a **1/8" laser-cut aluminium rear rack plate** and the Torrent TG
**with its feet removed**.  It parks to the left of the Fortney sim rig
(``sim-rig`` @ b6874ac) with its full eRacing-Lab RS ULTIMATE Gen 2 motion
setup.

**v0.5 (24" frame, mid uprights, rear rack plate + angle-stock shelves):**

* **24.0" wide frame** (609.6 mm, up from 23.5"): end-frame horizontals are
  now a standard 24.0" piece, so the whole 1530 cut list is just three
  lengths - 4 x 48.4" beams, 8 x 24.0" (4 end-frame horizontals + 4 corner
  verticals) and 2 x 21.0" mid uprights - and a standard 24" wide board can
  sit on top as a table top.  Clear opening between the uprights is
  **533.4 mm (21.0")**; the footless Torrent (514 mm across) passes with
  9.7 mm each side.
* **Two 21.0" (533.4 mm) mid uprights** sitting half way along the length
  (Y 652.78..728.98, centred on Y 690.88) in the left/right lanes
  (X 0..38.1 and 571.5..609.6), butted between the bottom long beams (top
  face Z 76.2) and top long beams (underside Z 609.6) - exactly 12U tall.
  Their inner faces (X 38.1 / 571.5) are the mid bolt station for the
  server shelf rails and the PC slide rails.
* **Rear laser-cut rack plates = two narrow left/right strips** (replaces
  the v0.4 angle rack rails): each a flat 1/8" (3.175 mm) aluminium strip
  **3-1/8" (79.375 mm) wide x 27.0" (685.8 mm) tall** (full frame height),
  bolted onto the back face of the rear end frame at local Y -3.175..0 - the
  left strip at X 0..79.375, the right at X 530.225..609.6.  No material
  across the top or bottom between them: the **clear opening between the
  strips is 450.85 mm (17.75")**, full height.  Each strip carries its EIA
  hole column: **36 square cage-nut holes** (9.5 mm, 1.2 mm corner radius,
  3 per U per column -> 72 total) at local X 72.2376 / 537.3624,
  Z 76.2..609.6 = 12U, plus **6 mounting holes** (O6.6) on the slot centres
  of the members behind it: 4 into the rear corner upright (X 19.05 / 590.55,
  Z 150 / 300 / 450 / 600) and 1 each into the bottom and top horizontals
  (Z 19.05 / 666.75).  Rack depth from the strip mounting face (Y -3.175) to
  the PC inner face (Y 837.76) is **840.94 mm (33.11")**; the frame bay
  behind the strips is 761.56 mm (30.0") deep.
* **Dirt-cheap angle-stock server shelf rails**: two 2" x 2" x 1/8"
  aluminium angle rails (same stock as the PC slide rails) run front-to-back
  and bolt to the **rear, mid and front** uprights (76.2 mm overlap at each).
  One provisional pair is modelled as a placeholder shelf with its top face
  at the bottom of U1 (Z 120.65 mm - the lowest full 2" angle shelf that
  clears the bottom end-frame horizontals); each rail is 54.4" (1381.76 mm)
  long, at X 38.1..88.9 and 520.7..571.5, giving 9.1 mm bearing under a
  450 mm-wide chassis on each side.  Add one pair per server at its U height.
* **PC slide rails** are now 28.7" (728.98 mm) long: they run from the rear
  face of the mid uprights (Y 652.78) to the front face (Y 1381.76), bolting
  to the mid uprights and the front end-frame verticals (76.2 mm overlap at
  each end).  The PC sits on the front 544 mm; the rear 185.1 mm projects
  into the rack bay at Z 354.9..405.7.
* **Torrent TG inside at the very top, pushed all the way forward, feet
  removed**: rear (I/O) face flush with the frame front face (Y = length),
  top face 1.5" below the top of the frame, left glass panel up, top-panel
  controls facing the rig; slides out the front.

Frames:

* **Sidecar frame** (local): X 0..width (0 = outer/left face, width = face
  toward the rig), Y 0 = back face of the 1530 frame (the rear rack plate
  sits at Y -3.175..0) .. length = front face (pedal end), Z 0 = floor.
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
#: Standard clear opening between the left/right 19-inch mounting rails; the
#: gap between the two rear rack plate strips must be at least this wide.
RACK_CLEAR_OPENING_MM = 450.0  # 17.72"

#: Z rows of the rear rack plate strips' mounting holes into the rear corner
#: uprights (4 per upright, on the slot centre line X = 19.05 / width - 19.05);
#: each strip also gets one hole at Z 19.05 (bottom horizontal) and
#: Z height - 19.05 (top horizontal) -> 6 mounting holes per strip.
RACK_PLATE_BOLT_Z_MM = (150.0, 300.0, 450.0, 600.0)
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

    # --- 1530 stock (14 pieces total) ----------------------------------------
    #: The four left/right beams: 97" cut in half minus 0.1" kerf = 48.4".
    long_rail_mm: float = 48.4 * IN  # 1229.36
    #: Depth of the front and back end frames (3.0" 1530 lying flat / on edge).
    end_frame_depth_mm: float = 3.0 * IN  # 76.2
    #: Outer width of the sidecar across X (24.0"): 533.4 mm (21.0") clear
    #: between the uprights; the footless Torrent (514 mm) passes with 9.7 mm
    #: each side and a standard 24" board works as a table top.
    width_mm: float = 24.0 * IN  # 609.6
    rail_short_mm: float = PROFILE_SHORT_MM  # the 1.5" side of the 1530
    rail_long_mm: float = PROFILE_LONG_MM  # the 3.0" side of the 1530

    # --- rear server rack: 12U between the existing beams --------------------
    rack_units: int = 12  # 12U between the bottom and top long beams
    rack_hole_columns_mm: float = EIA_HOLE_COLUMNS_MM  # 465.1248
    rack_clear_opening_mm: float = RACK_CLEAR_OPENING_MM  # 450.0 minimum clear opening

    # --- rear laser-cut rack plate strips (two narrow 1/8" aluminium strips) -
    #: Each strip is a few inches wide: X 0..strip width (left) and mirrored
    #: (right), full frame height, bolted onto the rear end frame, carrying
    #: its EIA hole column.  3-1/8" wide leaves 450.85 mm clear between them.
    rack_plate_width_mm: float = 3.125 * IN  # 79.375 strip width
    rack_plate_mm: float = 0.125 * IN  # 3.175 plate thickness
    rack_hole_mm: float = 9.5  # 0.375" square cage-nut holes
    rack_hole_corner_mm: float = 1.2
    rack_plate_bolt_hole_mm: float = 6.6
    rack_plate_corner_mm: float = 6.0

    # --- angle-stock server shelf rails (provisional shelf pair) ------------
    shelf_rail_size_mm: float = 2.0 * IN  # 50.8 legs (same 2" x 2" x 1/8" angle stock)
    shelf_rail_thickness_mm: float = 0.125 * IN  # 3.175
    shelf_rail_len_mm: float = 54.4 * IN  # 1381.76: full frame length, bolts rear + mid + front
    #: Shelf top face = bottom of U1 (76.2 + 44.45); the lowest full 2" angle
    #: shelf that clears the bottom end-frame horizontals (Z 0..38.1).
    shelf_rail_top_z_mm: float = 120.65

    # --- Torrent inside at the very top, pushed flush with the front --------
    #: Gap from the top of the frame down to the top face of the PC: 1.5".
    pc_top_below_top_mm: float = 1.5 * IN  # 38.1
    #: The PC rear (I/O) face is flush with the sidecar front face.
    pc_rear_flush: bool = True
    #: Feet removed: the 35 mm feet stick out sideways on the PC's left side
    #: and the front fascia hangs to 19 mm, so the PC is 514 mm across instead
    #: of 530 mm.
    pc_feet_installed: bool = False

    # --- aluminium angle slide rails (2" x 2" x 1/8") ------------------------
    slide_rail_size_mm: float = 2.0 * IN  # 50.8
    slide_rail_thickness_mm: float = 0.125 * IN  # 3.175
    #: 28.7" (728.98 mm): from the mid uprights' rear face to the front face.
    slide_rail_len_mm: float = 28.7 * IN  # 728.98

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
        if self.slide_rail_len_mm <= 0.0:
            raise ValueError("slide rail length must be positive")
        if self.rack_plate_mm <= 0.0 or self.rack_plate_width_mm <= 0.0:
            raise ValueError("rack plate thickness / strip width must be positive")
        if 2.0 * self.rack_plate_width_mm >= self.width_mm:
            raise ValueError("rack plate strips do not fit inside the frame width")
        hole_col = self.width_mm / 2.0 - self.rack_hole_columns_mm / 2.0
        if hole_col + self.rack_hole_mm / 2.0 + 1.5 > self.rack_plate_width_mm:
            raise ValueError("rack square holes do not fit inside the plate strip")
        if self.shelf_rail_thickness_mm <= 0.0 or self.shelf_rail_size_mm <= self.shelf_rail_thickness_mm:
            raise ValueError("shelf rail angle section is invalid")
        if self.shelf_rail_top_z_mm <= self.shelf_rail_size_mm:
            raise ValueError("shelf rail would reach below the frame floor")

    # ------------------------------------------------------- overall / derived
    @property
    def length_mm(self) -> float:
        """Overall frame length: 48.4" long beams + the two 3.0" end frames = 54.4"."""
        return self.long_rail_mm + 2.0 * self.end_frame_depth_mm  # 1381.76

    @property
    def inner_width_mm(self) -> float:
        """Clear width between the left and right corner / mid uprights."""
        return self.width_mm - 2.0 * self.rail_short_mm  # 533.4 (21.0")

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

    @property
    def mid_upright_len_mm(self) -> float:
        """Mid uprights butted between the bottom and top long beams: 21.0" (12U)."""
        return self.u_stack_mm  # 533.4

    @property
    def mid_upright_centre_y_mm(self) -> float:
        """Y centre of the mid uprights: half way along the sidecar."""
        return self.length_mm / 2.0  # 690.88

    @property
    def mid_upright_y_mm(self) -> tuple[float, float]:
        """Y extents of the mid uprights (1.5" wide x 3.0" deep, like the corners)."""
        half = self.rail_long_mm / 2.0
        return (self.mid_upright_centre_y_mm - half, self.mid_upright_centre_y_mm + half)  # 652.78..728.98

    # --------------------------------------------------------------- rack bay
    @property
    def rack_hole_columns_x_mm(self) -> tuple[float, float]:
        """X centres of the 19-inch EIA hole columns (left, right) on the plate."""
        half = self.rack_hole_columns_mm / 2.0
        return (self.width_mm / 2.0 - half, self.width_mm / 2.0 + half)  # 72.2376, 537.3624

    @property
    def rack_z0_mm(self) -> float:
        """Bottom of the rack space = top face of the bottom long beams."""
        return self.rail_long_mm  # 76.2

    @property
    def rack_z1_mm(self) -> float:
        """Top of the rack space = underside of the top long beams."""
        return self.height_mm - self.rail_long_mm  # 609.6

    @property
    def rack_hole_z_mm(self) -> list[float]:
        """Z centres of the 3 x 12U square cage-nut holes on the rear plate."""
        return [
            self.rack_z0_mm + u * EIA_U_MM + offset
            for u in range(self.rack_units)
            for offset in EIA_HOLE_OFFSETS_MM
        ]

    # ---- rear laser-cut rack plate strips ------------------------------------
    @property
    def rack_plate_strip_mm(self) -> tuple[float, float]:
        """Size of each strip (X width, Z height): a few inches wide, full frame height."""
        return (self.rack_plate_width_mm, self.height_mm)  # 79.375 x 685.8

    @property
    def rack_plate_opening_x_mm(self) -> tuple[float, float]:
        """X extents of the gap between the two strips (450.85 mm on the 24" frame)."""
        return (self.rack_plate_width_mm, self.width_mm - self.rack_plate_width_mm)  # 79.375, 530.225

    @property
    def rack_opening_width_mm(self) -> float:
        """Clear opening between the left and right rack plate strips."""
        return self.width_mm - 2.0 * self.rack_plate_width_mm  # 450.85 (17.75")

    @property
    def rack_plate_y_mm(self) -> tuple[float, float]:
        """Y extents of the strips: bolted onto the back face of the rear end frame."""
        return (-self.rack_plate_mm, 0.0)  # -3.175..0.0

    @property
    def rack_plate_bolt_z_per_strip_mm(self) -> tuple[float, ...]:
        """Z rows of the 6 mounting holes in each strip: 1 horizontal + 4 upright + 1 horizontal."""
        return (
            self.rail_short_mm / 2.0,  # bottom horizontal, its slot centre Z 19.05
            *RACK_PLATE_BOLT_Z_MM,  # four into the rear corner upright
            self.height_mm - self.rail_short_mm / 2.0,  # top horizontal, Z 666.75
        )

    @property
    def rack_plate_bolt_holes_xz_mm(self) -> list[tuple[float, float]]:
        """(X, Z) of the 12 strip mounting holes: 6 per strip into the rear end frame."""
        zs = self.rack_plate_bolt_z_per_strip_mm
        return [
            (x, z)
            for x in (self.rail_short_mm / 2.0, self.width_mm - self.rail_short_mm / 2.0)
            for z in zs
        ]

    # ---- rack bay / depth ----------------------------------------------------
    @property
    def rack_mounting_face_y_mm(self) -> float:
        """Y of the plate's rear (mounting) face: where server ears bolt on."""
        return -self.rack_plate_mm  # -3.175

    @property
    def rack_frame_inner_y_mm(self) -> float:
        """Y of the inner face of the back end frame (frame bay back wall)."""
        return self.end_frame_depth_mm  # 76.2

    @property
    def rack_y0_mm(self) -> float:
        """Rear face of the rack bay = the plate mounting face."""
        return self.rack_mounting_face_y_mm  # -3.175

    @property
    def rack_y1_mm(self) -> float:
        """Front of the rack bay = the PC's inner face (flush)."""
        return self.pc_y0_mm  # 837.76

    @property
    def rack_depth_mm(self) -> float:
        """Usable rack depth: plate mounting face to the PC inner face."""
        return self.rack_y1_mm - self.rack_y0_mm  # 840.935 (33.11")

    @property
    def rack_frame_depth_mm(self) -> float:
        """Clear depth behind the back end frame: 76.2..837.76 = 30.0"."""
        return self.pc_y0_mm - self.rack_frame_inner_y_mm  # 761.56

    # ---- angle-stock server shelf rails --------------------------------------
    @property
    def shelf_rail_y_mm(self) -> tuple[float, float]:
        """Shelf rail Y extents: plate inner face (0) to the frame front face."""
        return (0.0, self.shelf_rail_len_mm)  # 0..1381.76

    @property
    def shelf_rail_z_mm(self) -> tuple[float, float]:
        """Shelf rail Z extents: 50.8 mm angle hanging below the shelf top face."""
        return (self.shelf_rail_top_z_mm - self.shelf_rail_size_mm, self.shelf_rail_top_z_mm)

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
        return (self.width_mm - self.pc_across_mm) / 2.0  # 47.8

    @property
    def pc_x1_mm(self) -> float:
        return self.pc_x0_mm + self.pc_across_mm  # 561.8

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
        """Slide rails run from the mid uprights' rear face to the front face."""
        return self.pc_y1_mm - self.slide_rail_len_mm  # 652.78

    @property
    def front_opening_clearance_x_mm(self) -> float:
        """Side clearance each side of the PC through the front opening."""
        return (self.inner_width_mm - self.pc_across_mm) / 2.0  # 9.7 footless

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
        x_left = self.world_right_face_x_mm - self.plexi_mm - self.width_mm  # -948.1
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
