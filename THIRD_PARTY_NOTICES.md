<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Third-Party Notices

First-party material is licensed as described in `NOTICE`. Third-party tools
and dependencies are **not** relicensed by the first-party licenses and are
not bundled here:

| Component | Use in this repo | Third-party terms |
|---|---|---|
| [build123d](https://github.com/gumyr/build123d) | CAD modelling (via `fortney-cad`) | Apache-2.0 |
| OpenCascade (OCP / OCCT) | Geometry kernel (via `build123d`) | LGPL-2.1 with OCCT exception |
| [fortney-cad](https://github.com/FortneyManufacturingLLC/fortney-cad) | STEP export and shape metrics toolkit | see upstream repository |
| [sim-rig](https://github.com/FortneyManufacturingLLC/sim-rig) @ a6bb4ee | Full reference overlay (rig + RS ULTIMATE Gen 2 platform nodes + monitors, viewer-only; RS kit vendored from rs-ultimate @ 2b93f1d / 7986ca1) and static clearance checks (first-party) | CERN-OHL-S-2.0 / GPL-3.0-only / CC-BY-SA-4.0 per that repository |
| [rs-ultimate](https://github.com/FortneyManufacturingLLC/rs-ultimate) @ 7986ca1 | 6-DOF motion kinematics (including actuator spacing) mirrored from `tools/motion.js` for the swept-envelope clearance check (first-party) | CERN-OHL-S-2.0 / GPL-3.0-only / CC-BY-SA-4.0 per that repository |
| [fractal-torrent](https://github.com/FortneyManufacturingLLC/fractal-torrent) @ 39f40fe | Torrent TG reference model seated upright at the front-right, feet on (first-party) | CERN-OHL-S-2.0 / GPL-3.0-only / CC-BY-SA-4.0 per that repository |
| [uv](https://docs.astral.sh/uv/) | Python environment and lockfile | Apache-2.0 / MIT |
| pytest | Tests | MIT |
| numpy, pygltflib | GLB generation for the hardware viewer (`tools/`) | BSD-3-Clause / MIT |
| [hardware-viewer](https://github.com/FortneyManufacturingLLC/hardware-viewer) | Shared viewer shell/engine embedded into `docs/index.html` and `exports/sim-rig-sidecar-viewer.html` | GPL-3.0-only (engine); brand marks all rights reserved; embedded in the viewer HTML by its own builder |

## Product information

The sidecar uses generic 15-series 1530 T-slot extrusion (1.5" x 3.0"), 1/4"
clear plexiglass sheet for the top panel, 1/2" plywood for the PC base shelf,
2" x 2" x 1/8" aluminium angle server shelf rails, two 1/4" 6061-T6 tapped rear
rack plate strips (10-32 UNF / #10), EIA-310 19-inch rack dimensions
(1U = 44.45 mm, 18.312" hole columns, 450 mm clear opening) and standard
1/4"-20 / M6 fasteners. The Torrent TG reference is seated upright with its
four screw-in feet installed. The section in
`src/sim_rig_sidecar/profiles.py` is a first-party parametric simplification,
not a vendor profile drawing. No vendor CAD, photos or manuals are
redistributed here.

## First-party re-use

The geometry helpers in `geom.py`, the viewer generator pattern in
`tools/generate_viewer.py` and the policy documents follow the conventions of
Fortney Manufacturing's own CAD repositories (`fractal-torrent`, `sim-rig`,
`rs-ultimate`) and the `fortney-cad` product template.

Add a row here with source and license before adding any third-party CAD,
images or code.
