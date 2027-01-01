# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Every dimension the Sim-Rig-Sidecar depends on (concept v0.7).

The sidecar is built from **15-series 1530** T-slot extrusion (1.5" x 3.0" =
38.1 x 76.2 mm, raw silver), **1/4" (6.35 mm) clear plexiglass table top**
set into the top T-slot, **2" x 2" x 1/8" aluminium angle** for the provisional
server shelf rails, **two 1/4" 6061-T6 tapped rack plate strips**, a 1/2"
plywood PC base shelf and the Fractal Design Torrent TG **upright** (feet on).
It parks to the left of the Fortney sim rig (``sim-rig`` @ e2d9fb7) with its
full eRacing-Lab RS ULTIMATE Gen 2 motion setup (vendored from ``rs-ultimate``
@ 2b93f1d, source identical to 7986ca1; 53 mechanical solids, all 7 actuators
the same two-piece unit) at a 25 mm swept clearance at the default 752 x 1020
mm actuator spacing.

**v0.7 (22 in frame, 1/4" plexi top in the top slot, no side/front panels):**

* **Frame width 22.0" (558.8 mm)** - the standard rack stack: 1.5" left
  upright + 19.0" EIA rack envelope + 1.5" right upright = 22.0".  The clear
  opening between the uprights is **482.6 mm (19.0")**, exactly the 19"
  (482.6 mm) equipment front-panel width; the **clear rack opening** between
  the two rack plate strips stays **450.0 mm (17.72")**, with 465.1248 mm
  (18.312") EIA hole columns.  **14 extrusions**: 4 x 48.4" long beams +
  4 x 22.0" end-frame horizontals + 4 x 24.0" corner verticals + 2 x 21.0"
  mid uprights (half way along, Y 652.78..728.98, Z 76.2..609.6).
* **8U rear rack** (not 12U): rack space Z 76.2..431.8 (355.6 mm), leaving
  4U of open bay above it.  Carried by **two 1/4" (6.35 mm) 6061-T6 aluminium
  rack plate strips**, each 54.4 mm (2.14") wide x 685.8 mm (27.0") tall,
  bolted onto the back face of the rear end frame at Y -6.35..0 (left strip
  X 0..54.4, right strip X 504.4..558.8).  Each strip has its EIA column of
  **10-32 UNF tapped holes** (3 per U per column x 8U = 24 per strip, 48
  total; modelled at the 4.04 mm tap drill) at local X 46.8376 / 511.9624,
  Z 76.2..431.8, plus 6 O6.6 mounting holes on the 1530 slot centres
  (X 19.05 / 539.75, Z 19.05 / 150 / 300 / 450 / 600 / 666.75).  No cage
  nuts needed.  Rack depth from the strip mounting face (Y -6.35) to the
  PC's rear face (Y 761.56) is **767.91 mm (30.23")**.
* **1/4" clear plexiglass top panel set into the top T-slot**: a
  1/4" (6.35 mm) sheet **495.3 x 1242.06 mm** (19.5" x 48.9") whose edges
  engage **6.35 mm (1/4")** into the upper slot of the top long beams and the
  top end-frame horizontals.  The sheet's **mid-plane is 0.75" (19.05 mm)
  below the top of the frame** at Z 666.75 (the centre line of the top
  T-slot), so its top face is **0.625" (15.875 mm) below the frame top**
  (Z 669.925) and its underside is 0.875" (22.225 mm) below (Z 663.575) -
  44.675 mm above the upright PC top.  No side or lower front plexiglass
  panels are modelled in this revision.
* **Torrent TG upright at the front-right, feet on**: case width 242 mm
  across X, 530 mm tall on its feet, 544 mm deep.  Front grille faces +Y
  (the front / pedal end) so the intake has the open front; rear panel,
  exhaust and all cables face -Y straight into the rack bay.  Position:
  X 268.7..510.7 (10 mm clear of the right uprights), Y 761.56..1305.56
  (front face flush with the inner face of the front end frame, recessed
  76.2 mm from the front face), Z 88.9..618.9 (standing on a 1/2" plywood
  base shelf on the bottom long beams).  Its right glass side faces the open
  right side.  **28.8 mm clearance** under the top front horizontal (and
  44.7 mm under the plexi top); it slides out the open front through the
  482.6 x 609.6 mm opening.
* **PC base shelf**: 1/2" (12.7 mm) plywood, 558.8 mm wide under the whole
  bottom front bay (Y 761.56..1305.56) with a 482.6 mm tongue through the
  front opening to the front face (Y 1305.56..1381.76), Z 76.2..88.9.
* **Provisional angle-stock server shelf rails**: 2" x 2" x 1/8" aluminium
  angle, **728.98 mm (28.7") long**, Y 0..728.98 - from the strip inner face
  (0) to the mid uprights' front face (728.98) - bolted to the rear
  end-frame verticals and the mid uprights (76.2 mm overlap each), at
  X 38.1..88.9 and 469.9..520.7.  One provisional pair with its top face at
  Z 120.65 (bottom of U1); bearing is 34.5 mm per side under a 450 mm
  chassis.  Add one pair per server U.
* **Rig motion**: sidecar right face at X -353.0 = the rig's swept left
  reach (-328.0) minus **25 mm** (at the default 752 x 1020 mm actuator
  spacing; widening the viewer's spacing sliders moves the left actuators
  further out toward the sidecar).

Frames:

* **Sidecar frame** (local): X 0..width (0 = outer/left face, width = face
  toward the rig), Y 0 = back face of the 1530 frame (the rack plate strips
  sit at Y -6.35..0) .. length = front face (pedal end), Z 0 = floor.
* **World frame** = the ``sim-rig`` frame: X across (left negative), +Y
  toward the pedals, +Z up, origin at the rig's rear-left base-frame corner
  (room floor = bottom of the RS ULTIMATE platform, world Z = -300: the rig
  base frame is mounted at RS Z 300).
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
#: gap between the two rear rack plate strips is exactly this wide.
RACK_CLEAR_OPENING_MM = 450.0  # 17.72" (the standard ~17.75" rack opening)
#: Rack rail thread (tapped strips, no cage nuts).
RACK_THREAD = "10-32 UNF"
#: 10-32 UNF tap drill: #21 = 0.159" = 4.0386 mm (nominal major dia 4.826 mm).
RACK_TAPPED_HOLE_MM = 0.159 * IN  # 4.0386

#: Z rows of the rack plate strips' mounting holes into the rear corner
#: uprights (4 per upright, on the slot centre line X = 19.05 / width - 19.05);
#: each strip also gets one hole at Z 19.05 (bottom horizontal) and
#: Z height - 19.05 (top horizontal) -> 6 mounting holes per strip.
RACK_PLATE_BOLT_Z_MM = (150.0, 300.0, 450.0, 600.0)

#: Plywood (baltic birch / cabinet ply) density for planning.
PLYWOOD_DENSITY_G_CM3 = 0.68
#: PMMA (clear cast acrylic) density for planning.
PMMA_DENSITY_G_CM3 = 1.19

# ---------------------------------------------------------------------------
# Reference geometry measured from sim-rig @ e2d9fb777ad0b7d48613b3f35f4b7aa890b719f2
# (the live "Fortney Sim Rig" model with the RS ULTIMATE Gen 2 motion setup,
# vendored from rs-ultimate @ 2b93f1d / source identical to 7986ca1).
# ---------------------------------------------------------------------------
#: Bottom of the RS ULTIMATE bottom layer = the room floor (rig base frame at RS Z 300,
#: RS origin at sim-rig (290, 725, -300) = rs_ultimate.attach.TK_RACING_PRO_OFFSET_MM).
RIG_FLOOR_Z_MM = -300.0
#: Front uprights / rig front face at Y 1450 (the pedal end = the front of the rig).
RIG_FRONT_Y_MM = 1450.0
#: Static footprint of the RS ULTIMATE bottom layer, X -260..840, Y 30..1420.
RIG_STATIC_PLATFORM_LEFT_X_MM = -260.0
#: Leftmost chassis body at rest: left uprights X -40..0 (Z 0..1210).
RIG_CHASSIS_LEFT_X_MM = -40.0
#: Worst-case left reach of the whole rig over its actuator-feasible 6-DOF
#: range, within the sidecar's Y/Z window at the default 752 x 1020 mm spacing:
#: the left front vertical actuator cylinder assembly (RS two-piece body) at
#: full roll (-11.43 deg) + yaw (-11.45 deg) + sway (-3.53 mm) + surge
#: (-48.8 mm) reaches X = -327.97 mm.  Rounded conservatively to -328.0 mm.
#: Checked against the real rig geometry by ``motion.swept_envelope``.
RIG_SWEPT_LEFT_X_MM = -328.0
#: Left monitor arm beam bounding box (sim-rig @ e2d9fb7, 45 deg monitor array).
RIG_MONITOR_ARM_LEFT_X_MM = (-580.73, -142.32)
RIG_MONITOR_ARM_Y_MM = (392.91, 831.32)
RIG_MONITOR_ARM_Z_MM = (881.53, 961.53)
#: Left VESA plate.
RIG_LEFT_VESA_X_MM = (-358.49, -200.10)
RIG_LEFT_VESA_Y_MM = (512.19, 670.59)
RIG_LEFT_VESA_Z_MM = (811.53, 1031.53)
#: Left monitor pivot bolt.
RIG_MONITOR_PIVOT_X_MM = (-229.64, -217.64)
RIG_MONITOR_PIVOT_Y_MM = (744.0, 756.0)
RIG_MONITOR_PIVOT_Z_MM = (831.53, 927.53)
#: Monitor shell underside / top (LG 27GP83B-B array).
RIG_MONITOR_SHELL_Z_MM = (739.13, 1103.93)

#: Torrent TG (the reference model from fractal-torrent @ 39f40fe) envelope.
TORRENT_WIDTH_MM = 242.0  # case width -> across the sidecar X when upright
TORRENT_HEIGHT_MM = 530.0  # case height incl. 35 mm feet -> vertical Z when upright
TORRENT_DEPTH_MM = 544.0  # case depth incl. 19 mm front grille -> along the sidecar Y
TORRENT_FEET_HEIGHT_MM = 35.0  # feet underside (z 0) to body bottom (z 35)


@dataclass(frozen=True)
class SidecarSpec:
    """Dimensions and placement of the Sim-Rig-Sidecar (mm unless noted)."""

    # --- 1530 stock (14 pieces total) ----------------------------------------
    #: The four left/right beams: 97" cut in half minus 0.1" kerf = 48.4".
    long_rail_mm: float = 48.4 * IN  # 1229.36
    #: Depth of the front and back end frames (3.0" 1530 lying flat / on edge).
    end_frame_depth_mm: float = 3.0 * IN  # 76.2
    #: Outer width across X (22.0"): 1.5" upright + 19.0" EIA rack envelope
    #: + 1.5" upright -> 558.8 mm; inner opening 482.6 mm (19.0").
    width_mm: float = 22.0 * IN  # 558.8
    #: Overall height (27.0"), set by the upright PC + opening clearance;
    #: independent of the 8U rack height.
    height_mm: float = 27.0 * IN  # 685.8
    rail_short_mm: float = PROFILE_SHORT_MM  # the 1.5" side of the 1530
    rail_long_mm: float = PROFILE_LONG_MM  # the 3.0" side of the 1530

    # --- rear server rack: 8U between the existing beams ---------------------
    rack_units: int = 8  # 8U rack space, Z 76.2..431.8 (4U of open bay above it)
    rack_hole_columns_mm: float = EIA_HOLE_COLUMNS_MM  # 465.1248
    rack_clear_opening_mm: float = RACK_CLEAR_OPENING_MM  # 450.0 between the strips

    # --- rear rack plate strips: 1/4" 6061-T6, tapped 10-32 UNF --------------
    rack_plate_mm: float = 0.25 * IN  # 6.35 plate thickness
    rack_plate_bolt_hole_mm: float = 6.6
    rack_plate_corner_mm: float = 6.0

    # --- angle-stock server shelf rails (provisional shelf pair) ------------
    shelf_rail_size_mm: float = 2.0 * IN  # 50.8 legs
    shelf_rail_thickness_mm: float = 0.125 * IN  # 3.175
    #: 28.7" (728.98 mm): strip inner face (Y 0) to the mid uprights' front face.
    shelf_rail_len_mm: float = 28.7 * IN  # 728.98
    #: Shelf top face = bottom of U1 (76.2 + 44.45); the lowest full 2" angle
    #: shelf that clears the bottom end-frame horizontals (Z 0..38.1).
    shelf_rail_top_z_mm: float = 120.65

    # --- Torrent upright at the front-right, feet on --------------------------
    #: Gap between the PC's right face and the right uprights' inner face.
    pc_right_inset_mm: float = 10.0
    #: PC base shelf: 1/2" plywood deck on the bottom long beams.
    pc_base_mm: float = 0.5 * IN  # 12.7

    # --- 1/4" clear plexiglass top panel set into the top T-slot --------------
    #: Sheet thickness: 1/4" (6.35 mm) clears the ~7.6 mm slot mouth.
    top_panel_mm: float = 0.25 * IN  # 6.35
    #: Sheet mid-plane below the top of the frame = 0.75" (the top T-slot centre).
    top_panel_centre_below_top_mm: float = 0.75 * IN  # 19.05 -> Z 666.75
    #: Edge engagement into the upper slot of the top beams / end horizontals.
    top_panel_engagement_mm: float = 0.25 * IN  # 6.35 (slot floor is 11 mm deep)

    # --- placement beside the rig (world = sim-rig frame) -------------------
    #: Worst-case left reach of the rig over its full motion range (constants above).
    rig_swept_left_x_mm: float = RIG_SWEPT_LEFT_X_MM
    #: Design clearance between the sidecar's right face and the swept rig envelope.
    rig_motion_clearance_mm: float = 25.0
    rig_front_y_mm: float = RIG_FRONT_Y_MM
    rig_floor_z_mm: float = RIG_FLOOR_Z_MM

    # ------------------------------------------------------------------ checks
    def validate(self) -> None:
        if self.long_rail_mm <= 0.0 or self.end_frame_depth_mm <= 0.0:
            raise ValueError("long rails and end frames must have positive size")
        if self.width_mm <= 2.0 * self.rail_short_mm:
            raise ValueError("sidecar width must exceed two 1530 rail widths")
        if self.height_mm <= 2.0 * self.rail_long_mm:
            raise ValueError("sidecar height must exceed the bottom + top beam heights")
        if self.rack_units < 1:
            raise ValueError("rack needs at least 1U")
        if self.rack_z1_mm > self.height_mm - self.rail_long_mm + 1e-9:
            raise ValueError("rack does not fit between the long beams")
        if self.rig_motion_clearance_mm < 0.0:
            raise ValueError("motion clearance must be non-negative")
        if self.pc_base_mm <= 0.0:
            raise ValueError("PC base shelf thickness must be positive")
        if self.top_panel_mm <= 0.0 or self.top_panel_engagement_mm <= 0.0:
            raise ValueError("top panel thickness and slot engagement must be positive")
        if self.top_panel_centre_below_top_mm - self.top_panel_mm / 2.0 <= 0.0:
            raise ValueError("top panel would break out of the top of the frame")
        if self.top_panel_centre_below_top_mm + self.top_panel_mm / 2.0 > self.rail_long_mm:
            raise ValueError("top panel is below the top beam zone")
        if self.top_panel_engagement_mm > 11.0:  # simplified 1530 slot total depth
            raise ValueError("top panel engagement exceeds the 1530 slot depth (11 mm)")
        if self.pc_right_inset_mm < 0.0:
            raise ValueError("PC right inset must be non-negative")
        if self.rack_plate_mm <= 0.0:
            raise ValueError("rack plate thickness must be positive")
        if self.rack_strip_width_mm <= 0.0:
            raise ValueError("rack plate strips do not fit inside the frame width")
        hole_col = self.rack_hole_columns_x_mm[0]
        if (
            hole_col - RACK_TAPPED_HOLE_MM / 2.0 - 1.5 < 0.0
            or hole_col + RACK_TAPPED_HOLE_MM / 2.0 + 1.5 > self.rack_strip_width_mm
        ):
            raise ValueError("rack tapped holes do not fit inside the plate strip")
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
        return self.width_mm - 2.0 * self.rail_short_mm  # 482.6 (19.0")

    @property
    def end_vertical_len_mm(self) -> float:
        """Corner verticals butted between the end-frame horizontals: 24.0"."""
        return self.height_mm - 2.0 * self.rail_short_mm  # 609.6

    @property
    def mid_upright_len_mm(self) -> float:
        """Mid uprights butted between the bottom and top long beams: 21.0" (12U)."""
        return self.height_mm - 2.0 * self.rail_long_mm  # 533.4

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
        """X centres of the 19-inch EIA hole columns (left, right) on the strips."""
        half = self.rack_hole_columns_mm / 2.0
        return (self.width_mm / 2.0 - half, self.width_mm / 2.0 + half)  # 46.8376, 511.9624

    @property
    def rack_z0_mm(self) -> float:
        """Bottom of the rack space = top face of the bottom long beams."""
        return self.rail_long_mm  # 76.2

    @property
    def rack_z1_mm(self) -> float:
        """Top of the rack space = Z0 + 8U (not the top beams; 4U stays open above)."""
        return self.rack_z0_mm + self.rack_units * EIA_U_MM  # 431.8

    @property
    def rack_hole_z_mm(self) -> list[float]:
        """Z centres of the 3 holes per U per column (8U -> 24 per strip)."""
        return [
            self.rack_z0_mm + u * EIA_U_MM + offset
            for u in range(self.rack_units)
            for offset in EIA_HOLE_OFFSETS_MM
        ]

    # ---- rear rack plate strips (two narrow 1/4" 6061-T6 tapped strips) -----
    @property
    def rack_strip_width_mm(self) -> float:
        """Width of each strip so the gap between them is exactly 450.0 mm."""
        return (self.width_mm - self.rack_clear_opening_mm) / 2.0  # 54.4

    @property
    def rack_plate_strip_mm(self) -> tuple[float, float]:
        """Size of each strip (X width, Z height): full frame height."""
        return (self.rack_strip_width_mm, self.height_mm)  # 54.4 x 685.8

    @property
    def rack_plate_opening_x_mm(self) -> tuple[float, float]:
        """X extents of the clear opening between the two strips."""
        return (self.rack_strip_width_mm, self.width_mm - self.rack_strip_width_mm)  # 54.4, 504.4

    @property
    def rack_opening_width_mm(self) -> float:
        """Clear opening between the left and right rack plate strips (450.0 mm)."""
        return self.width_mm - 2.0 * self.rack_strip_width_mm

    @property
    def rack_plate_y_mm(self) -> tuple[float, float]:
        """Y extents of the strips: bolted onto the back face of the rear end frame."""
        return (-self.rack_plate_mm, 0.0)  # -6.35..0.0

    @property
    def rack_plate_bolt_z_per_strip_mm(self) -> tuple[float, ...]:
        """Z rows of the 6 mounting holes per strip: 1 horizontal + 4 upright + 1 horizontal."""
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

    # ---- upright Torrent at the front-right ----------------------------------
    @property
    def pc_x1_mm(self) -> float:
        """Right face of the upright Torrent (10 mm clear of the right uprights)."""
        return self.width_mm - self.rail_short_mm - self.pc_right_inset_mm  # 510.7

    @property
    def pc_x0_mm(self) -> float:
        """Left face of the upright Torrent."""
        return self.pc_x1_mm - TORRENT_WIDTH_MM  # 268.7

    @property
    def pc_x_left_clear_mm(self) -> float:
        """Clear gap between the PC's left face and the left uprights."""
        return self.pc_x0_mm - self.rail_short_mm  # 230.6

    @property
    def pc_front_y_mm(self) -> float:
        """Y of the case front grille: flush with the inner face of the front end frame."""
        return self.length_mm - self.end_frame_depth_mm  # 1305.56

    @property
    def pc_y0_mm(self) -> float:
        """Min Y of the PC = its rear panel / cables / exhaust, facing the rack bay."""
        return self.pc_front_y_mm - TORRENT_DEPTH_MM  # 761.56

    @property
    def pc_y1_mm(self) -> float:
        """Max Y of the PC = the case front grille."""
        return self.pc_front_y_mm  # 1305.56

    @property
    def pc_base_z0_mm(self) -> float:
        """Underside of the PC base shelf = top face of the bottom long beams."""
        return self.rack_z0_mm  # 76.2

    @property
    def pc_z_bottom_mm(self) -> float:
        """PC feet underside = top face of the 1/2" plywood base shelf."""
        return self.pc_base_z0_mm + self.pc_base_mm  # 88.9

    @property
    def pc_z_top_mm(self) -> float:
        """Top lid of the upright PC (feet on, 530 mm tall)."""
        return self.pc_z_bottom_mm + TORRENT_HEIGHT_MM  # 618.9

    @property
    def pc_top_clearance_mm(self) -> float:
        """Clearance above the PC top to the underside of the front top horizontal."""
        return (self.height_mm - self.rail_short_mm) - self.pc_z_top_mm  # 28.8

    @property
    def pc_base_y_mm(self) -> tuple[float, float]:
        """Y extent of the full-width part of the PC base shelf (under the PC)."""
        return (self.pc_y0_mm, self.pc_y1_mm)  # 761.56..1305.56

    # ---- 1/4" plexiglass top panel set into the top T-slot -------------------
    @property
    def top_panel_z_center_mm(self) -> float:
        """Sheet mid-plane: 0.75" (19.05 mm) below the top of the frame = Z 666.75."""
        return self.height_mm - self.top_panel_centre_below_top_mm  # 666.75

    @property
    def top_panel_z_mm(self) -> tuple[float, float]:
        """Z extents of the 1/4" sheet: 663.575..669.925 (top face 0.625" below top)."""
        zc = self.top_panel_z_center_mm
        half = self.top_panel_mm / 2.0
        return (zc - half, zc + half)  # 663.575, 669.925

    @property
    def top_panel_top_below_frame_top_mm(self) -> float:
        """Top face of the sheet below the top of the frame: 0.625" (15.875 mm)."""
        return self.height_mm - self.top_panel_z_mm[1]  # 15.875

    @property
    def top_panel_inner_x_mm(self) -> tuple[float, float]:
        """X faces of the top long beams' inner faces (where the slots open)."""
        return (self.rail_short_mm, self.width_mm - self.rail_short_mm)  # 38.1, 520.7

    @property
    def top_panel_inner_y_mm(self) -> tuple[float, float]:
        """Y faces of the end-frame top horizontals' inner faces (where the slots open)."""
        return (self.end_frame_depth_mm, self.length_mm - self.end_frame_depth_mm)  # 76.2, 1305.56

    @property
    def top_panel_x_mm(self) -> tuple[float, float]:
        """X extents of the sheet: inner faces + 6.35 mm engagement each side."""
        x0, x1 = self.top_panel_inner_x_mm
        e = self.top_panel_engagement_mm
        return (x0 - e, x1 + e)  # 31.75, 527.05

    @property
    def top_panel_y_mm(self) -> tuple[float, float]:
        """Y extents of the sheet: inner faces + 6.35 mm engagement each side."""
        y0, y1 = self.top_panel_inner_y_mm
        e = self.top_panel_engagement_mm
        return (y0 - e, y1 + e)  # 69.85, 1311.91

    @property
    def top_panel_outer_mm(self) -> tuple[float, float]:
        """Plan size of the sheet: (X size, Y size) = 495.3 x 1242.06 mm (19.5" x 48.9")."""
        x0, x1 = self.top_panel_x_mm
        y0, y1 = self.top_panel_y_mm
        return (x1 - x0, y1 - y0)  # 495.3, 1242.06

    @property
    def top_panel_to_pc_mm(self) -> float:
        """Clearance from the PC top lid to the underside of the top panel (44.675 mm)."""
        return self.top_panel_z_mm[0] - self.pc_z_top_mm  # 44.675

    # ---- rack bay / depth ----------------------------------------------------
    @property
    def rack_mounting_face_y_mm(self) -> float:
        """Y of the strip's rear (mounting) face: where server ears bolt on."""
        return -self.rack_plate_mm  # -6.35

    @property
    def rack_frame_inner_y_mm(self) -> float:
        """Y of the inner face of the back end frame (frame bay back wall)."""
        return self.end_frame_depth_mm  # 76.2

    @property
    def rack_y0_mm(self) -> float:
        """Rear face of the rack bay = the strip mounting face."""
        return self.rack_mounting_face_y_mm  # -6.35

    @property
    def rack_y1_mm(self) -> float:
        """Front of the rack bay = the PC's rear face (flush)."""
        return self.pc_y0_mm  # 761.56

    @property
    def rack_depth_mm(self) -> float:
        """Usable rack depth: strip mounting face to the PC rear face."""
        return self.rack_y1_mm - self.rack_y0_mm  # 767.91 (30.23")

    @property
    def rack_frame_depth_mm(self) -> float:
        """Clear depth behind the back end frame: 76.2..761.56 = 685.36 mm (26.98")."""
        return self.pc_y0_mm - self.rack_frame_inner_y_mm  # 685.36

    # ---- angle-stock server shelf rails --------------------------------------
    @property
    def shelf_rail_y_mm(self) -> tuple[float, float]:
        """Shelf rail Y extents: strip inner face (0) to the mid uprights' front face."""
        return (0.0, self.shelf_rail_len_mm)  # 0..728.98

    @property
    def shelf_rail_z_mm(self) -> tuple[float, float]:
        """Shelf rail Z extents: 50.8 mm angle hanging below the shelf top face."""
        return (self.shelf_rail_top_z_mm - self.shelf_rail_size_mm, self.shelf_rail_top_z_mm)

    # -------------------------------------------------------------- world frame
    @property
    def world_right_face_x_mm(self) -> float:
        """World X of the sidecar's right face (frame outer face, toward the rig)."""
        return self.rig_swept_left_x_mm - self.rig_motion_clearance_mm  # -353.0

    @property
    def world_origin_mm(self) -> tuple[float, float, float]:
        """World position of the sidecar's local (0, 0, 0).

        The sidecar's right face sits ``rig_motion_clearance_mm`` left of the
        rig's swept envelope over its full actuator-feasible motion range at
        the default actuator spacing; its front face is flush with the rig
        front uprights (Y 1450); it stands on the room floor (the RS ULTIMATE
        bottom layer, Z = -300).
        """
        x_left = self.world_right_face_x_mm - self.width_mm  # -911.8
        y_back = self.rig_front_y_mm - self.length_mm  # 68.24
        return (x_left, y_back, self.rig_floor_z_mm)

    @property
    def static_clearance_to_platform_mm(self) -> float:
        """Rest gap from the sidecar right face to the static RS platform footprint."""
        return RIG_STATIC_PLATFORM_LEFT_X_MM - self.world_right_face_x_mm  # 93.0

    @property
    def static_clearance_to_chassis_mm(self) -> float:
        """Rest gap from the sidecar right face to the rig's left uprights."""
        return RIG_CHASSIS_LEFT_X_MM - self.world_right_face_x_mm  # 313.0


#: Default product: the sidecar as parked to the left of the rig.
SIDECAR = SidecarSpec()
