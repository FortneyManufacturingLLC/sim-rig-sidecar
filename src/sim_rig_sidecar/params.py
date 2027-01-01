# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Every dimension the Sim-Rig-Sidecar depends on (concept v0.2).

The sidecar is built from **15-series 1530** T-slot extrusion (1.5" x 3.0" =
38.1 x 76.2 mm, raw silver), 3 mm clear plexiglass panels and two 2" x 2" x
1/8" aluminium angle slide rails. It parks to the left of the Fortney sim rig
(``sim-rig`` @ a689f7a).

**v0.2 frame (the "nice 1.5 inch bezel" layout):**

* Front end frame and back end frame - each a picture-frame rectangle of
  1530s: top and bottom horizontals (1.5" tall, 3.0" deep, full width) with
  the corner **verticals butted between them** (1.5" wide, 3.0" deep).
  Looking from the front/back you see a clean **1.5" bezel all the way
  around**.
* Four **48.4" left/right beams** (1.5" wide x 3.0" tall) butted **between
  the front and back end frames**, at the very top and very bottom corners.
  Overall length = 48.4" + 2 x 3.0" = **54.4" (1381.76 mm)**.
* **12U 19-inch server rack** inside the rear bay: 4 posts at the EIA hole
  columns between flat bottom rails (between the bottom long rails) and flat
  full-width top rails (under the top long rails).
* **Torrent TG inside the enclosure at the very top**: its top face is 1.5"
  below the top of the frame, its rear (I/O) faces the **front** (the pedal
  end of the rig) so it **slides out the front**, its top-panel controls face
  the rig (+X), and it lies with the glass side panel up.
* Two 2" x 2" x 1/8" **aluminium angle slide rails** bolted to the inner
  faces of the front end-frame verticals carry the PC inside the frame.

Frames:

* **Sidecar frame** (local): X 0..width across the sidecar (0 = outer / left
  face, width = face toward the rig), Y 0..length from the **back face to the
  front face (toward the pedals)**, Z 0 on the floor.
* **World frame** = the ``sim-rig`` frame: X across the rig (left negative),
  **+Y toward the pedals (front)**, +Z up, origin at the rig's rear-left floor
  corner. :meth:`SidecarSpec.world_origin_mm` places the sidecar there.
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

# ---------------------------------------------------------------------------
# Reference geometry measured from sim-rig @ a689f7af4d9314f2658df5bb32a210ffe03ab1f9
# (the live "Fortney Sim Rig" model).
# ---------------------------------------------------------------------------
#: Leftmost rig body below 1 m height: plexi-vertical-left-outer X -43..-40, Z 0..760.
RIG_LEFT_FLOOR_X_MM = -43.0
#: Front uprights Y 1450..1530 (the pedal end = the front of the rig).
RIG_FRONT_Y_MM = 1530.0
#: Left monitor arm beam bounding box.
RIG_MONITOR_ARM_LEFT_X_MM = (-624.7, -388.7)
RIG_MONITOR_ARM_Y_MM = (447.4, 1006.1)
RIG_MONITOR_ARM_Z_MM = (1020.0, 1100.0)
#: Left VESA plate (lower, but behind the sidecar front region in Y).
RIG_LEFT_VESA_X_MM = (-523.8, -444.8)
RIG_LEFT_VESA_Y_MM = (619.9, 828.0)
RIG_LEFT_VESA_Z_MM = (950.0, 1170.0)
#: Left monitor pivot bolt.
RIG_MONITOR_PIVOT_X_MM = (-446.0, -434.0)
RIG_MONITOR_PIVOT_Y_MM = (904.0, 916.0)
RIG_MONITOR_PIVOT_Z_MM = (970.0, 1066.0)

#: Torrent TG (the reference model from fractal-torrent @ 39f40fe) envelope.
TORRENT_WIDTH_MM = 242.0  # case width -> thickness lying on its side (vertical, Z)
TORRENT_HEIGHT_MM = 530.0  # case height -> across the sidecar (X)
TORRENT_DEPTH_MM = 544.0  # case depth -> along the sidecar (Y)


@dataclass(frozen=True)
class SidecarSpec:
    """Dimensions and placement of the Sim-Rig-Sidecar (mm unless noted)."""

    # --- 1530 stock ---------------------------------------------------------
    #: The four left/right beams: 97" cut in half minus 0.1" kerf = 48.4".
    long_rail_mm: float = 48.4 * IN  # 1229.36
    #: Depth of the front and back end frames (3.0" 1530 lying flat / on edge).
    end_frame_depth_mm: float = 3.0 * IN  # 76.2
    #: Outer width of the sidecar across X (26.0").
    width_mm: float = 26.0 * IN  # 660.4
    rail_short_mm: float = PROFILE_SHORT_MM  # the 1.5" side of the 1530
    rail_long_mm: float = PROFILE_LONG_MM  # the 3.0" side of the 1530

    # --- rear server rack (4-post, 19", EIA-310 hole columns) --------------
    rack_units: int = 12  # 12U of vertical space between the flat rack rails
    rack_depth_mm: float = 24.0 * IN  # 609.6 mm overall depth of the rack bay
    rack_rail_mm: float = 1.5 * IN  # flat top / bottom rack rails are 1.5" tall
    rack_hole_columns_mm: float = EIA_HOLE_COLUMNS_MM  # 465.1248 mm

    # --- Torrent inside at the very top --------------------------------------
    #: Gap from the top of the frame down to the top face of the PC: 1.5".
    pc_top_below_top_mm: float = 1.5 * IN  # 38.1
    #: PC rear (I/O) face recess from the sidecar front face: flush with the
    #: inner face of the front end frame (3.0").
    pc_rear_inset_mm: float = 3.0 * IN  # 76.2
    # --- aluminium angle slide rails (2" x 2" x 1/8") ------------------------
    slide_rail_size_mm: float = 2.0 * IN  # 50.8
    slide_rail_thickness_mm: float = 0.125 * IN  # 3.175
    slide_rail_len_mm: float = 620.0
    slide_rail_y0_mm: float = 740.0  # local Y of the rail's rear end

    # --- plexiglass panels ----------------------------------------------------
    plexi_mm: float = 3.0
    plexi_side_inset_y_mm: float = 20.0
    plexi_side_z_mm: tuple[float, float] = (30.0, 660.0)
    plexi_side_hole_columns_y_mm: tuple[float, ...] = (150.0, 500.0, 850.0, 1200.0)
    plexi_hole_diameter_mm: float = 6.6
    plexi_front_z_mm: tuple[float, float] = (40.0, 395.0)
    plexi_front_hole_rows_z_mm: tuple[float, ...] = (110.0, 330.0)

    # --- placement beside the rig (world = sim-rig frame) -------------------
    gap_to_rig_mm: float = 25.0
    rig_left_floor_x_mm: float = RIG_LEFT_FLOOR_X_MM
    rig_front_y_mm: float = RIG_FRONT_Y_MM

    # ------------------------------------------------------------------ checks
    def validate(self) -> None:
        if self.long_rail_mm <= 0.0 or self.end_frame_depth_mm <= 0.0:
            raise ValueError("long rails and end frames must have positive size")
        if self.width_mm <= 2.0 * self.rail_short_mm:
            raise ValueError("sidecar width must exceed two 1530 rail widths")
        if self.rack_units < 1 or self.rack_depth_mm < 2.0 * self.rail_long_mm:
            raise ValueError("rack needs at least 1U and room for front and rear posts")
        if self.plexi_mm <= 0.0 or self.gap_to_rig_mm < 0.0:
            raise ValueError("plexi thickness must be positive and the rig gap non-negative")
        if self.pc_top_below_top_mm <= 0.0 or self.pc_rear_inset_mm < 0.0:
            raise ValueError("PC top clearance must be positive")
        if self.slide_rail_thickness_mm <= 0.0 or self.slide_rail_size_mm <= self.slide_rail_thickness_mm:
            raise ValueError("slide rail angle section is invalid")

    # ------------------------------------------------------- overall / derived
    @property
    def length_mm(self) -> float:
        """Overall length: 48.4" long rails + the two 3.0" end frames = 54.4"."""
        return self.long_rail_mm + 2.0 * self.end_frame_depth_mm  # 1381.76

    @property
    def inner_width_mm(self) -> float:
        """Clear width between the left and right corner members."""
        return self.width_mm - 2.0 * self.rail_short_mm  # 584.2

    @property
    def u_stack_mm(self) -> float:
        """Height of the rack U space = length of the four rack posts."""
        return self.rack_units * EIA_U_MM  # 533.4

    @property
    def z_rack_bottom_top_mm(self) -> float:
        """Top of the flat bottom rack rails = bottom of the rack posts."""
        return self.rack_rail_mm  # 38.1

    @property
    def z_rack_top_bottom_mm(self) -> float:
        """Underside of the flat top rack rails = top of the rack posts."""
        return self.z_rack_bottom_top_mm + self.u_stack_mm  # 571.5

    @property
    def z_rack_top_top_mm(self) -> float:
        """Top of the flat top rack rails = underside of the top long rails."""
        return self.z_rack_top_bottom_mm + self.rack_rail_mm  # 609.6

    @property
    def height_mm(self) -> float:
        """Overall frame height: rack top + the 3.0" top long rails = 27.0"."""
        return self.z_rack_top_top_mm + self.rail_long_mm  # 685.8

    @property
    def end_vertical_len_mm(self) -> float:
        """Corner verticals butted between the end-frame horizontals: 24.0"."""
        return self.height_mm - 2.0 * self.rail_short_mm  # 609.6

    # --------------------------------------------------------------- rack bay
    @property
    def rack_post_centres_x_mm(self) -> tuple[float, float]:
        """X centres of the 19-inch mounting hole columns (left, right)."""
        half = self.rack_hole_columns_mm / 2.0
        return (self.width_mm / 2.0 - half, self.width_mm / 2.0 + half)

    @property
    def rack_y0_mm(self) -> float:
        """Rear face of the rack bay = inner face of the back end frame."""
        return self.end_frame_depth_mm  # 76.2

    @property
    def rack_y1_mm(self) -> float:
        """Front of the rack bay."""
        return self.end_frame_depth_mm + self.rack_depth_mm  # 685.8

    # ------------------------------------------------- Torrent inside at top
    @property
    def pc_x0_mm(self) -> float:
        """Left face of the seated Torrent (centred on the width)."""
        return (self.width_mm - TORRENT_HEIGHT_MM) / 2.0  # 65.2

    @property
    def pc_x1_mm(self) -> float:
        return self.pc_x0_mm + TORRENT_HEIGHT_MM  # 595.2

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
        """Local Y of the PC's rear face (faces the front / pedal end)."""
        return self.length_mm - self.pc_rear_inset_mm  # 1305.56

    @property
    def pc_y0_mm(self) -> float:
        """Local Y of the PC's front face (faces the rack bay)."""
        return self.pc_y1_mm - TORRENT_DEPTH_MM  # 761.56

    @property
    def rack_to_pc_gap_mm(self) -> float:
        """Gap between the front of the rack bay and the seated PC."""
        return self.pc_y0_mm - self.rack_y1_mm  # 75.76

    @property
    def front_opening_clearance_x_mm(self) -> float:
        """Side clearance each side of the PC through the front opening."""
        return (self.inner_width_mm - TORRENT_HEIGHT_MM) / 2.0  # 27.1

    # -------------------------------------------------------------- world frame
    @property
    def world_origin_mm(self) -> tuple[float, float, float]:
        """World position of the sidecar's local (0, 0, 0).

        The right face of the right plexi panel sits ``gap_to_rig_mm`` from
        the rig's leftmost low-level body; the sidecar front face is flush
        with the rig front uprights (Y 1530).
        """
        x_left = self.rig_left_floor_x_mm - self.gap_to_rig_mm - self.plexi_mm - self.width_mm
        y_back = self.rig_front_y_mm - self.length_mm
        return (x_left, y_back, 0.0)


#: Default product: the sidecar as parked to the left of the rig.
SIDECAR = SidecarSpec()
