<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar

<p align="center">
  <img src="docs/images/sidecar-iso.png" alt="Sim-Rig-Sidecar v0.5: 24 inch raw-silver 1530 sidecar with 1.5 inch bezel end frames, mid uprights, a laser-cut rear rack plate, angle-stock server shelf rails, plexiglass panels and the footless Fractal Design Torrent TG inside at the top, parked beside the Fortney sim rig on its RS ULTIMATE motion platform" width="920">
</p>

<p align="center">
  <a href="https://github.com/gumyr/build123d"><img alt="CAD: build123d" src="https://img.shields.io/badge/CAD-build123d-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="https://github.com/FortneyManufacturingLLC/fortney-cad"><img alt="Toolkit: fortney-cad v0.1.4" src="https://img.shields.io/badge/toolkit-fortney--cad%20v0.1.4-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <img alt="15-series 1530 raw silver, 14 cuts: 4 x 48.4 in, 8 x 24.0 in, 2 x 21.0 in" src="https://img.shields.io/badge/frame-1530%20raw%20silver%20%C2%B7%2014%20cuts%20%C2%B7%2048.4%20%2B%2024.0%20%2B%2021.0%20in-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Rear rack: 12U, 19 inch, laser-cut plate + angle shelf rails" src="https://img.shields.io/badge/rear%20rack-12U%20%C2%B7%2019%20in%20%C2%B7%20laser--cut%20plate%20%2B%20angle%20shelves-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Clearance: 10 mm to the rig's swept envelope over full 6-DOF motion" src="https://img.shields.io/badge/motion%20clearance-10%20mm%20to%20swept%20envelope-19457D?style=flat-square&labelColor=BCC4CC">
  <a href="https://fortneymanufacturingllc.github.io/sim-rig-sidecar/"><img alt="Interactive 3D viewer" src="https://img.shields.io/badge/LIVE%203D%20VIEWER-Open%20in%20browser-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="LICENSE"><img alt="License: CERN-OHL-S-2.0" src="https://img.shields.io/badge/license-CERN--OHL--S--2.0-2F855A?style=flat-square&labelColor=BCC4CC"></a>
</p>

Working concept (**v0.5**) for a **24" wide 15-series 1530 aluminium sidecar**
that parks to the left of the [Fortney sim rig](https://fortneymanufacturingllc.github.io/sim-rig/)
(with its full **eRacing-Lab RS ULTIMATE Gen 2** motion setup and triple
monitors) and holds the electronics that should not vibrate on the rig.

- **24.0" wide frame** - width set to a standard 24" so a 24" wide board can
  sit on top as a table top, and the whole 1530 cut list is just three
  lengths. Clear opening between the uprights is **533.4 mm (21.0")**; the
  **footless Torrent** (514 mm across) passes with **9.7 mm each side**.
- **1530 frame, 14 cuts** - raw-silver 1530. Front and back **end frames**
  are picture-frame rectangles with a clean **1.5" bezel all the way around**
  (horizontals 24.0" x 1.5" x 3.0"; corner verticals 24.0" butted between
  them). The four **48.4" left/right beams** butt **between** the two end
  frames at the very top and bottom corners and double as the rack's top and
  bottom rails; overall length **54.4"**, height **27.0"**. **Two 21.0"
  mid uprights** sit half way along the length between the bottom and top
  long beams (exactly 12U) - the mid bolt station for the shelf rails and
  the PC slide rails.
- **Rear rack: two narrow laser-cut plates (left + right)** - each a 1/8"
  (3.175 mm) aluminium strip, **3-1/8" (79.375 mm) wide x 27.0" (685.8 mm)
  tall**, bolted onto the back face of the rear end frame (4 holes into the
  rear corner upright + 1 each into the bottom/top horizontals). Nothing
  spans across the top or bottom between them: the **clear opening between
  the strips is 450.85 mm (17.75")**, full height. Each strip carries its
  **36 square cage-nut holes** (3 per U per column, 72 total) at the
  465.1248 mm EIA hole columns. Rack depth from the strips' mounting face to
  the PC inner face is **840.9 mm (33.11")**.
- **Dirt-cheap angle-stock server shelf rails** - two 2" x 2" x 1/8"
  aluminium angle rails per shelf (same stock as the PC slide rails), 54.4"
  long, bolted to the **rear, mid and front uprights** (76.2 mm overlap at
  each). One provisional pair is modelled with its top at the bottom of U1
  (Z 120.65); add one pair per server.
- **PC slide rails** are now **28.7" (728.98 mm)** long, bolted to the mid
  uprights and the front end-frame verticals (76.2 mm overlap each); the PC
  sits on the front 544 mm.
- **Plexiglass** - 3 mm clear: both side panels and a lower front panel
  (615.6 x 355 x 3 mm) below the PC slide-out opening.
- **Torrent TG inside at the top, pushed all the way forward** - top face
  **1.5" below the top of the frame**, rear (I/O) face **flush with the front
  face of the chassis**, left glass panel up, top-panel controls facing the
  rig, feet removed; it slides out the front (the pedal end).
- **Placed against the full rig motion** - stands on the same room floor as
  the RS ULTIMATE platform (world Z = -220 mm) and clears the rig's swept
  envelope over its **actuator-feasible 6-DOF range** by **10 mm** (swept
  left reach X = -325.5 mm).

Everything is parametric Python on [`fortney-cad`](https://github.com/FortneyManufacturingLLC/fortney-cad).
The full sim rig is pulled in at a pinned commit (`sim-rig` @ b6874ac: 85 rig
bodies + 42 RS ULTIMATE bottom-assembly solids + 4 vertical actuators + 12
monitor solids = 143 solids) as a viewer reference and for real clearance
checks; the 6-DOF kinematics mirror `rs-ultimate` @ b7fad8a (`tools/motion.js`);
the Torrent comes from the pinned
[`fractal-torrent`](https://github.com/FortneyManufacturingLLC/fractal-torrent)
model (TG variant, @ 39f40fe) with its four feet omitted.

> **Working concept, not for fabrication.** The provisional slide/shelf rails
> and the rack plate details are still open. See
> [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md). Not affiliated with
> Fractal Design, eRacing-Lab, TK Racing or any extrusion vendor. See
> [`TRADEMARKS.md`](TRADEMARKS.md).

## Interactive 3D viewer

**Live:** <https://fortneymanufacturingllc.github.io/sim-rig-sidecar/>

Open [`docs/index.html`](docs/index.html) (offline from disk; same file in
`exports/sim-rig-sidecar-viewer.html`): eight toggleable layers - **sim rig
reference** (rig + RS ULTIMATE motion platform + 3 monitors), **1530 frame**,
**rack plate**, **shelf rails**, **plexiglass panels**, **slide rails**,
**Torrent TG body**, **Torrent TG glass** - plus presets:

- **Sidecar + rig + Torrent** (default), **Sidecar + Torrent only**
- **Frame only - 14 x 1530**, **Plexi panels off**
- **No Torrent - see rack plate + shelves**, **Rear rack view - plate + shelves**, **Top view - Torrent inside at top**

<p align="center">
  <img src="docs/images/sidecar-only-iso.png" alt="Sidecar and footless Torrent without the sim rig: 24 inch silver 1530 frame with mid uprights, laser-cut rack plate, angle shelf rails, translucent plexiglass panels and the Torrent TG inside at the top" width="460">
  <img src="docs/images/sidecar-frame.png" alt="The 14-piece raw silver 1530 frame beside the full sim rig, without rack plate, shelf rails, plexiglass, slide rails or Torrent" width="460">
</p>

<p align="center">
  <img src="docs/images/sidecar-top-deck.png" alt="Top view: the footless Torrent TG sits inside the 24 inch 1530 frame at the top, flush with the front face; the 12U rack bay is at the rear (bottom of image)" width="460">
  <img src="docs/images/sidecar-rear-rack.png" alt="Rear rack view: the two narrow laser-cut rear rack plate strips with their EIA square holes either side of a 450.85 mm opening, plus the angle shelf rails and mid uprights" width="460">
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

spec = SIDECAR                       # 24.0 x 54.4 in footprint, 27.0 in tall, 12U rack
cut_list(spec)                       # {1229.36: 4, 609.6: 8, 533.4: 2}
report = check_sidecar(spec)         # 14 design-rule checks (17 with the sim-rig bodies)
model = build_sidecar_assembly(spec) # sidecar + footless Torrent TG inside at the top (sim-rig world frame)
estimate_mass_kg(spec)               # 55.69 + 0.87 + 2.33 + 6.90 + 1.23 + 11.1 = 78.13 kg
```

## Dimensions (v0.5)

World frame = the `sim-rig` frame: **X** across (left = negative), **+Y
toward the pedals = front**, **+Z** up, origin at the rig's rear-left base
frame corner; the room floor is **Z = -220 mm**. Sidecar local frame: X
0..width (0 = outer/left face), Y 0 = back face of the 1530 frame (the rack
plate sits at Y -3.175..0), Y = length = front face, Z 0 floor.

| Item | mm | inches |
|---|---|---|
| Sidecar frame (14 extrusions) | **609.6 W x 1381.76 L x 685.8 H** | 24.0 x 54.4 x 27.0 |
| Clear width between the uprights | **533.4** | 21.0 |
| With plexiglass panels and rear plate | 615.6 x 1387.935 x 685.8 (Y -3.175..1384.76 local) | 24.24 x 54.64 x 27.0 |
| With the Torrent inside (PC top 647.7 local) | same | same |
| World placement (frame) | X -948.1..-338.5, Y 148.24..1530.0, Z -220.0..465.8 | - |
| World placement (with plexi + rack plate) | X -951.1..-335.5, Y 145.065..1533.0, Z -220.0..465.8 | - |
| Rig swept left reach (full 6-DOF motion) | -325.5 | - |
| Motion clearance (swept envelope to sidecar right face) | **10.0** | 0.39 |
| Rest gap to the static RS platform footprint (X -260) | 75.5 | 2.97 |
| Rest gap to the rig's left uprights (X -40) | 295.5 | 11.63 |

## 1530 cut list (raw silver, 14 pieces, 10.861 m, ~55.7 kg)

| Length | Inches | Qty | Use |
|---:|---:|---:|---|
| 1229.36 mm | 48.4 | 4 | Left/right beams between the end frames: top-left/right + bottom-left/right, 1.5" wide x 3.0" tall; also the rack's top/bottom rails |
| 609.6 mm | 24.0 | 8 | 4 end-frame horizontals (top + bottom, front + back; 1.5" tall x 3.0" deep) + 4 end-frame corner verticals (butted between the horizontals, 1.5" wide x 3.0" deep) - one stock length |
| 533.4 mm | 21.0 | 2 | Mid uprights, half way along the length (Y 652.78..728.98), butted between the bottom and top long beams (Z 76.2..609.6) |

Total 1530 length **10,861.04 mm (10.861 m)**. No 1530 rack members.

## Rear rack (12U, 19-inch, laser-cut plate + angle shelves)

| Item | Value |
|---|---|
| Units | **12U** (1U = 44.45 mm, 533.4 mm between the bottom and top long beams, Z 76.2..609.6) |
| Mounting columns | 465.1248 mm (18.312 in) EIA-310 spacing, centred: local X 72.2376 / 537.3624 |
| Rear plate strips | **2 x 1/8" (3.175 mm) aluminium, 79.375 x 685.8 mm each** (3-1/8" x 27.0"), bolted onto the back face of the rear end frame (Y -3.175..0): left strip X 0..79.375, right strip X 530.225..609.6. **6 x O6.6 mounting holes per strip** on the slot centres (X 19.05 / 590.55): 4 into the rear corner upright at Z 150 / 300 / 450 / 600 and 1 each into the bottom/top horizontals at Z 19.05 / 666.75 |
| Clear opening | **450.85 mm (17.75") between the strips, full height** - nothing spans across the top or bottom between them; a 19" panel (482.6 mm) overlaps the strips and its ears land on the hole columns |
| Plate holes | **36 x 9.5 mm square cage-nut holes per strip** (72 total, 3 per U per column at Z 76.2 + u x 44.45 + 6.35 / 22.225 / 38.1 mm, 1.2 mm corner radius); 2.39 mm of strip inboard of the square hole, 67.49 mm outboard |
| Usable rack depth | Y -3.175 (strip mounting face) to 837.76 (PC inner face) = **840.935 mm (33.11")**; frame bay behind the strips 761.56 mm (30.0") |
| Back opening in the frame | 533.4 x 609.6 mm; a 19" panel (482.6 mm) fits with 25.4 mm each side |
| Shelf rails (provisional) | 2 x **2" x 2" x 1/8" aluminium angle**, 54.4" (1381.76 mm) long, Y 0..1381.76, at X 38.1..88.9 and 520.7..571.5; shelf top face Z **120.65** (bottom of U1; vertical leg Z 69.85..117.475, clears the bottom end-frame horizontals); bolted to the rear end-frame verticals, the mid uprights and the front end-frame verticals (76.2 mm overlap each); 9.525 mm bearing per side under a chassis filling the 450.85 mm opening |

No rack gear is modelled yet. One provisional shelf pair is shown; add a pair
per server U.

## Plexiglass panels (3 mm clear)

| Panel | Qty | Size | Holes |
|---|---:|---|---|
| Side (outside the long rails) | 2 | 1361.76 x 630 x 3 mm (Y 20..1381.76, Z 30..660) | 8 x Ø6.6 on the rail slots: Y 150/500/850/1200 x Z 57.15 / 628.65 mm |
| Lower front (on the front verticals' faces) | 1 | **615.6 x 355 x 3 mm** (X -3..612.6, Z 40..395) | 4 x Ø6.6: X 19.05 / 590.55 x Z 110 / 330 mm; top edge 10.7 mm below the PC |

## Torrent TG inside at the top, flush with the front, feet removed

- `fractal-torrent` `VARIANTS["tg"]` with its four feet omitted: 544 x 242 x
  530 mm with feet, 11.1 kg; **514 mm across the sidecar without the feet**
  (case z 16..530: the front grille/filter hang 19 mm below the 495 mm body),
  118 solids in the assembly.
- **Inside the frame**, world box **X -900.3..-386.3, Y 986.0..1530.0,
  Z 185.7..427.7** (local X 47.8..561.8, Y 837.76..1381.76, Z 405.7..647.7):
  514 mm across (X, **9.7 mm clear each side** of the uprights), 544 mm
  along (Y), 242 mm tall (Z).
- **Top face at local Z 647.7 = 685.8 - 38.1: 1.5" below the very top of the
  frame.** The PC's rear (I/O) face is **flush with the front face of the
  frame** (local Y 1381.76, world 1530.0) behind the 1.5" front top bezel.
- **Orientation:** left glass panel **up**, right panel on the slide rails;
  **top-panel controls / I/O face the rig (+X)**; **PC rear faces the front
  (+Y, pedal end)** so it **slides out the front**; the case front grille
  faces the rack bay.
- **Slide-out:** front opening 533.4 x 609.6 mm; PC passes with 9.7 mm each
  side and flush under the 1.5" top bezel; forward sweep is clear.
- **Slide rails:** two 2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm) aluminium angle
  rails, **728.98 mm (28.7") long** (local Y 652.78..1381.76, from the rear
  face of the mid uprights to the front face), top flange flush with the PC
  underside at Z 405.7. Bearing **41.1 mm** under each long edge; bolted to
  the mid uprights and the front end-frame verticals (76.2 mm overlap each).
  The rear 185.1 mm projects into the rack bay at Z 354.9..405.7 (rack gear
  at U6/U7 deeper than 656 mm from the plate mounting face would meet it).

## Clearance to the moving rig (full 6-DOF motion)

The sim rig rides on the **eRacing-Lab RS ULTIMATE Gen 2** platform: four
vertical actuators (150 mm stroke -> +/-75 mm) at (+/-376, +/-510) mm about
the platform centre (world 290, 725), two Traction-Loss actuators and one
Surge actuator (100 mm working stroke -> +/-50 mm). The pose domain is the
exact actuator-feasible set of all seven strokes (`pose_feasible`).

`motion.swept_envelope` sweeps the actual rig geometry (body vertices) over
that domain inside the sidecar's Y/Z window (Y 145.065..1533.0, Z -220..465.8):

| Item | Value |
|---|---|
| Worst-case left reach | **X = -325.47 mm** (check with body vertices: -325.25 mm; reference constant `RIG_SWEPT_LEFT_X_MM` = -325.5 mm) |
| Driven by | Left vertical actuator cylinder, top-left corner (-123.7, 184.6, 532) mm |
| At pose | heave 0.00, pitch 0.00, roll **-11.43 deg**, surge **-48.80 mm**, sway **-3.49 mm**, yaw **-11.46 deg** (all 7 strokes inside limits) |
| Upper-layer reach (sway/yaw only) | X = -290.42 mm (upper layer D-beam corner) |
| Static RS platform footprint | X = -260.0 mm |
| Sidecar right face | X = **-335.5 mm** -> **10.0 mm clearance** to the swept envelope |
| Rest gaps | 75.5 mm to the RS platform footprint, 295.5 mm to the rig's left uprights |
| Monitors | sit above the sidecar: at rest the left monitor hardware starts at Z 877.6 mm (shells) / 950 mm (VESA) / 1020 mm (arm) = 411.8 / 484.2 / 554.2 mm above the sidecar top (world Z 465.8) |

## Fit checks

`check_sidecar(spec)` runs fourteen design-rule checks; with the full sim-rig
bodies it adds three more. All seventeen pass (`exports/fit/sidecar-fit.json`):

`long_rails`, `end_frames`, `mid_uprights`, `rack_19inch`, `rack_plate`,
`shelf_rails`, `monitor_clearance`, `rig_motion_clearance`, `pc_inside_at_top`,
`torrent_orientation`, `pc_slides_out_front`, `pc_slide_rails`,
`plexi_mounting`, `junctions_disjoint`, plus `rig_reference`, `rig_no_overlap`
and `rig_motion_swept`.

## Design notes and open questions

See [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md) for the junction
diagram, rack plate details, shelf-rail notes, motion clearance, mass
estimate and open items.

## Repository layout

| Path | What it is |
|---|---|
| `src/sim_rig_sidecar/params.py` | Every dimension as data: `SidecarSpec` (`SIDECAR`), rig reference constants |
| `src/sim_rig_sidecar/frame.py` | v0.5 1530 layout, 14-piece cut list, placed frame instances incl. mid uprights |
| `src/sim_rig_sidecar/profiles.py` | 15-series 1530 simplified T-slot section |
| `src/sim_rig_sidecar/rack_plate.py` | Two narrow laser-cut rear rack plate strips (EIA square holes, mounting holes) |
| `src/sim_rig_sidecar/shelf_rails.py` | Provisional angle-stock server shelf rails |
| `src/sim_rig_sidecar/plexi.py` | 3 mm plexiglass panels and hole patterns |
| `src/sim_rig_sidecar/slide_rails.py` | 2" x 2" x 1/8" angle PC slide rails (28.7") |
| `src/sim_rig_sidecar/torrent_mount.py` | Footless Torrent TG placement inside at the top, flush with the front |
| `src/sim_rig_sidecar/motion.py` | RS ULTIMATE Gen 2 6-DOF kinematics and swept-envelope calculation |
| `src/sim_rig_sidecar/rig_reference.py` | Full sim-rig reference bodies from pinned `sim-rig` (chassis + RS platform + monitors) |
| `src/sim_rig_sidecar/fit.py` | Fit, clearance, motion-envelope, rack and mass checks |
| `src/sim_rig_sidecar/model.py` | Placed instances, unique parts, BOM |
| `src/sim_rig_sidecar/export.py` | Regenerates `exports/` |
| `tools/generate_viewer.py` | Writes `models/sim-rig-sidecar.glb` and `viewer.json` |
| `exports/` | `sidecar-frame.step` (14 extrusions), `sim-rig-sidecar.step` (141 solids), `parts/*.step` (26), `fit/sidecar-fit.json`, `bom.json`, `metrics.json`, viewer HTML |
| `docs/` | `index.html`, `SIDECAR_DESIGN.md`, images |
| `tests/` | 34 geometry, motion, fit and viewer regression tests |

Exports are committed: the `CAD` workflow reruns `python -m
sim_rig_sidecar.export` and fails if the committed files drift. The `Pages`
workflow deploys `docs/`.

## Licensing

Mixed-license repository following Fortney Manufacturing LLC policy:

- Sidecar design, geometry source (`params.py`, `geom.py`, `profiles.py`,
  `frame.py`, `rack_plate.py`, `shelf_rails.py`, `plexi.py`,
  `slide_rails.py`, `torrent_mount.py`, `motion.py`, `rig_reference.py`,
  `fit.py`, `model.py`) and CAD outputs (`exports/`, `models/`):
  **CERN-OHL-S-2.0** (`LICENSE`, `LICENSES/CERN-OHL-S-2.0.txt`)
- Python software (`export.py`, `tools/`, `tests/`, workflows):
  **GPL-3.0-only** (`LICENSES/GPL-3.0-only.txt`)
- Documentation (`README.md`, `docs/SIDECAR_DESIGN.md`, policy documents):
  **CC-BY-SA-4.0** (`LICENSES/CC-BY-SA-4.0.txt`)

See [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
