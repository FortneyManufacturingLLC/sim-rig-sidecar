# SPDX-License-Identifier: CERN-OHL-S-2.0
"""1/4" clear plexiglass top panel set into the top T-slot (concept v0.7).

A single **1/4" (6.35 mm) clear acrylic** sheet, cut **495.3 x 1242.06 mm**
(19.5" x 48.9") - the 482.6 x 1229.36 mm top opening between the top long
beams and the end-frame top horizontals plus **6.35 mm (1/4") of edge
engagement into the upper T-slot on all four sides**.

* mid-plane at **Z 666.75 = 0.75" (19.05 mm) below the top of the frame** - the
  centre line of the upper slot shared by the inner faces of the top long
  beams (X 38.1 / 520.7) and the top end-frame horizontals (Y 76.2 / 1305.56);
* top face Z **669.925 = 0.625" (15.875 mm) below the frame top**; underside
  Z **663.575 = 0.875" (22.225 mm) below the frame top** (44.675 mm above
  the upright PC top);
* the simplified 1530 slot has a 7.6 mm mouth and 11 mm total depth, so the
  6.35 mm sheet slips into the slot; no cleats or fasteners are modelled.

No side or lower front plexiglass panels are modelled in this revision.
"""
from __future__ import annotations

from build123d import Part

from .geom import AssemblyInstance, box
from .params import SIDECAR, SidecarSpec

TOP_PANEL_PREFIX = "plexi-top"


def top_panel_key(spec: SidecarSpec = SIDECAR) -> str:
    """Part key of the 1/4" clear plexiglass top panel."""
    w, length = spec.top_panel_outer_mm
    return f"{TOP_PANEL_PREFIX}-{round(w, 3):g}x{round(length, 3):g}x{spec.top_panel_mm:g}"


def build_top_panel(spec: SidecarSpec = SIDECAR) -> Part:
    """The 1/4" clear plexiglass top panel in the sidecar local frame."""
    x0, x1 = spec.top_panel_x_mm
    y0, y1 = spec.top_panel_y_mm
    z0, z1 = spec.top_panel_z_mm
    return box(x0, x1, y0, y1, z0, z1)


def top_panel_instances(spec: SidecarSpec = SIDECAR) -> list[AssemblyInstance]:
    """The top panel as a placed instance in the sidecar local frame."""
    return [AssemblyInstance("top-panel", top_panel_key(spec), "top_panel", build_top_panel(spec))]


__all__ = [
    "TOP_PANEL_PREFIX",
    "build_top_panel",
    "top_panel_instances",
    "top_panel_key",
]
