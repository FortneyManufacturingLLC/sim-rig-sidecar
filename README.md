<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar

<p align="center">
  <img src="docs/images/sidecar-iso.png" alt="Sim-Rig-Sidecar v0.6: 22.5 inch raw-silver 1530 sidecar with 1.5 inch bezel end frames, mid uprights, two 1/4 inch tapped rack plate strips, angle-stock server shelf rails, plexiglass panels, a recessed plywood table top and the Fractal Design Torrent TG standing upright at the front-right, parked beside the Fortney sim rig on its RS ULTIMATE motion platform" width="920">
</p>

<p align="center">
  <a href="https://github.com/gumyr/build123d"><img alt="CAD: build123d" src="https://img.shields.io/badge/CAD-build123d-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="https://github.com/FortneyManufacturingLLC/fortney-cad"><img alt="Toolkit: fortney-cad v0.1.4" src="https://img.shields.io/badge/toolkit-fortney--cad%20v0.1.4-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <img alt="15-series 1530 raw silver, 14 cuts: 4 x 48.4 in, 4 x 22.5 in, 4 x 24.0 in, 2 x 21.0 in" src="https://img.shields.io/badge/frame-1530%20raw%20silver%20%C2%B7%2014%20cuts%20%C2%B7%2048.4%20%2B%2022.5%20%2B%2024.0%20%2B%2021.0%20in-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Rear rack: 8U, 1/4 inch tapped 10-32 rack strips, 450 mm opening, angle shelf rails" src="https://img.shields.io/badge/rear%20rack-8U%20%C2%B7%20%C2%BC%20in%20tapped%2010--32%20strips%20%2B%20angle%20shelves-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Clearance: 25 mm to the rig's swept envelope over full 6-DOF motion" src="https://img.shields.io/badge/motion%20clearance-25%20mm%20to%20swept%20envelope-19457D?style=flat-square&labelColor=BCC4CC">
  <a href="https://fortneymanufacturingllc.github.io/sim-rig-sidecar/"><img alt="Interactive 3D viewer" src="https://img.shields.io/badge/LIVE%203D%20VIEWER-Open%20in%20browser-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="LICENSE"><img alt="License: CERN-OHL-S-2.0" src="https://img.shields.io/badge/license-CERN--OHL--S--2.0-2F855A?style=flat-square&labelColor=BCC4CC"></a>
</p>

Working concept (**v0.6**) for a **22.5" wide 15-series 1530 aluminium
sidecar** that parks to the left of the [Fortney sim rig](https://fortneymanufacturingllc.github.io/sim-rig/)
(with its full **eRacing-Lab RS ULTIMATE Gen 2** motion setup and triple
monitors) and holds the electronics that should not vibrate on the rig.

- **Upright Torrent TG at the front-right, feet on** - the PC stands on its
  own feet on a 1/2" plywood base shelf, **front grille facing the front
  (+Y, pedal end)**, **rear panel, exhaust and cables facing back (-Y)
  straight into the rack bay**, and its **right glass side facing the clear
  right side panel** so the glass side is visible from the right.  The top
  lid / I/O panel faces up; relocating the front-panel/top I/O onto the rig
  is a future `sim-rig` change.
- **22.5" wide frame (571.5 mm)** - narrower than the old 24.0" because the
  upright PC is only 242 mm across.  The floor is the 19" rack panel: the
  **clear opening between the uprights is 495.3 mm (19.5")**, so a 19" panel
  (482.6 mm) passes with 6.35 mm each side and the 450 mm rack opening sits
  inboard of the verticals.  **14 cuts**: 4 x 48.4", 4 x 22.5", 4 x 24.0",
  2 x 21.0" mid uprights (10,708.64 mm / 10.709 m, ~54.9 kg).  Overall
  length **54.4"**, height **27.0"** (set by the upright PC, not the rack).
- **Recessed table top into the top slot line** - a 3/4" (19.05 mm) plywood
  panel **495.3 x 1229.36 mm (19.5" x 48.4")**, ripped smaller than the
  frame so it sits inside the top frame: top face at **Z 666.75 = 0.75"
  (19.05 mm) below the top of the frame**, on the line of the inner T-slots
  shared by the top long beams and the end-frame top horizontals, with its
  underside flush with the top horizontals' underside (Z 647.7).  The
  1.5" / 3.0" top members form a 0.75" lip around it; support it on T-slot
  cleats or splines (not modelled).  The table top overlaps the frame's
  top footprint as far as the user needs - nothing else has to change.
- **8U rear rack on two 1/4" tapped 6061-T6 plate strips** - each strip is
  **60.75 x 685.8 x 6.35 mm** (2.39" x 27.0" x 0.25"), bolted onto the back
  face of the rear end frame (left X 0..60.75, right X 510.75..571.5), with
  **nothing across the top or bottom**: the **clear opening between them is
  450.0 mm (17.72")** full height.  Each strip carries its EIA hole column
  **tapped 10-32 UNF** (24 holes per strip, 48 total, 3 per U per column x
  8U at Z 76.2..431.8; modelled at the 4.04 mm tap drill) plus 6 x O6.6
  mounting holes on the 1530 slot centres - no cage nuts.  **4U stays open
  above the rack** to the top beams.  Usable rack depth from the strip
  mounting face to the PC rear panel is **767.91 mm (30.23")** (frame bay
  behind the back end frame 685.36 mm / 26.98").
- **Dirt-cheap angle-stock server shelf rails** - two 2" x 2" x 1/8"
  aluminium angle rails per shelf, **28.7" (728.98 mm) long**, from the rack
  strip inner face to the front face of the mid uprights, bolted to the
  **rear end-frame verticals and the mid uprights** (76.2 mm overlap each).
  One provisional pair has its shelf top at the bottom of U1 (Z 120.65);
  28.15 mm of bearing per side under a 450 mm-wide chassis.  Add one pair
  per server U.
- **Plywood PC base shelf** - 1/2" (12.7 mm) plywood at Z 76.2..88.9: a
  full-width back part 571.5 x 544 mm under the PC plus a 495.3 mm-wide
  tongue through the front opening so the PC can slide out the front.
- **PC slides out the front** - the bolted **lower front clear panel is the
  removable door**: take it off and the 242 x 530 mm upright PC passes
  through the 495.3 x 609.6 mm front opening with **243.3 mm left / 10.0 mm
  right side clearance and 28.8 mm above** (top at Z 618.9 under the top
  front horizontal at Z 647.7), standing on its base shelf.
- **Plexiglass** - 3 mm clear: left and right side panels plus the lower
  front removable clear door (577.5 x 355 x 3 mm).
- **Placed against the full rig motion** - stands on the same room floor as
  the RS ULTIMATE platform (world Z = -220 mm) and clears the rig's swept
  envelope over its **actuator-feasible 6-DOF range by 25 mm** (swept left
  reach X = -325.5 mm, sidecar right face X = -350.5 mm; 90.5 mm to the
  static RS platform footprint and 310.5 mm to the rig's left uprights at
  rest).

Everything is parametric Python on [`fortney-cad`](https://github.com/FortneyManufacturingLLC/fortney-cad).
The full sim rig is pulled in at a pinned commit (`sim-rig` @ b6874ac: 85 rig
bodies + 42 RS ULTIMATE bottom-assembly solids + 4 vertical actuators + 12
monitor solids = 143 solids) as a viewer reference and for real clearance
checks; the 6-DOF kinematics mirror `rs-ultimate` @ b7fad8a (`tools/motion.js`);
the Torrent comes from the pinned
[`fractal-torrent`](https://github.com/FortneyManufacturingLLC/fractal-torrent)
model (TG variant, @ 39f40fe), **upright with its four feet on**.

> **Working concept, not for fabrication.** The table-top cleats, rack
> threads/strip stiffness, door fasteners and frame brackets are still open.
> See [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md). Not affiliated with
> Fractal Design, eRacing-Lab, TK Racing or any extrusion vendor. See
> [`TRADEMARKS.md`](TRADEMARKS.md).

## Interactive 3D viewer

**Live:** <https://fortneymanufacturingllc.github.io/sim-rig-sidecar/>

Open [`docs/index.html`](docs/index.html) (offline from disk; same file in
`exports/sim-rig-sidecar-viewer.html`): eight toggleable layers - **sim rig
reference** (rig + RS ULTIMATE motion platform + 3 monitors), **1530 frame**,
**rack plate**, **shelf rails**, **plexiglass panels**, **plywood deck
(table top + PC base shelf)**, **Torrent TG body**, **Torrent TG glass** -
plus presets:

- **Sidecar + rig + Torrent** (default), **Sidecar + Torrent only**
- **Frame only - 14 x 1530**, **Plexi panels off**
- **No Torrent - see rack + shelves**, **Rear rack view - strips + shelves**, **Top view - deck off, PC visible**

<p align="center">
  <img src="docs/images/sidecar-only-iso.png" alt="Sidecar and upright Torrent without the sim rig (plywood deck hidden): 22.5 inch silver 1530 frame with mid uprights, tapped rack plate strips, angle shelf rails, translucent plexiglass panels and the Torrent TG standing upright at the front-right" width="460">
  <img src="docs/images/sidecar-frame.png" alt="The 14-piece raw silver 1530 frame beside the full sim rig, without rack plate strips, shelf rails, plexiglass, plywood deck or Torrent" width="460">
</p>

<p align="center">
  <img src="docs/images/sidecar-top-deck.png" alt="Top view with the deck and plexi hidden: the upright Torrent sits at the front-right, right glass side toward the rig side, cables/rear toward the 8U rack bay at the rear; the recessed plywood table top is shown in the sidecar+rig image" width="460">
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

spec = SIDECAR                       # 22.5 x 54.4 in footprint, 27.0 in tall, 8U rack
cut_list(spec)                       # {1229.36: 4, 609.6: 4, 571.5: 4, 533.4: 2}
report = check_sidecar(spec)         # 15 design-rule checks (18 with the sim-rig bodies)
model = build_sidecar_assembly(spec) # sidecar + upright Torrent TG at the front-right (sim-rig world frame)
estimate_mass_kg(spec)               # 54.91 + 1.41 + 1.23 + 6.85 + 10.90 + 11.10 = 86.40 kg
```

## Dimensions (v0.6)

World frame = the `sim-rig` frame: **X** across (left = negative), **+Y
toward the pedals = front**, **+Z** up, origin at the rig's rear-left base
frame corner; the room floor is **Z = -220 mm**. Sidecar local frame: X
0..width (0 = outer/left face), Y 0 = back face of the 1530 frame (the
1/4" rack plate strips sit at Y -6.35..0), Y = length = front face, Z 0 floor.

| Item | mm | inches |
|---|---|---|
| Sidecar frame (14 extrusions) | **571.5 W x 1381.76 L x 685.8 H** | 22.5 x 54.4 x 27.0 |
| Clear width between the uprights | **495.3** | 19.5 |
| With plexiglass panels and rear rack strips | 577.5 x 1391.11 x 685.8 (Y -6.35..1384.76 local) | 22.74 x 54.77 x 27.0 |
| With the upright Torrent (PC top 618.9 local) | same | same |
| World placement (frame) | X -925.0..-353.5, Y 148.24..1530.0, Z -220.0..465.8 | - |
| World placement (with plexi + rack strips) | X -928.0..-350.5, Y 141.89..1533.0, Z -220.0..465.8 | - |
| Torrent world box (upright, feet on) | X -643.6..-401.6, Y 909.8..1453.8, Z -131.1..398.9 | - |
| Rig swept left reach (full 6-DOF motion) | -325.5 | - |
| Motion clearance (swept envelope to sidecar right face) | **25.0** | 0.98 |
| Rest gap to the static RS platform footprint (X -260) | 90.5 | 3.56 |
| Rest gap to the rig's left uprights (X -40) | 310.5 | 12.22 |

## 1530 cut list (raw silver, 14 pieces, 10,708.64 mm, ~54.9 kg)

| Length | Inches | Qty | Use |
|---:|---:|---:|---|
| 1229.36 mm | 48.4 | 4 | Left/right beams between the end frames: top-left/right + bottom-left/right, 1.5" wide x 3.0" tall |
| 571.5 mm | 22.5 | 4 | End-frame horizontals (top + bottom, front + back; 1.5" tall x 3.0" deep, full 22.5" width) |
| 609.6 mm | 24.0 | 4 | End-frame corner verticals, butted between the horizontals (1.5" wide x 3.0" deep) |
| 533.4 mm | 21.0 | 2 | Mid uprights (12U), half way along the length (Y 652.78..728.98), butted between the bottom and top long beams (Z 76.2..609.6) |

Total 1530 length **10,708.64 mm (10.709 m)**. No 1530 rack members.

## Rear rack (8U, 19-inch, 1/4" tapped strips + angle shelves)

| Item | Value |
|---|---|
| Units | **8U** (1U = 44.45 mm, 355.6 mm of U space, Z 76.2..431.8); **4U open above** to the top beams at Z 609.6 |
| Mounting columns | 465.1248 mm (18.312 in) EIA-310 spacing, centred: local X 53.1876 / 518.3124 |
| Rear plate strips | **2 x 1/4" (6.35 mm) 6061-T6 aluminium, 60.75 x 685.8 mm each** (2.39" x 27.0"), bolted onto the back face of the rear end frame (Y -6.35..0): left strip X 0..60.75, right strip X 510.75..571.5. **6 x O6.6 mounting holes per strip** on the slot centres (X 19.05 / 552.45): 4 into the rear corner upright at Z 150 / 300 / 450 / 600 and 1 each into the bottom/top horizontals at Z 19.05 / 666.75 |
| Clear opening | **450.0 mm (17.72") between the strips, full height** - nothing spans across the top or bottom between them; a 19" panel (482.6 mm) overlaps the strips and its ears land on the hole columns |
| Tapped holes | **24 x 10-32 UNF tapped holes per strip** (48 total, 3 per U per column at Z 76.2 + u x 44.45 + 6.35 / 22.225 / 38.1 mm for u = 0..7, first 82.55, last 425.45; modelled at the **4.04 mm / 0.159" tap drill**, nominal major dia 4.826 mm); **5.54 mm of strip inboard of the hole**; no cage nuts |
| Usable rack depth | Y -6.35 (strip mounting face) to 761.56 (PC rear panel) = **767.91 mm (30.23")**; frame bay behind the back end frame 685.36 mm (26.98") |
| Back opening in the frame | 495.3 x 609.6 mm; a 19" panel (482.6 mm) fits with **6.35 mm each side** |
| Shelf rails (provisional) | 2 x **2" x 2" x 1/8" aluminium angle**, 28.7" (728.98 mm) long, Y 0..728.98, at X 38.1..88.9 and 482.6..533.4; shelf top face Z **120.65** (bottom of U1; vertical leg Z 69.85..117.475); bolted to the rear end-frame verticals and the mid uprights (76.2 mm overlap each); **28.15 mm bearing per side** under a chassis filling the 450 mm opening |

No rack gear is modelled yet. One provisional shelf pair is shown; add a pair
per server U.

## Plexiglass panels (3 mm clear)

| Panel | Qty | Size | Holes |
|---|---:|---|---|
| Side (outside the long rails) | 2 | 1361.76 x 630 x 3 mm (X -3..0 and 571.5..574.5, Y 20..1381.76, Z 30..660) | 8 x Ø6.6 on the rail slots: Y 150/500/850/1200 x Z 57.15 / 628.65 mm |
| Lower front (removable clear door) | 1 | **577.5 x 355 x 3 mm** (X -3..574.5, Z 40..395) | 4 x Ø6.6: X 19.05 / 552.45 x Z 110 / 330 mm; unbolt and remove to slide the PC out the front |

## Torrent TG upright at the front-right, feet on

- `fractal-torrent` `VARIANTS["tg"]` with all four feet installed: 242 x 544
  x 530 mm, 11.1 kg, 27 bodies (25 body + 2 glass) / 122 solids in the
  sidecar assembly (the case is unchanged from upstream).
- **Upright at the front-right**, local box **X 281.4..523.4, Y 761.56..1305.56,
  Z 88.9..618.9**; world box **X -643.6..-401.6, Y 909.8..1453.8,
  Z -131.1..398.9**.  Static gaps: 10.0 mm to the right uprights, 243.3 mm to
  the left; front grille flush with the inner face of the front end frame
  (recessed 76.2 mm behind the front face); rear panel at local Y 761.56 faces
  the rack bay, which runs flush up to it.
- **Orientation:** case x -> world -X (its right glass side at local X
  519.4..523.4 faces the clear right plexi at 571.5..574.5, 48.1 mm away);
  case y -> world -Y (front grille faces +Y the pedal end, rear panel /
  exhaust / cables face -Y toward the rack); case z -> world +Z (feet down on
  the base shelf, top lid / I/O panel up at Z 618.9).
- **I/O note:** the Torrent's top-panel controls / I/O face up (case top
  lid); the plan is to relocate the front-panel/top I/O onto the sim rig in a
  future `sim-rig` change.
- **Base shelf:** 1/2" (12.7 mm) plywood at Z 76.2..88.9, full width 571.5 x
  544 mm under the PC (Y 761.56..1305.56) plus a 495.3 mm wide tongue
  (X 38.1..533.4) through the front end-frame opening to the front face
  (Y 1305.56..1381.76).
- **Slide-out:** front opening 495.3 x 609.6 mm; with the removable lower
  front clear door off, the PC slides out forward with **243.3 mm left /
  10.0 mm right side clearance and 28.8 mm above** (top at Z 618.9 under the
  top front horizontal underside at Z 647.7).

## Recessed table top

- 3/4" (19.05 mm) plywood, **495.3 x 1229.36 x 19.05 mm (19.5" x 48.4" x
  0.75")**, inside the top frame at X 38.1..533.4, Y 76.2..1305.56,
  Z 647.7..666.75.
- **Top face at Z 666.75 = 685.8 - 19.05: 0.75" below the top of the frame**,
  on the T-slot centre line shared by the inner faces of the top long beams
  and the end-frame top horizontals; underside flush with the top
  horizontals' underside (647.7).  The top members form a 0.75" lip around
  the panel.  Supported on T-slot cleats/splines (not modelled).
- It overlaps the frame footprint as far as desired - ripping it to 19.5" x
  48.4" just sets it down inside the top slot line.  Any offcut or a wider
  board can sit on top of the frame if preferred.

## Clearance to the moving rig (full 6-DOF motion)

The sim rig rides on the **eRacing-Lab RS ULTIMATE Gen 2** platform: four
vertical actuators (150 mm stroke -> +/-75 mm) at (+/-376, +/-510) mm about
the platform centre (world 290, 725), two Traction-Loss actuators and one
Surge actuator (100 mm working stroke -> +/-50 mm). The pose domain is the
exact actuator-feasible set of all seven strokes (`pose_feasible`).

`motion.swept_envelope` sweeps the actual rig geometry (body vertices) over
that domain inside the sidecar's Y/Z window (Y 141.89..1533.0, Z -220..465.8):

| Item | Value |
|---|---|
| Worst-case left reach | **X = -325.47 mm** (check with body vertices: -325.25 mm; reference constant `RIG_SWEPT_LEFT_X_MM` = -325.5 mm) |
| Driven by | Left vertical actuator cylinder, top-left corner (-123.7, 184.6, 532) mm |
| At pose | heave 0.00, pitch 0.00, roll **-11.43 deg**, surge **-48.80 mm**, sway **-3.49 mm**, yaw **-11.46 deg** (all 7 strokes inside limits) |
| Upper-layer reach (sway/yaw only) | X = -290.42 mm (upper layer D-beam corner) |
| Static RS platform footprint | X = -260.0 mm |
| Sidecar right face | X = **-350.5 mm** -> **25.0 mm clearance** to the swept envelope |
| Rest gaps | 90.5 mm to the RS platform footprint, 310.5 mm to the rig's left uprights |
| Monitors | sit above the sidecar: at rest the left monitor hardware starts at Z 877.6 mm (shells) / 950 mm (VESA) / 1020 mm (arm) = 411.8 / 484.2 / 554.2 mm above the sidecar top (world Z 465.8) |

## Fit checks

`check_sidecar(spec)` runs fifteen design-rule checks; with the full sim-rig
bodies it adds three more. All eighteen pass (`exports/fit/sidecar-fit.json`):

`long_rails`, `end_frames`, `mid_uprights`, `rack_19inch`, `rack_plate`,
`shelf_rails`, `monitor_clearance`, `rig_motion_clearance`,
`pc_upright_inside`, `torrent_orientation`, `pc_slides_out_front`,
`pc_base_shelf`, `table_top`, `plexi_mounting`, `junctions_disjoint`, plus
`rig_reference`, `rig_no_overlap` and `rig_motion_swept`.

## Design notes and open questions

See [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md) for the junction
diagram, rack strip details, shelf-rail notes, table-top slot notes, motion
clearance, mass estimate and open items.

## Repository layout

| Path | What it is |
|---|---|
| `src/sim_rig_sidecar/params.py` | Every dimension as data: `SidecarSpec` (`SIDECAR`), rig reference constants |
| `src/sim_rig_sidecar/frame.py` | v0.6 1530 layout, 14-piece cut list, placed frame instances incl. mid uprights |
| `src/sim_rig_sidecar/profiles.py` | 15-series 1530 simplified T-slot section |
| `src/sim_rig_sidecar/rack_plate.py` | Two narrow 1/4" tapped rear rack plate strips (10-32 UNF, 8U) |
| `src/sim_rig_sidecar/shelf_rails.py` | Provisional angle-stock server shelf rails |
| `src/sim_rig_sidecar/plexi.py` | 3 mm plexiglass panels and hole patterns |
| `src/sim_rig_sidecar/wood_panels.py` | Recessed plywood table top + PC base shelf |
| `src/sim_rig_sidecar/torrent_mount.py` | Upright Torrent TG placement at the front-right, feet on |
| `src/sim_rig_sidecar/motion.py` | RS ULTIMATE Gen 2 6-DOF kinematics and swept-envelope calculation |
| `src/sim_rig_sidecar/rig_reference.py` | Full sim-rig reference bodies from pinned `sim-rig` (chassis + RS platform + monitors) |
| `src/sim_rig_sidecar/fit.py` | Fit, clearance, motion-envelope, rack and mass checks |
| `src/sim_rig_sidecar/model.py` | Placed instances, unique parts, BOM |
| `src/sim_rig_sidecar/export.py` | Regenerates `exports/` |
| `tools/generate_viewer.py` | Writes `models/sim-rig-sidecar.glb` and `viewer.json` |
| `exports/` | `sidecar-frame.step` (14 extrusions), `sim-rig-sidecar.step` (145 solids), `parts/*.step` (29), `fit/sidecar-fit.json`, `bom.json`, `metrics.json`, viewer HTML |
| `docs/` | `index.html`, `SIDECAR_DESIGN.md`, images |
| `tests/` | 34 geometry, motion, fit and viewer regression tests |

Exports are committed: the `CAD` workflow reruns `python -m
sim_rig_sidecar.export` and fails if the committed files drift. The `Pages`
workflow deploys `docs/`.

## Licensing

Mixed-license repository following Fortney Manufacturing LLC policy:

- Sidecar design, geometry source (`params.py`, `geom.py`, `profiles.py`,
  `frame.py`, `rack_plate.py`, `shelf_rails.py`, `plexi.py`,
  `wood_panels.py`, `torrent_mount.py`, `motion.py`, `rig_reference.py`,
  `fit.py`, `model.py`) and CAD outputs (`exports/`, `models/`):
  **CERN-OHL-S-2.0** (`LICENSE`, `LICENSES/CERN-OHL-S-2.0.txt`)
- Python software (`export.py`, `tools/`, `tests/`, workflows):
  **GPL-3.0-only** (`LICENSES/GPL-3.0-only.txt`)
- Documentation (`README.md`, `docs/SIDECAR_DESIGN.md`, policy documents):
  **CC-BY-SA-4.0** (`LICENSES/CC-BY-SA-4.0.txt`)

See [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
