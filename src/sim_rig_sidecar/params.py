# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Every dimension the Sim-Rig-Sidecar depends on.

The sidecar is built from **15-series 1530** T-slot extrusion (1.5" x 3.0" =
38.1 x 76.2 mm, raw silver) plus 3 mm clear plexiglass panels. It parks to the
left of the Fortney sim rig (``sim-rig`` @ a689f7a) and carries:

* a **12U, 19-inch, 24-inch-deep server rack** at the rear (the flat top and
  bottom rack rails are 1.5" tall; the four posts are 1.5" wide looking from
  the back), and
* the **Fractal Design Torrent TG** lying on its side on the very top at the
  front, glass side panel up, top-panel controls facing the rig, rear of the
  case at the rear of the sidecar so it can slide out the back.

Two coordinate frames are used:

* **Sidecar frame** (local): X 0..width across the sidecar (0 = outer / left
  face, width = face toward the rig), Y 0..length from the rear face to the
  front face (toward the pedals), Z 0 on the floor.
* **World frame** = the ``sim-rig`` frame: X across the rig (left = negative,
  right = positive), **+Y toward the pedals**, +Z up, origin at the rig's
  rear-left floor corner. :meth:`SidecarSpec.world_origin_mm` places the
  sidecar in that frame.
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
# (the live "Fortney Sim Rig" model). Kept as data so the sidecar can be placed
# and checked without rebuilding the rig; tests re-measure them against the
# real sim_rig package.
# ---------------------------------------------------------------------------
#: Leftmost rig body below 1 m height: plexi-vertical-left-outer X -43..-40, Z 0..760.
RIG_LEFT_FLOOR_X_MM = -43.0
#: Front uprights Y 1450..1530 (the pedal end of the rig).
RIG_FRONT_Y_MM = 1530.0
#: Left monitor arm beam bounding box (above the Torrent's rear end).
RIG_MONITOR_ARM_LEFT_X_MM = (-624.7, -388.7)
RIG_MONITOR_ARM_Y_MM = (447.4, 1006.1)
RIG_MONITOR_ARM_Z_MM = (1020.0, 1100.0)
#: Left VESA plate (hangs lower, 950 mm, but 128 mm behind the Torrent rear face).
RIG_LEFT_VESA_X_MM = (-523.8, -444.8)
RIG_LEFT_VESA_Y_MM = (619.9, 828.0)
RIG_LEFT_VESA_Z_MM = (950.0, 1170.0)
#: Left monitor pivot bolt (40 mm behind the Torrent rear face).
RIG_MONITOR_PIVOT_X_MM = (-446.0, -434.0)
RIG_MONITOR_PIVOT_Y_MM = (904.0, 916.0)
RIG_MONITOR_PIVOT_Z_MM = (970.0, 1066.0)

#: Torrent TG (the reference model from fractal-torrent @ 39f40fe) envelope.
TORRENT_WIDTH_MM = 242.0  # case width -> becomes the thickness lying on its side
TORRENT_HEIGHT_MM = 530.0  # case height -> lies across the sidecar (X)
TORRENT_DEPTH_MM = 544.0  # case depth -> lies along the sidecar (Y)


@dataclass(frozen=True)
class SidecarSpec:
    """Dimensions and placement of the Sim-Rig-Sidecar (mm unless noted)."""

    # --- 1530 stock ---------------------------------------------------------
    #: Four front-to-back rails: 97" cut in half minus 0.1" kerf = 48.4".
    length_mm: float = 48.4 * IN  # 1229.36
    #: Outer width of the sidecar frame across X (23.0" = 584.2 mm).
    width_mm: float = 23.0 * IN
    rail_short_mm: float = PROFILE_SHORT_MM  # the 1.5" side of the 1530
    rail_long_mm: float = PROFILE_LONG_MM  # the 3.0" side of the 1530

    # --- rear server rack (4-post, 19", EIA-310 hole columns) --------------
    rack_units: int = 12  # 12U of vertical equipment space between the flat rails
    rack_depth_mm: float = 24.0 * IN  # 609.6 mm overall depth of the rack bay
    rack_rail_mm: float = 1.5 * IN  # flat top / bottom rack rails are 1.5" tall
    rack_hole_columns_mm: float = EIA_HOLE_COLUMNS_MM  # 465.1248 mm

    # --- top deck / Torrent --------------------------------------------------
    #: Gap from the sidecar front face back to the front of the Torrent.
    front_margin_mm: float = 30.0
    #: Inset of the Torrent support crossbar from the Torrent's rear edge.
    support_bar_inset_mm: float = 30.0

    # --- plexiglass panels ----------------------------------------------------
    plexi_mm: float = 3.0
    plexi_side_inset_y_mm: float = 20.0
    plexi_side_z_mm: tuple[float, float] = (30.0, 660.0)
    plexi_side_hole_columns_y_mm: tuple[float, ...] = (140.0, 480.0, 820.0, 1160.0)
    plexi_hole_diameter_mm: float = 6.6
    plexi_front_z_mm: tuple[float, float] = (40.0, 640.0)
    plexi_front_hole_rows_z_mm: tuple[float, ...] = (110.0, 575.0)

    # --- placement beside the rig (world = sim-rig frame) -------------------
    gap_to_rig_mm: float = 25.0
    rig_left_floor_x_mm: float = RIG_LEFT_FLOOR_X_MM
    rig_front_y_mm: float = RIG_FRONT_Y_MM

    # ------------------------------------------------------------------ checks
    def validate(self) -> None:
        if self.length_mm <= 2 * self.front_margin_mm + TORRENT_DEPTH_MM:
            raise ValueError("sidecar is too short for the Torrent and front margin")
        if self.width_mm <= 2 * self.rail_short_mm:
            raise ValueError("sidecar width must exceed two 1530 rail widths")
        if self.rack_units < 1 or self.rack_depth_mm < 2 * self.rail_long_mm:
            raise ValueError("rack needs at least 1U and room for front and rear posts")
        if self.plexi_mm <= 0.0 or self.gap_to_rig_mm < 0.0:
            raise ValueError("plexi thickness must be positive and the rig gap non-negative")

    # ----------------------------------------------------------- derived Z levels
    @property
    def inner_width_mm(self) -> float:
        """Clear width between the left and right corner long rails."""
        return self.width_mm - 2.0 * self.rail_short_mm  # 508.0

    @property
    def u_stack_mm(self) -> float:
        """Height of the rack U space = the length of all six verticals."""
        return self.rack_units * EIA_U_MM  # 533.4 (21.0")

    @property
    def z_rack_bottom_top_mm(self) -> float:
        """Top of the flat bottom rack rails = bottom of the vertical posts."""
        return self.rack_rail_mm  # 38.1

    @property
    def z_rack_top_bottom_mm(self) -> float:
        """Underside of the flat top rack rails = top of the vertical posts."""
        return self.z_rack_bottom_top_mm + self.u_stack_mm  # 571.5

    @property
    def z_rack_top_top_mm(self) -> float:
        """Top of the flat top rack rails = underside of the top long rails."""
        return self.z_rack_top_bottom_mm + self.rack_rail_mm  # 609.6

    @property
    def z_deck_underside_mm(self) -> float:
        """Underside of the top long rails."""
        return self.z_rack_top_top_mm  # 609.6

    @property
    def z_deck_mm(self) -> float:
        """Top of the sidecar deck (top face of the top long rails)."""
        return self.z_deck_underside_mm + self.rail_long_mm  # 685.8 (27.0")

    @property
    def vertical_len_mm(self) -> float:
        """Length of every vertical 1530: 6 pieces, 21.0" (533.4 mm)."""
        return self.u_stack_mm

    @property
    def rack_post_centres_x_mm(self) -> tuple[float, float]:
        """X centres of the 19-inch mounting hole columns (left, right)."""
        half = self.rack_hole_columns_mm / 2.0
        return (self.width_mm / 2.0 - half, self.width_mm / 2.0 + half)

    @property
    def rack_front_y_mm(self) -> float:
        """Front face of the rear rack bay (local Y)."""
        return self.rack_depth_mm

    @property
    def torrent_local_y0_mm(self) -> float:
        """Rear face of the seated Torrent (local Y)."""
        return self.length_mm - self.front_margin_mm - TORRENT_DEPTH_MM

    @property
    def torrent_local_y1_mm(self) -> float:
        """Front face of the seated Torrent (local Y)."""
        return self.length_mm - self.front_margin_mm

    @property
    def rack_to_torrent_gap_mm(self) -> float:
        """Gap between the front of the rack bay and the seated Torrent."""
        return self.torrent_local_y0_mm - self.rack_depth_mm

    @property
    def torrent_local_x0_mm(self) -> float:
        """Left face of the seated Torrent, centred on the deck width."""
        return (self.width_mm - TORRENT_HEIGHT_MM) / 2.0

    @property
    def torrent_local_x1_mm(self) -> float:
        return self.torrent_local_x0_mm + TORRENT_HEIGHT_MM

    # -------------------------------------------------------------- world frame
    @property
    def world_origin_mm(self) -> tuple[float, float, float]:
        """World position of the sidecar's local (0, 0, 0).

        The right face of the right plexi panel sits ``gap_to_rig_mm`` from
        the rig's leftmost low-level body; the sidecar front face is flush
        with the rig front uprights (Y 1530).
        """
        x_left = self.rig_left_floor_x_mm - self.gap_to_rig_mm - self.plexi_mm - self.width_mm
        y_rear = self.rig_front_y_mm - self.length_mm
        return (x_left, y_rear, 0.0)


#: Default product: the sidecar as parked to the left of the rig.
SIDECAR = SidecarSpec()
