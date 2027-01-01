# SPDX-License-Identifier: CERN-OHL-S-2.0
"""1530 extrusion frame of the Sim-Rig-Sidecar, concept v0.2 (sidecar frame).

Layout (sidecar local frame: X 0..width, Y 0 back .. length front/pedal end,
Z up, Z 0 on the floor):

* **Front and back end frames** - each a picture-frame rectangle of 1530s seen
  from the front/back with a **1.5" bezel all the way around**:
  * top and bottom horizontals: 1530 lying flat, 1.5" tall (Z) x 3.0" deep
    (Y), full width (26.0" = 660.4 mm), at Z 0..38.1 and Z H-38.1..H;
  * corner verticals butted between the horizontals: 1.5" wide (X) x 3.0"
    deep (Y), 24.0" (609.6 mm) long, at the left and right edges.
* **Four 48.4" left/right beams** (1.5" wide x 3.0" tall) butted **between
  the front and back end frames** at the very top and bottom corners
  (Y 76.2..1305.56). Overall length = 48.4" + 2 x 3.0" = 54.4" (1381.76 mm).
* **Rear server rack**: four 21.0" (533.4 mm) posts at the 19" EIA hole
  columns standing on two 23.0" (584.2 mm) flat bottom rails butted between
  the bottom long rails, carrying two 26.0" (660.4 mm) full-width flat top
  rails directly under the top long rails. Rack bay Y 76.2..685.8 (24.0").
* **Slide rails are not frame extrusions** - see :mod:`sim_rig_sidecar.slide_rails`.

Cut list (20 pieces): 4 x 1229.36, 6 x 660.4, 4 x 609.6, 4 x 533.4, 2 x 584.2.
"""
from __future__ import annotations

from build123d import Compound, Part

from .geom import EDGE_ALONG_Y, FLAT_ALONG_X, AssemblyInstance, place
from .params import SIDECAR, SidecarSpec
from .profiles import profile_1530

_IDENTITY = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))


def extrusion_key(length_mm: float) -> str:
    """Cut-list part key for a 1530 extrusion of ``length_mm``."""
    return f"extrusion-1530-{round(length_mm, 3):g}"


def cut_list(spec: SidecarSpec = SIDECAR) -> dict[float, int]:
    """1530 cut list ``{length_mm: quantity}`` (20 pieces for the default)."""
    lengths = [
        round(spec.long_rail_mm, 3),  # 1229.36: 4 long rails, 48.4"
        round(spec.width_mm, 3),  # 660.4: 4 end-frame horizontals + 2 rack top rails, 26.0"
        round(spec.end_vertical_len_mm, 3),  # 609.6: 4 corner verticals, 24.0"
        round(spec.u_stack_mm, 3),  # 533.4: 4 rack posts, 21.0"
        round(spec.inner_width_mm, 3),  # 584.2: 2 rack bottom rails, 23.0"
    ]
    quantities = [4, 6, 4, 4, 2]
    return dict(zip(lengths, quantities))


def total_extrusion_length_mm(spec: SidecarSpec = SIDECAR) -> float:
    """Total 1530 length in the cut list (mm)."""
    return sum(length * qty for length, qty in cut_list(spec).items())


def frame_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """All 20 cut 1530 extrusions, placed in the sidecar local frame."""
    spec.validate()
    out: list[AssemblyInstance] = []
    w, length, height = spec.width_mm, spec.length_mm, spec.height_mm
    s, l = spec.rail_short_mm, spec.rail_long_mm
    end = spec.end_frame_depth_mm
    half = s / 2.0
    x_left, x_right = half, w - half
    y_back, y_front = end / 2.0, length - end / 2.0

    # --- 4 long rails (48.4"), 1.5" wide x 3.0" tall, between the end frames -
    key_long = extrusion_key(spec.long_rail_mm)
    rail_profile = profile_1530(spec.long_rail_mm)
    for row, zc in (
        ("bottom", l / 2.0),
        ("top", height - l / 2.0),
    ):
        for side, xc in (("left", x_left), ("right", x_right)):
            body = place(rail_profile, (xc, end, zc), *EDGE_ALONG_Y)
            out.append(
                AssemblyInstance(f"long-rail-{row}-{side}", key_long, "sidecar_frame", body)
            )

    # --- front / back end frames: 4 horizontals + 4 corner verticals --------
    key_horiz = extrusion_key(w)
    horiz_profile = profile_1530(w)
    for face, yc in (("back", y_back), ("front", y_front)):
        for row, zc in (("bottom", half), ("top", height - half)):
            body = place(horiz_profile, (0.0, yc, zc), *FLAT_ALONG_X)
            out.append(
                AssemblyInstance(f"end-{face}-horizontal-{row}", key_horiz, "sidecar_frame", body)
            )

    key_vert = extrusion_key(spec.end_vertical_len_mm)
    vert_profile = profile_1530(spec.end_vertical_len_mm)
    for face, yc in (("back", y_back), ("front", y_front)):
        for side, xc in (("left", x_left), ("right", x_right)):
            body = place(vert_profile, (xc, yc, s), *_IDENTITY)
            out.append(
                AssemblyInstance(f"end-{face}-vertical-{side}", key_vert, "sidecar_frame", body)
            )

    # --- rear server rack ----------------------------------------------------
    rack_yc_rear = spec.rack_y0_mm + l / 2.0
    rack_yc_front = spec.rack_y1_mm - l / 2.0
    rack_rows = (("rear", rack_yc_rear), ("front", rack_yc_front))

    # rack top rails: full width, flat 1.5" tall, under the top long rails
    zc_top_flat = spec.z_rack_top_bottom_mm + half
    for row, yc in rack_rows:
        body = place(horiz_profile, (0.0, yc, zc_top_flat), *FLAT_ALONG_X)
        out.append(AssemblyInstance(f"rack-top-rail-{row}", key_horiz, "sidecar_frame", body))

    # rack posts: 21.0" verticals at the 19" EIA hole columns, between the rails
    key_post = extrusion_key(spec.u_stack_mm)
    post_profile = profile_1530(spec.u_stack_mm)
    post_x = spec.rack_post_centres_x_mm
    for row, yc in rack_rows:
        for side, xc in (("left", post_x[0]), ("right", post_x[1])):
            body = place(post_profile, (xc, yc, spec.z_rack_bottom_top_mm), *_IDENTITY)
            out.append(AssemblyInstance(f"rack-post-{row}-{side}", key_post, "sidecar_frame", body))

    # rack bottom rails: flat 1.5" tall, butted between the bottom long rails
    key_inner = extrusion_key(spec.inner_width_mm)
    inner_profile = profile_1530(spec.inner_width_mm)
    for row, yc in rack_rows:
        body = place(inner_profile, (s, yc, half), *FLAT_ALONG_X)
        out.append(AssemblyInstance(f"rack-bottom-rail-{row}", key_inner, "sidecar_frame", body))

    return out


def frame_unique_parts(spec: SidecarSpec = SIDECAR) -> dict[str, Part]:
    """One local-frame 1530 extrusion per cut length."""
    return {extrusion_key(length): profile_1530(length) for length in cut_list(spec)}


def frame_assembly(spec: SidecarSpec = SIDECAR) -> Compound:
    """The 20-extrusion frame as one compound (sidecar local frame)."""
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
