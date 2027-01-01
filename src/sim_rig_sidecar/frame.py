# SPDX-License-Identifier: CERN-OHL-S-2.0
"""1530 extrusion frame of the Sim-Rig-Sidecar, concept v0.7 (sidecar frame).

Layout (sidecar local frame: X 0..width, Y 0 back .. length front/pedal end,
Z up, Z 0 on the floor):

* **Front and back end frames** - each a picture-frame rectangle of 1530s seen
  from the front/back with a **1.5" bezel all the way around**:
  * top and bottom horizontals: 1530 lying flat, 1.5" tall (Z) x 3.0" deep
    (Y), full width (22.0" = 558.8 mm), at Z 0..38.1 and Z H-38.1..H;
  * corner verticals butted between the horizontals: 1.5" wide (X) x 3.0"
    deep (Y), 24.0" (609.6 mm) long, at the left and right edges.
* **Four 48.4" left/right beams** (1.5" wide x 3.0" tall) butted **between
  the front and back end frames** at the very top and bottom corners
  (Y 76.2..1305.56). Overall length = 48.4" + 2 x 3.0" = 54.4" (1381.76 mm);
  overall height 27.0" (685.8 mm).  Clear opening between the uprights is
  482.6 mm (19.0"), exactly the 19" rack panel width.
* **Two 21.0" (533.4 mm) mid uprights** half way along the length (Y centred
  on 690.88, Y 652.78..728.98) in the same left/right X lanes as the corner
  verticals, butted between the bottom long beams (top face Z 76.2) and the
  top long beams (underside Z 609.6) -> 12U tall.  Their inner faces are the
  mid bolt station for the server shelf rails.
* The rack plate strips, shelf rails, top panel and PC base shelf are
  separate parts.

Cut list (14 pieces): 4 x 1229.36 (48.4"), 4 x 558.8 (22.0"), 4 x 609.6
(24.0" corner verticals), 2 x 533.4 (21.0" mid uprights).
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
    """1530 cut list ``{length_mm: quantity}`` (14 pieces for the default)."""
    out: dict[float, int] = {}
    for length, qty in (
        (spec.long_rail_mm, 4),  # 1229.36: 4 long rails, 48.4"
        (spec.width_mm, 4),  # 558.8: 4 end-frame horizontals, 22.0"
        (spec.end_vertical_len_mm, 4),  # 609.6: 4 corner verticals, 24.0"
        (spec.mid_upright_len_mm, 2),  # 533.4: 2 mid uprights, 21.0"
    ):
        key = round(length, 3)
        out[key] = out.get(key, 0) + qty
    return {k: out[k] for k in sorted(out, reverse=True)}


def total_extrusion_length_mm(spec: SidecarSpec = SIDECAR) -> float:
    """Total 1530 length in the cut list (mm)."""
    return sum(length * qty for length, qty in cut_list(spec).items())


def frame_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """All 14 cut 1530 extrusions, placed in the sidecar local frame."""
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

    # --- 2 mid uprights (21.0"), butted between the bottom / top long rails --
    key_mid = extrusion_key(spec.mid_upright_len_mm)
    mid_profile = profile_1530(spec.mid_upright_len_mm)
    y_mid = spec.mid_upright_centre_y_mm
    for side, xc in (("left", x_left), ("right", x_right)):
        body = place(mid_profile, (xc, y_mid, spec.rack_z0_mm), *_IDENTITY)
        out.append(AssemblyInstance(f"mid-upright-{side}", key_mid, "sidecar_frame", body))

    return out


def frame_unique_parts(spec: SidecarSpec = SIDECAR) -> dict[str, Part]:
    """One local-frame 1530 extrusion per cut length (4 unique lengths)."""
    return {extrusion_key(length): profile_1530(length) for length in cut_list(spec)}


def frame_assembly(spec: SidecarSpec = SIDECAR) -> Compound:
    """The 14-extrusion frame as one compound (sidecar local frame)."""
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
