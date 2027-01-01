# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Small first-party build123d helpers shared by the sidecar builders.

Same conventions as the sibling ``fractal-torrent`` repository: rigid frames
via exact axis permutations (no trigonometric rotations in exported geometry),
corner-extent rounded rectangles, extruded slabs and a placement record.
"""
from __future__ import annotations

from dataclasses import dataclass

from build123d import (
    Face,
    Location,
    Part,
    Polyline,
    Rectangle,
    RectangleRounded,
    Sketch,
    extrude,
    make_face,
)
from OCP.gp import gp_Trsf
from OCP.TopLoc import TopLoc_Location


@dataclass(frozen=True)
class AssemblyInstance:
    """One placed body of an assembly, grouped for export and the viewer."""

    name: str
    part_key: str
    group: str
    body: object


def place(shape, origin, ex, ey, ez):
    """Return ``shape`` moved by the rigid frame (origin, ex, ey, ez).

    ``ex, ey, ez`` are the world images of the local x, y, z axes. Use exact
    permutations of the axes (no sin/cos rotations) so that exported STEP
    bytes are identical on Windows and Linux.
    """
    trsf = gp_Trsf()
    trsf.SetValues(
        ex[0], ey[0], ez[0], origin[0],
        ex[1], ey[1], ez[1], origin[1],
        ex[2], ey[2], ez[2], origin[2],
    )
    return shape.moved(Location(TopLoc_Location(trsf)))


#: Local sketch (u, v) -> world (X, Z); local +z -> world -Y.
XZ_TO_NEG_Y = ((1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, -1.0, 0.0))
#: Local sketch (u, v) -> world (Y, Z); local +z -> world +X.
YZ_TO_X = ((0.0, 1.0, 0.0), (0.0, 0.0, 1.0), (1.0, 0.0, 0.0))
#: Local sketch (u, v) -> world (X, Y); local +z -> world +Z (identity).
XY_TO_Z = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
#: Local section x -> world -Z, local y -> world Y, local +z -> world +X.
#: Used for flat 1530 members running along X (1.5" tall in Z, 3" deep in Y).
FLAT_ALONG_X = ((0.0, 0.0, -1.0), (0.0, 1.0, 0.0), (1.0, 0.0, 0.0))
#: Local section x -> world X, local y -> world -Z, local +z -> world +Y.
#: Used for 1530 members running along Y with the 1.5" side across X.
EDGE_ALONG_Y = ((1.0, 0.0, 0.0), (0.0, 0.0, -1.0), (0.0, 1.0, 0.0))


def rrect(x0: float, x1: float, y0: float, y1: float, radius: float = 0.0) -> Sketch:
    """Rounded rectangle given by its corner extents in the sketch plane."""
    from build123d import Pos

    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    r = max(0.0, min(radius, w / 2.0 - 1e-6, h / 2.0 - 1e-6))
    shape = RectangleRounded(w, h, r) if r > 0 else Rectangle(w, h)
    return Pos(cx, cy) * shape


def circle(cx: float, cy: float, diameter: float) -> Sketch:
    """Circle sketch by centre and diameter."""
    from build123d import Circle, Pos

    return Pos(cx, cy) * Circle(diameter / 2.0)


def polygon(pts: list[tuple[float, float]]) -> Face:
    """Fill a closed 2-D polygon in the sketch plane."""
    return make_face(Polyline(*pts, close=True))


def slab(face, plane: tuple, origin: tuple[float, float, float], thickness: float) -> Part:
    """Extrude a 2-D face sketch along the local +z of ``plane`` at ``origin``.

    For :data:`XZ_TO_NEG_Y` the extrusion runs toward -Y, so pass the slab's
    +Y face as ``origin``.
    """
    return place(extrude(face, amount=thickness), origin, *plane)


def box(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float):
    """Axis-aligned box from corner extents."""
    from build123d import Box, Pos

    return Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * Box(
        x1 - x0, y1 - y0, z1 - z0
    )
