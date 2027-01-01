# SPDX-License-Identifier: CERN-OHL-S-2.0
"""1530 extrusion frame of the Sim-Rig-Sidecar (sidecar local frame).

Layout (sidecar local frame: X 0..width, Y 0 rear .. length front, Z up):

* **4 long rails, 48.4" (1229.36 mm)** - the four front-to-back extrusions,
  oriented 1.5" wide (X) x 3.0" tall (Z): bottom-left, bottom-right,
  top-left, top-right. They run the full length through every corner, i.e.
  the long rails go through the corners.
* **6 verticals, 21.0" (533.4 mm)** - 1.5" wide (X) x 3.0" deep (Y):
  * 2 front legs at the outer side planes (Y 1153.16..1229.36, Z 76.2..609.6);
  * 4 rear-rack posts at the 19" hole-column spacing (X centres 59.54 and
    524.66 mm), rear pair Y 0..76.2, front pair Y 533.4..609.6, Z 38.1..571.5.
* **2 rack top crossbars, 23.0" (584.2 mm)** - 1530 lying flat, 1.5" tall
  (Z 571.5..609.6) and 3.0" deep (Y), full width, directly under the top long
  rails.
* **2 rack bottom crossbars, 20.0" (508.0 mm)** - flat, 1.5" tall
  (Z 0..38.1), butted between the bottom long rails at the rear and front of
  the rack bay.
* **3 front deck crossbars, 20.0" (508.0 mm)** - flat, 1.5" tall, butted
  between the top long rails with their top faces flush with the deck
  (Z 647.7..685.8): the front bottom crossbar at Z 0..38.1, the front top tie
  at Y 1153.16..1229.36, and the Torrent support crossbar 30 mm behind the
  Torrent's rear edge.

Corner overlap (the open question in the brief) is resolved as: long rails
through, rack top crossbars full-width underneath them, rack bottom crossbars
and all front deck crossbars butted between the long rails, verticals butted
between the bottom/top members they sit on.
"""
from __future__ import annotations

from build123d import Part

from .geom import EDGE_ALONG_Y, FLAT_ALONG_X, AssemblyInstance, place
from .params import SIDECAR, SidecarSpec
from .profiles import profile_1530

_IDENTITY = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))


def extrusion_key(length_mm: float) -> str:
    """Cut-list part key for a 1530 extrusion of ``length_mm``."""
    return f"extrusion-1530-{round(length_mm, 3):g}"


def cut_list(spec: SidecarSpec = SIDECAR) -> dict[float, int]:
    """1530 cut list: ``{length_mm: quantity}`` (17 pieces for the default)."""
    lengths = [
        round(spec.length_mm, 3),  # 4 long rails, 48.4"
        round(spec.width_mm, 3),  # 2 rack top crossbars, 23.0"
        round(spec.vertical_len_mm, 3),  # 6 verticals, 21.0"
        round(spec.inner_width_mm, 3),  # 5 inner-width flat crossbars, 20.0"
    ]
    quantities = [4, 2, 6, 5]
    return dict(zip(lengths, quantities))


def total_extrusion_length_mm(spec: SidecarSpec = SIDECAR) -> float:
    """Total 1530 length in the cut list (mm)."""
    return sum(length * qty for length, qty in cut_list(spec).items())


def frame_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """All 17 cut 1530 extrusions, placed in the sidecar local frame."""
    spec.validate()
    out: list[AssemblyInstance] = []

    # --- 4 long rails (48.4"), 1.5" wide x 3.0" tall -----------------------
    key_long = extrusion_key(spec.length_mm)
    rail_profile = profile_1530(spec.length_mm)
    z_centres = (
        ("bottom", spec.rail_long_mm / 2.0),
        ("top", spec.z_deck_underside_mm + spec.rail_long_mm / 2.0),
    )
    x_centres = (
        ("left", spec.rail_short_mm / 2.0),
        ("right", spec.width_mm - spec.rail_short_mm / 2.0),
    )
    for row, zc in z_centres:
        for side, xc in x_centres:
            body = place(rail_profile, (xc, 0.0, zc), *EDGE_ALONG_Y)
            out.append(
                AssemblyInstance(f"long-rail-{row}-{side}", key_long, "sidecar_frame", body)
            )

    # --- 6 verticals (21.0"), 1.5" wide x 3.0" deep -------------------------
    key_vert = extrusion_key(spec.vertical_len_mm)
    vert_profile = profile_1530(spec.vertical_len_mm)
    for side, xc in x_centres:
        yc = spec.length_mm - spec.rail_long_mm / 2.0
        body = place(vert_profile, (xc, yc, spec.rail_long_mm), *_IDENTITY)
        out.append(AssemblyInstance(f"front-leg-{side}", key_vert, "sidecar_frame", body))

    post_x = spec.rack_post_centres_x_mm
    for row, yc in (
        ("rear", spec.rail_long_mm / 2.0),
        ("front", spec.rack_depth_mm - spec.rail_long_mm / 2.0),
    ):
        for side, xc in (("left", post_x[0]), ("right", post_x[1])):
            body = place(
                vert_profile, (xc, yc, spec.z_rack_bottom_top_mm), *_IDENTITY
            )
            out.append(
                AssemblyInstance(f"rack-post-{row}-{side}", key_vert, "sidecar_frame", body)
            )

    # --- flat crossbars: 1.5" tall (Z), 3.0" deep (Y), running along X ------
    half_flat = spec.rail_short_mm / 2.0  # 19.05
    key_full = extrusion_key(spec.width_mm)
    key_inner = extrusion_key(spec.inner_width_mm)
    full_profile = profile_1530(spec.width_mm)
    inner_profile = profile_1530(spec.inner_width_mm)
    bay_rows = (
        ("rear", spec.rail_long_mm / 2.0),
        ("front", spec.rack_depth_mm - spec.rail_long_mm / 2.0),
    )
    inner_x0 = spec.rail_short_mm

    # rack top crossbars: full width, directly under the top long rails
    zc_top_flat = spec.z_rack_top_bottom_mm + half_flat
    for row, yc in bay_rows:
        body = place(full_profile, (0.0, yc, zc_top_flat), *FLAT_ALONG_X)
        out.append(
            AssemblyInstance(f"rack-top-crossbar-{row}", key_full, "sidecar_frame", body)
        )

    # rack bottom crossbars: between the bottom long rails, on the floor
    zc_bottom_flat = half_flat
    for row, yc in bay_rows:
        body = place(inner_profile, (inner_x0, yc, zc_bottom_flat), *FLAT_ALONG_X)
        out.append(
            AssemblyInstance(f"rack-bottom-crossbar-{row}", key_inner, "sidecar_frame", body)
        )

    # front bottom crossbar between the front legs
    yc_front = spec.length_mm - spec.rail_long_mm / 2.0
    body = place(inner_profile, (inner_x0, yc_front, zc_bottom_flat), *FLAT_ALONG_X)
    out.append(AssemblyInstance("front-bottom-crossbar", key_inner, "sidecar_frame", body))

    # front top tie and Torrent support crossbar, flush with the deck top
    zc_top_tie = spec.z_deck_mm - half_flat
    body = place(inner_profile, (inner_x0, yc_front, zc_top_tie), *FLAT_ALONG_X)
    out.append(AssemblyInstance("front-top-tie", key_inner, "sidecar_frame", body))

    yc_support = spec.torrent_local_y0_mm + spec.support_bar_inset_mm + spec.rail_long_mm / 2.0
    body = place(inner_profile, (inner_x0, yc_support, zc_top_tie), *FLAT_ALONG_X)
    out.append(
        AssemblyInstance("torrent-support-crossbar", key_inner, "sidecar_frame", body)
    )

    return out


def frame_unique_parts(spec: SidecarSpec = SIDECAR) -> dict[str, Part]:
    """One local-frame 1530 extrusion per cut length."""
    return {extrusion_key(length): profile_1530(length) for length in cut_list(spec)}


def frame_assembly(spec: SidecarSpec = SIDECAR):
    """The 17-extrusion frame as one compound (sidecar local frame)."""
    from build123d import Compound

    return Compound(
        children=[inst.body for inst in frame_instances(spec)], label="sidecar-1530-frame"
    )


__all__ = [
    "cut_list",
    "extrusion_key",
    "frame_assembly",
    "frame_instances",
    "frame_unique_parts",
    "total_extrusion_length_mm",
]
