<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar

<p align="center">
  <img src="docs/images/sidecar-iso.png" alt="Sim-Rig-Sidecar v0.7: 22 inch raw-silver 1530 sidecar with 1.5 inch bezel end frames, mid uprights, two 1/4 inch tapped rack plate strips, angle-stock server shelf rails, a 1/4 inch clear plexiglass top panel set into the top T-slot and the Fractal Design Torrent TG standing upright at the front-right, parked beside the Fortney sim rig on its RS ULTIMATE motion platform" width="920">
</p>

<p align="center">
  <a href="https://github.com/gumyr/build123d"><img alt="CAD: build123d" src="https://img.shields.io/badge/CAD-build123d-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="https://github.com/FortneyManufacturingLLC/fortney-cad"><img alt="Toolkit: fortney-cad v0.1.4" src="https://img.shields.io/badge/toolkit-fortney--cad%20v0.1.4-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <img alt="15-series 1530 raw silver, 14 cuts: 4 x 48.4 in, 4 x 22.0 in, 4 x 24.0 in, 2 x 21.0 in" src="https://img.shields.io/badge/frame-1530%20raw%20silver%20%C2%B7%2014%20cuts%20%C2%B7%2048.4%20%2B%2022.0%20%2B%2024.0%20%2B%2021.0%20in-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Rear rack: 8U, 19 inch EIA, 1/4 inch tapped 10-32 strips in a 22 inch frame" src="https://img.shields.io/badge/rear%20rack-8U%20%C2%B7%20%C2%BC%20in%20tapped%2010--32%20strips%20%C2%B7%2022%20in%20frame-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Clearance: 25 mm to the rig's swept envelope over full 6-DOF motion" src="https://img.shields.io/badge/motion%20clearance-25%20mm%20to%20swept%20envelope-19457D?style=flat-square&labelColor=BCC4CC">
  <a href="https://fortneymanufacturingllc.github.io/sim-rig-sidecar/"><img alt="Interactive 3D viewer" src="https://img.shields.io/badge/LIVE%203D%20VIEWER-Open%20in%20browser-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="LICENSE"><img alt="License: CERN-OHL-S-2.0" src="https://img.shields.io/badge/license-CERN--OHL--S--2.0-2F855A?style=flat-square&labelColor=BCC4CC"></a>
</p>

Working concept (**v0.7**) for a **22.0" wide 15-series 1530 aluminium
sidecar** that parks to the left of the [Fortney sim rig](https://fortneymanufacturingllc.github.io/sim-rig/)
(with its full **eRacing-Lab RS ULTIMATE Gen 2** motion setup and triple
monitors) and holds the electronics that should not vibrate on the rig.

- **22.0" wide frame: 1.5" upright + 19.0" EIA rack + 1.5" upright = 22.0"**
  - Clear opening between the uprights **482.6 mm (19.0")** - exactly the
    19" equipment front-panel width, so a 19" panel spans upright to upright
    and bolts onto the rear faces of the two rack strips.
  - **1530 frame, 14 cuts**: 4 x 48.4" beams, 4 x 22.0" end-frame
    horizontals, 4 x 24.0" corner verticals, 2 x 21.0" mid uprights.
    Overall **22.0 x 54.4 x 27.0"** (558.8 x 1381.76 x 685.8 mm),
    **10,657.84 mm (10.658 m)** of 1530, ~54.7 kg.  Front and back end
    frames keep the clean 1.5" bezel; the four 48.4" beams butt between
    them; mid uprights sit half way along at Y 652.78..728.98.
- **8U rear rack on two 1/4" tapped 10-32 strips** - each strip **54.4 x
  685.8 x 6.35 mm (2.14" x 27.0" x 0.25")** of 6061-T6, bolted on the back
  face of the rear end frame (Y -6.35..0): left X 0..54.4, right
  X 504.4..558.8.  **Clear opening between them 450.0 mm (17.72")** full
  height - the standard 19" rack opening; **#10 (10-32 UNF) tapped holes**,
  24 per strip (48 total, 3 per U per column x 8U at Z 76.2..431.8),
  modelled at the 4.04 mm tap drill; 6 x Ø6.6 mounting holes per strip on
  the 1530 slot centres.  **4U stays open above the rack.**  Rack depth from
  strip mounting face to the PC rear panel is **767.91 mm (30.23")**.
- **1/4" clear plexiglass top panel set into the top T-slot** - a
  **1/4" (6.35 mm)** clear acrylic sheet cut **495.3 x 1242.06 mm (19.5" x
  48.9")**, edges engaging **6.35 mm** into the upper T-slot of the top
  long beams (inner faces X 38.1 / 520.7) and the top end-frame horizontals
  (inner faces Y 76.2 / 1305.56) on all four sides.
  - **Mid-plane 0.75" (19.05 mm) below the top of the frame** at Z 666.75
    (the top-slot centre line) - **0.75" on centre** as requested.
  - Top face Z 669.925 = **0.625" (15.875 mm) below the frame top**;
    underside Z 663.575 = 0.875" (22.225 mm) below; **44.675 mm above the
    upright PC top**.
  - The simplified 1530 slot has a 7.6 mm mouth and 11 mm total depth, so
    the 6.35 mm sheet slips in.  **No side or lower front plexi panels are
    modelled in this revision.**
- **Dirt-cheap angle-stock server shelf rails** - two 2" x 2" x 1/8"
  aluminium angle rails per shelf, **28.7" (728.98 mm) long**, from the
  strip inner face to the front face of the mid uprights, bolted to the
  **rear end-frame verticals and the mid uprights** (76.2 mm overlap each),
  at X 38.1..88.9 and 469.9..520.7.  One provisional pair has its shelf top
  at the bottom of U1 (Z 120.65); **34.5 mm bearing per side** under a
  450 mm-wide chassis.  Add one pair per server U.
- **Upright Torrent TG at the front-right, feet on** - the PC stands on its
  own feet on a **1/2" plywood base shelf** (558.8 x 620.2 x 12.7 mm: full
  width 558.8 x 544 mm under the PC plus a 482.6 mm wide tongue through the
  front opening), **front grille facing +Y** (open front / pedal end),
  **rear panel, exhaust and cables facing -Y** straight into the rack bay,
  and its **right glass side facing the open right side**.  Top lid / I/O
  faces up; relocating I/O onto the rig is a future `sim-rig` change.
- **PC slides straight out the open front** - no front door panel in this
  revision: the 242 x 530 mm upright PC passes through the **482.6 x 609.6 mm**
  front opening with **230.6 mm left / 10.0 mm right side clearance and
  28.8 mm above** (top at Z 618.9 under the top front horizontal at
  Z 647.7), riding on its base-shelf tongue.
- **Placed against the full rig motion** - stands on the same room floor as
  the RS ULTIMATE platform (world Z = -300 mm) and clears the rig's swept
  envelope over its **actuator-feasible 6-DOF range by 25 mm** (swept left
  reach X = -328.0 mm, sidecar right face X = -353.0 mm; 93.0 mm to the
  static RS platform footprint and 313.0 mm to the rig's left uprights at
  rest; the clearance is sized at the default 752 x 1020 mm actuator spacing).

Everything is parametric Python on [`fortney-cad`](https://github.com/FortneyManufacturingLLC/fortney-cad).
The full sim rig is pulled in at a pinned commit (`sim-rig` @ e2d9fb7: 44 rig
bodies + 53 RS ULTIMATE Gen 2 solids (all 7 actuators the same two-piece RS
unit, vendored from `rs-ultimate` @ 2b93f1d / source identical to 7986ca1) + 46
monitor solids = 143 solids) as a viewer reference and for real clearance
checks; the 6-DOF kinematics mirror `rs-ultimate` @ 7986ca1 (`tools/motion.js`);
the Torrent comes from the pinned
[`fractal-torrent`](https://github.com/FortneyManufacturingLLC/fractal-torrent)
model (TG variant, @ 39f40fe), **upright with its four feet on**.

> **Working concept, not for fabrication.** Frame brackets/fasteners, top
> panel retention, door/panels, cables, power and networking are deferred.
> See [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md). Not affiliated with
> Fractal Design, eRacing-Lab, TK Racing or any extrusion vendor. See
> [`TRADEMARKS.md`](TRADEMARKS.md).

## Interactive 3D viewer

**Live:** <https://fortneymanufacturingllc.github.io/sim-rig-sidecar/>

Open [`docs/index.html`](docs/index.html) (offline from disk; same file in
`exports/sim-rig-sidecar-viewer.html`): eight toggleable layers - **sim rig
reference** (rig + RS ULTIMATE motion platform + 3 monitors), **1530 frame**,
**rack plate**, **shelf rails**, **1/4" plexi top panel**, **plywood PC base
shelf**, **Torrent TG body**, **Torrent TG glass** - plus presets:

- **Sidecar + rig + Torrent** (default), **Sidecar + Torrent only**
- **Frame only - 14 x 1530**, **Top panel off - upright PC visible**
- **No Torrent - rack + shelves**, **Rear rack view - strips + shelves**, **Top view - top panel off, PC visible**

<p align="center">
  <img src="docs/images/sidecar-only-iso.png" alt="Sidecar and upright Torrent without the sim rig: 22 inch silver 1530 frame with mid uprights, tapped rack plate strips, angle shelf rails, 1/4 inch clear plexiglass top panel set into the top T-slot, and the Torrent TG standing upright at the front-right on the plywood base shelf, right glass side on the open right side" width="460">
  <img src="docs/images/sidecar-frame.png" alt="The 14-piece raw silver 1530 frame beside the full sim rig, without rack plate strips, shelf rails, top panel, base shelf or Torrent" width="460">
</p>

<p align="center">
  <img src="docs/images/sidecar-top-deck.png" alt="Top view: the 1/4 inch clear plexiglass top panel set into the top T-slot of the 22 inch 1530 frame, mid-plane 0.75 inch below the frame top" width="460">
  <img src="docs/images/sidecar-rear-rack.png" alt="Rear rack view: the two 1/4 inch tapped rear rack plate strips either side of a 450 mm opening, plus the angle shelf rails and mid uprights" width="460">
</p>

Regenerate the viewer after geometry changes:

```powershell
uv run python tools/generate_viewer.py
uv run python ../hardware-viewer/tools/build_viewer.py viewer.json
```

## Quick start

Requires [uv](https://docs.astral.sh/uv/) and Python 3.11+.

```powershell
uv sync
uv run pytest -q
uv run python -m sim_rig_sidecar.export
```

```python
from sim_rig_sidecar import (
    SIDECAR, check_sidecar, cut_list, build_sidecar_assembly, estimate_mass_kg,
)

spec = SIDECAR                       # 22.0 x 54.4 in footprint, 27.0 in tall, 8U rack
cut_list(spec)                       # {1229.36: 4, 609.6: 4, 558.8: 4, 533.4: 2}
report = check_sidecar(spec)         # 14 design-rule checks (17 with the sim-rig bodies)
model = build_sidecar_assembly(spec) # sidecar + upright Torrent TG at the front-right (sim-rig world frame)
estimate_mass_kg(spec)               # 54.65 + 1.26 + 1.23 + 4.65 + 2.94 + 11.10 = 75.83 kg
```

## Dimensions (v0.7)

World frame = the `sim-rig` frame: **X** across (left = negative), **+Y
toward the pedals = front**, **+Z** up, origin at the rig's rear-left base
frame corner; the room floor is **Z = -300 mm**. Sidecar local frame: X
0..width (0 = outer/left face), Y 0 = back face of the 1530 frame (the
1/4" rack plate strips sit at Y -6.35..0), Y = length = front face, Z 0 floor.

| Item | mm | inches |
|---|---|---|
| Sidecar frame (14 extrusions) | **558.8 W x 1381.76 L x 685.8 H** | 22.0 x 54.4 x 27.0 |
| Clear width between the uprights | **482.6** | 19.0 |
| With the rear rack strips (no side/front panels) | 558.8 x 1388.11 x 685.8 (Y -6.35..1381.76 local) | 22.0 x 54.65 x 27.0 |
| With the upright Torrent (PC top 618.9 local) | same | same |
| World placement (frame) | X -911.8..-353.0, Y 68.24..1450.0, Z -300.0..385.8 | - |
| World placement (with rack strips) | X -911.8..-353.0, Y 61.89..1450.0, Z -300.0..385.8 | - |
| Torrent world box (upright, feet on) | X -643.1..-401.1, Y 829.8..1373.8, Z -211.1..318.9 | - |
| Rig swept left reach (full 6-DOF motion) | -328.0 | - |
| Motion clearance (swept envelope to sidecar right face) | **25.0** | 0.98 |
| Rest gap to the static RS platform footprint (X -260) | 93.0 | 3.66 |
| Rest gap to the rig's left uprights (X -40) | 313.0 | 12.32 |

## 1530 cut list (raw silver, 14 pieces, 10,657.84 mm, ~54.7 kg)

| Length | Inches | Qty | Use |
|---:|---:|---:|---|
| 1229.36 mm | 48.4 | 4 | Left/right beams between the end frames: top-left/right + bottom-left/right, 1.5" wide x 3.0" tall |
| 558.8 mm | 22.0 | 4 | End-frame horizontals (top + bottom, front + back; 1.5" tall x 3.0" deep, full 22.0" width) |
| 609.6 mm | 24.0 | 4 | End-frame corner verticals, butted between the horizontals (1.5" wide x 3.0" deep) |
| 533.4 mm | 21.0 | 2 | Mid uprights (12U), half way along the length (Y 652.78..728.98), butted between the bottom and top long beams (Z 76.2..609.6) |

Total 1530 length **10,657.84 mm (10.658 m)**. No 1530 rack members.

## Rear rack (8U, 19-inch, 1/4" tapped 10-32 strips + angle shelves)

| Item | Value |
|---|---|
| Units | **8U** (1U = 44.45 mm, 355.6 mm of U space, Z 76.2..431.8); **4U open above** to the top beams at Z 609.6 |
| Mounting columns | 465.1248 mm (18.312 in) EIA-310 spacing, centred: local X 46.8376 / 511.9624 |
| Rear plate strips | **2 x 1/4" (6.35 mm) 6061-T6 aluminium, 54.4 x 685.8 mm each** (2.14" x 27.0"), bolted onto the back face of the rear end frame (Y -6.35..0): left strip X 0..54.4, right strip X 504.4..558.8. **6 x Ø6.6 mounting holes per strip** on the slot centres (X 19.05 / 539.75): 4 into the rear corner upright at Z 150 / 300 / 450 / 600 and 1 each into the bottom/top horizontals at Z 19.05 / 666.75 |
| Clear opening | **450.0 mm (17.72") between the strips, full height** - nothing spans across the top or bottom between them; the 19" panel (482.6 mm) spans upright to upright and its ears land on the strips' 18.312" hole columns |
| Tapped holes | **24 x 10-32 UNF tapped holes per strip** (48 total, 3 per U per column at Z 76.2 + u x 44.45 + 6.35 / 22.225 / 38.1 mm for u = 0..7, first 82.55, last 425.45; modelled at the **4.04 mm / 0.159" tap drill**, nominal major dia 4.826 mm); **5.54 mm of strip inboard of the hole**; no cage nuts |
| Usable rack depth | Y -6.35 (strip mounting face) to 761.56 (PC rear panel) = **767.91 mm (30.23")**; frame bay behind the back end frame 685.36 mm (26.98") |
| Back opening in the frame | 482.6 x 609.6 mm = 19.0" wide between the rear uprights (exactly the 19" panel width) |
| Shelf rails (provisional) | 2 x **2" x 2" x 1/8" aluminium angle**, 28.7" (728.98 mm) long, Y 0..728.98, at X 38.1..88.9 and 469.9..520.7; shelf top face Z **120.65** (bottom of U1; vertical leg Z 69.85..117.475); bolted to the rear end-frame verticals and the mid uprights (76.2 mm overlap each); **34.5 mm bearing per side** under a chassis filling the 450 mm opening |

No rack gear is modelled yet. One provisional shelf pair is shown; add a pair
per server U.

## 1/4" plexiglass top panel in the top T-slot

| Item | Value |
|---|---|
| Sheet | **1/4" (6.35 mm) clear acrylic**, 1 off, **495.3 x 1242.06 x 6.35 mm** (19.5" x 48.9" x 0.25") |
| Position | X **31.75..527.05**, Y **69.85..1311.91**, Z **663.575..669.925** |
| Slot capture | Edges engage **6.35 mm (1/4")** into the upper T-slot of the top long beams (inner faces X 38.1 / 520.7) and the top end-frame horizontals (inner faces Y 76.2 / 1305.56) on all four sides; the simplified 1530 slot has a 7.6 mm mouth and 11 mm total depth |
| Height | **Mid-plane Z 666.75 = 0.75" (19.05 mm) below the top of the frame** (top-slot centre line); top face Z 669.925 = **0.625" (15.875 mm) below the frame top**; underside Z 663.575 = 0.875" (22.225 mm) below; **44.675 mm above the PC top** |
| Retention | Slips into the four slots; no cleats or fasteners modelled |
| Other panels | **None** in v0.7 - no side or lower front plexi panels |

## Torrent TG upright at the front-right, feet on

- `fractal-torrent` `VARIANTS["tg"]` with all four feet installed: 242 x 544
  x 530 mm, 11.1 kg, 27 bodies (25 body + 2 glass) / 122 solids in the
  sidecar assembly.
- **Upright at the front-right**, local box **X 268.7..510.7, Y 761.56..1305.56,
  Z 88.9..618.9**; world box **X -640.6..-398.6, Y 909.8..1453.8,
  Z -131.1..398.9**.  Static gaps: **10.0 mm** to the right uprights,
  **230.6 mm** to the left; front grille flush with the inner face of the
  front end frame (recessed 76.2 mm behind the front face); rear panel at
  local Y 761.56 faces the rack bay, which runs flush up to it.
- **Orientation:** case x -> world -X (its right glass side at local X
  506.7..510.7 faces the open right side); case y -> world -Y (front grille
  faces +Y the pedal end, rear panel / exhaust / cables face -Y toward the
  rack); case z -> world +Z (feet down on the base shelf, top lid / I/O
  panel up at Z 618.9).
- **I/O note:** the Torrent's top-panel controls / I/O face up (case top
  lid); the plan is to relocate the front-panel/top I/O onto the sim rig in
  a future `sim-rig` change.
- **Base shelf:** 1/2" (12.7 mm) plywood at Z 76.2..88.9, overall 558.8 x
  620.2 x 12.7 mm: full width 558.8 x 544 mm under the PC (Y 761.56..1305.56)
  plus a 482.6 mm wide tongue (X 38.1..520.7) through the front end-frame
  opening to the front face (Y 1305.56..1381.76).
- **Slide-out:** front opening 482.6 x 609.6 mm, open (no front door panel);
  the PC slides straight out with **230.6 mm left / 10.0 mm right side
  clearance and 28.8 mm above** (top at Z 618.9 under the top front
  horizontal underside at Z 647.7; 44.675 mm under the top panel).

## Clearance to the moving rig (full 6-DOF motion)

The sim rig rides on the **eRacing-Lab RS ULTIMATE Gen 2** platform: four
vertical actuators (150 mm stroke -> +/-75 mm) at (+/-376, +/-510) mm about
the platform centre (world 290, 725), two Traction-Loss actuators and one
Surge actuator (100 mm working stroke -> +/-50 mm). The pose domain is the
exact actuator-feasible set of all seven strokes (`pose_feasible`).

`motion.swept_envelope` sweeps the actual rig geometry (body vertices) over
that domain inside the sidecar's Y/Z window (Y 61.89..1450.0, Z -300..385.8), at the
default 752 x 1020 mm actuator spacing:

| Item | Value |
|---|---|
| Worst-case left reach | **X = -327.97 mm** (vertex sweep; reference constant `RIG_SWEPT_LEFT_X_MM` = -328.0 mm) |
| Driven by | Left front vertical actuator cylinder assembly (two-piece RS body), point (-124.0, 187.0, 466.0) mm |
| At pose | heave 0.00, pitch 0.00, roll **-11.43 deg**, surge **-48.80 mm**, sway **-3.53 mm**, yaw **-11.45 deg** (all 7 strokes inside limits) |
| Upper-layer reach (sway/yaw only) | X = -290.37 mm (upper layer D-beam corner) |
| Static RS platform footprint | X = -260.0 mm |
| Sidecar right face | X = **-353.0 mm** -> **25.0 mm clearance** to the swept envelope |
| Rest gaps | 93.0 mm to the RS platform footprint, 313.0 mm to the rig's left uprights |
| Monitors | sit above the sidecar: at rest the left monitor hardware starts at Z 739.13 mm (shells) / 811.53 mm (VESA) / 881.53 mm (arm) = 353.33 / 425.73 / 495.73 mm above the sidecar top (world Z 385.8) |

## Fit checks

`check_sidecar(spec)` runs fourteen design-rule checks; with the full sim-rig
bodies it adds three more. All seventeen pass (`exports/fit/sidecar-fit.json`):

`long_rails`, `end_frames`, `mid_uprights`, `rack_19inch`, `rack_plate`,
`shelf_rails`, `monitor_clearance`, `rig_motion_clearance`,
`pc_upright_inside`, `torrent_orientation`, `pc_slides_out_front`,
`pc_base_shelf`, `top_panel`, `junctions_disjoint`, plus `rig_reference`,
`rig_no_overlap` and `rig_motion_swept`.

## Design notes and open questions

See [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md) for the junction
diagram, rack strip details, shelf-rail notes, top-panel slot notes, motion
clearance, mass estimate and open items.

## Repository layout

| Path | What it is |
|---|---|
| `src/sim_rig_sidecar/params.py` | Every dimension as data: `SidecarSpec` (`SIDECAR`), rig reference constants |
| `src/sim_rig_sidecar/frame.py` | v0.7 1530 layout, 14-piece cut list, placed frame instances incl. mid uprights |
| `src/sim_rig_sidecar/profiles.py` | 15-series 1530 simplified T-slot section |
| `src/sim_rig_sidecar/rack_plate.py` | Two narrow 1/4" tapped rear rack plate strips (10-32 UNF, 8U) |
| `src/sim_rig_sidecar/shelf_rails.py` | Provisional angle-stock server shelf rails |
| `src/sim_rig_sidecar/top_panel.py` | 1/4" clear plexiglass top panel set into the top T-slot |
| `src/sim_rig_sidecar/base_shelf.py` | 1/2" plywood PC base shelf + front tongue |
| `src/sim_rig_sidecar/torrent_mount.py` | Upright Torrent TG placement at the front-right, feet on |
| `src/sim_rig_sidecar/motion.py` | RS ULTIMATE Gen 2 6-DOF kinematics and swept-envelope calculation |
| `src/sim_rig_sidecar/rig_reference.py` | Full sim-rig reference bodies from pinned `sim-rig` (chassis + RS platform + monitors) |
| `src/sim_rig_sidecar/fit.py` | Fit, clearance, motion-envelope, rack and mass checks |
| `src/sim_rig_sidecar/model.py` | Placed instances, unique parts, BOM |
| `src/sim_rig_sidecar/export.py` | Regenerates `exports/` |
| `tools/generate_viewer.py` | Writes `models/sim-rig-sidecar.glb` and `viewer.json` |
| `exports/` | `sidecar-frame.step` (14 extrusions), `sim-rig-sidecar.step` (142 solids), `parts/*.step` (27), `fit/sidecar-fit.json`, `bom.json`, `metrics.json`, viewer HTML |
| `docs/` | `index.html`, `SIDECAR_DESIGN.md`, images |
| `tests/` | 34 geometry, motion, fit and viewer regression tests |

Exports are committed: the `CAD` workflow reruns `python -m
sim_rig_sidecar.export` and fails if the committed files drift. The `Pages`
workflow deploys `docs/`.

## Licensing

Mixed-license repository following Fortney Manufacturing LLC policy:

- Sidecar design, geometry source (`params.py`, `geom.py`, `profiles.py`,
  `frame.py`, `rack_plate.py`, `shelf_rails.py`, `top_panel.py`,
  `base_shelf.py`, `torrent_mount.py`, `motion.py`, `rig_reference.py`,
  `fit.py`, `model.py`) and CAD outputs (`exports/`, `models/`):
  **CERN-OHL-S-2.0** (`LICENSE`, `LICENSES/CERN-OHL-S-2.0.txt`)
- Python software (`export.py`, `tools/`, `tests/`, workflows):
  **GPL-3.0-only** (`LICENSES/GPL-3.0-only.txt`)
- Documentation (`README.md`, `docs/SIDECAR_DESIGN.md`, policy documents):
  **CC-BY-SA-4.0** (`LICENSES/CC-BY-SA-4.0.txt`)

See [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
