<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar

<p align="center">
  <img src="docs/images/sidecar-iso.png" alt="Sim-Rig-Sidecar v0.4: narrow 23.5 inch raw-silver 1530 sidecar with 1.5 inch bezel end frames, plexiglass panels, a 12U angle-iron rear rack and the footless Fractal Design Torrent TG inside at the top, parked beside the Fortney sim rig on its RS ULTIMATE motion platform" width="920">
</p>

<p align="center">
  <a href="https://github.com/gumyr/build123d"><img alt="CAD: build123d" src="https://img.shields.io/badge/CAD-build123d-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="https://github.com/FortneyManufacturingLLC/fortney-cad"><img alt="Toolkit: fortney-cad v0.1.4" src="https://img.shields.io/badge/toolkit-fortney--cad%20v0.1.4-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <img alt="15-series 1530 raw silver, 12 cuts, 9.74 m" src="https://img.shields.io/badge/frame-1530%20raw%20silver%20%C2%B7%2012%20cuts%20%C2%B7%209.74%20m-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Rear rack: 12U, 19 inch, 30 inch deep bay, four 2x2x1/8 angle rails" src="https://img.shields.io/badge/rear%20rack-12U%20%C2%B7%2019%20in%20%C2%B7%2030%20in%20bay%20%C2%B7%20angle%20rails-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Clearance: 10 mm to the rig's swept envelope over full 6-DOF motion" src="https://img.shields.io/badge/motion%20clearance-10%20mm%20to%20swept%20envelope-19457D?style=flat-square&labelColor=BCC4CC">
  <a href="https://fortneymanufacturingllc.github.io/sim-rig-sidecar/"><img alt="Interactive 3D viewer" src="https://img.shields.io/badge/LIVE%203D%20VIEWER-Open%20in%20browser-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="LICENSE"><img alt="License: CERN-OHL-S-2.0" src="https://img.shields.io/badge/license-CERN--OHL--S--2.0-2F855A?style=flat-square&labelColor=BCC4CC"></a>
</p>

Working concept (**v0.4**) for a **narrow 15-series 1530 aluminium sidecar**
that parks to the left of the [Fortney sim rig](https://fortneymanufacturingllc.github.io/sim-rig/)
(with its full **eRacing-Lab RS ULTIMATE Gen 2** motion setup and triple
monitors) and holds the electronics that should not vibrate on the rig.

- **Narrow 23.5" frame** - width cut from 26.0" to **23.5" (596.9 mm)**,
  giving a **520.7 mm (20.5") clear opening** between the front end-frame
  verticals. That only works with the **Torrent's four feet removed**: the
  feet stick 16 mm past the front grille, so the footless PC is **514 mm
  across** (instead of 530 mm) and passes with **3.35 mm each side**. (With
  the feet on, the PC would need a 612.9 mm / 24.13" frame.)
- **1530 frame, 12 cuts** - raw-silver 1530. Front and back **end frames**
  are picture-frame rectangles with a clean **1.5" bezel all the way around**
  (horizontals 23.5" x 1.5" x 3.0"; corner verticals 24.0" butted between
  them). The four **48.4" left/right beams** butt **between** the two end
  frames at the very top and bottom corners and double as the rack's top and
  bottom rails; overall length is 48.4" + 2 x 3.0" = **54.4"**, height
  **27.0"**.
- **Rear rack from angle iron, no separate rack rails** - the **12U,
  19-inch** bay between the bottom beams (top face Z 76.2) and top beams
  (underside Z 609.6) is carried by **four 2" x 2" x 1/8" aluminium angle
  rails** (same stock as the PC slide rails) cut to 533.4 mm (12U), each with
  36 square cage-nut holes on the EIA pattern. The hole legs leave a **450 mm
  (17.72") clear opening** - standard 19" rack opening - at the EIA hole
  columns, 465.1248 mm apart; the outboard 15.45 mm of each rail's hole leg
  stands on the bottom long beam and picks up the top long beam. The bay runs
  **30.0" deep**, flush from the back end frame inner face to the PC's inner
  face.
- **Plexiglass** - 3 mm clear: both side panels and a lower front panel
  (602.9 x 355 x 3 mm) below the PC slide-out opening.
- **Torrent TG inside at the top, pushed all the way forward** - top face
  **1.5" below the top of the frame**, rear (I/O) face **flush with the front
  face of the chassis**, left glass panel up, top-panel controls facing the
  rig; it slides out the front (the pedal end) on two provisional **2" x 2" x
  1/8" aluminium angle slide rails** (544 mm, flush from the PC inner face to
  the front face), bearing 47.45 mm under each long edge.
- **Placed against the full rig motion** - the sidecar stands on the same room
  floor as the RS ULTIMATE platform (world Z = -220 mm, 220 mm below the rig
  base frame) and clears the rig's swept envelope over its
  **actuator-feasible 6-DOF range** by **10 mm** (swept left reach
  X = -325.5 mm).

Everything is parametric Python on [`fortney-cad`](https://github.com/FortneyManufacturingLLC/fortney-cad).
The full sim rig is pulled in at a pinned commit (`sim-rig` @ b6874ac: 85 rig
bodies + 42 RS ULTIMATE bottom-assembly solids + 4 vertical actuators + 12
monitor solids = 143 solids) as a viewer reference and for real clearance
checks; the 6-DOF kinematics mirror `rs-ultimate` @ b7fad8a (`tools/motion.js`);
the Torrent comes from the pinned
[`fractal-torrent`](https://github.com/FortneyManufacturingLLC/fractal-torrent)
model (TG variant, @ 39f40fe) with its four feet omitted in the sidecar build.

> **Working concept, not for fabrication.** The provisional slide rails, the
> angle rack rails and the internal bay use are still open. See
> [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md). Not affiliated with
> Fractal Design, eRacing-Lab, TK Racing or any extrusion vendor. See
> [`TRADEMARKS.md`](TRADEMARKS.md).

## Interactive 3D viewer

**Live:** <https://fortneymanufacturingllc.github.io/sim-rig-sidecar/>

Open [`docs/index.html`](docs/index.html) (offline from disk; same file in
`exports/sim-rig-sidecar-viewer.html`): seven toggleable layers - **sim rig
reference** (rig + RS ULTIMATE motion platform + 3 monitors), **1530 frame**,
**rack rails**, **plexiglass panels**, **slide rails**, **Torrent TG body**,
**Torrent TG glass** - plus presets:

- **Sidecar + rig + Torrent** (default), **Sidecar + Torrent only**
- **Frame only - 12 x 1530**, **Plexi panels off**
- **No Torrent - see rack + rails**, **Rear rack view - frame + rack rails**, **Top view - Torrent inside at top**

<p align="center">
  <img src="docs/images/sidecar-only-iso.png" alt="Sidecar and footless Torrent without the sim rig: narrow silver 1530 frame, translucent plexiglass panels, aluminium angle rack rails and the Torrent TG inside at the top" width="460">
  <img src="docs/images/sidecar-frame.png" alt="The 12-piece raw silver 1530 frame beside the full sim rig, without rack rails, plexiglass, slide rails or Torrent" width="460">
</p>

<p align="center">
  <img src="docs/images/sidecar-top-deck.png" alt="Top view: the footless Torrent TG sits inside the narrow 1530 frame at the top, flush with the front face; the 12U rack bay is at the rear (bottom of image)" width="460">
  <img src="docs/images/sidecar-rear-rack.png" alt="Rear rack view: the 1.5 inch bezel back end frame with the 12U rack bay and its four aluminium angle rack rails" width="460">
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

spec = SIDECAR                       # 23.5 x 54.4 in footprint, 27.0 in tall, 12U rack
cut_list(spec)                       # {1229.36: 4, 596.9: 4, 609.6: 4}
report = check_sidecar(spec)         # 12 design-rule checks (15 with the sim-rig bodies)
model = build_sidecar_assembly(spec) # sidecar + footless Torrent TG inside at the top (sim-rig world frame)
estimate_mass_kg(spec)               # 1530 49.96 + rack rails 1.69 + plexi 6.89 + slide rails 0.92 + Torrent 11.1 = 70.55 kg
```

## Dimensions (v0.4)

World frame = the `sim-rig` frame: **X** across (left = negative), **+Y
toward the pedals = front**, **+Z** up, origin at the rig's rear-left base
frame corner; the room floor is **Z = -220 mm**. Sidecar local frame: X
0..width (0 = outer/left face), Y 0 back .. length front, Z 0 floor.

| Item | mm | inches |
|---|---|---|
| Sidecar frame (12 extrusions) | **596.9 W x 1381.76 L x 685.8 H** | 23.5 x 54.4 x 27.0 |
| Clear width between the end-frame verticals | **520.7** | 20.5 |
| With plexiglass panels | 602.9 x 1384.76 x 685.8 | 23.74 x 54.52 x 27.0 |
| With the Torrent inside (PC top 647.7 local) | 602.9 x 1384.76 x 685.8 | 23.74 x 54.52 x 27.0 |
| World placement (frame) | X -935.4..-338.5, Y 148.24..1530.0, Z -220.0..465.8 | - |
| World placement (with plexi) | X -938.4..-335.5, Y 148.24..1533.0, Z -220.0..465.8 | - |
| Rig swept left reach (full 6-DOF motion) | -325.5 | - |
| Motion clearance (swept envelope to sidecar right face) | **10.0** | 0.39 |
| Rest gap to the static RS platform footprint (X -260) | 75.5 | 2.97 |
| Rest gap to the rig's left uprights (X -40) | 295.5 | 11.63 |

## 1530 cut list (raw silver, 12 pieces, 9.743 m, ~50 kg)

| Length | Inches | Qty | Use |
|---:|---:|---:|---|
| 1229.36 mm | 48.4 | 4 | Left/right beams between the end frames: top-left/right + bottom-left/right, 1.5" wide x 3.0" tall; also the rack's top/bottom rails |
| 596.9 mm | 23.5 | 4 | End-frame horizontals (top + bottom, front + back), 1.5" tall x 3.0" deep |
| 609.6 mm | 24.0 | 4 | End-frame corner verticals, butted between the horizontals (1.5" wide x 3.0" deep) |

Total 1530 length **9,743.44 mm (9.743 m)**. No 1530 rack members.

## Rear rack (12U, 19-inch, angle-iron rails)

| Item | Value |
|---|---|
| Units | **12U** (1U = 44.45 mm, 533.4 mm between the bottom and top long beams, Z 76.2..609.6) |
| Mounting columns | 465.1248 mm (18.312 in) EIA-310 spacing, centred: local X 65.8876 / 531.0124 |
| Rack rails | 4 x **2" x 2" x 1/8" aluminium angle** cut to 533.4 mm (12U), part key `rack-rail-angle-2x2x1-8-533.4` (same stock as the PC slide rails); one part, four placements |
| Holes | 36 x 9.5 mm square cage-nut holes per rail (3 per U, 1.2 mm corner radius) on the EIA pattern; hole row 43.2376 mm from the outboard bend edge (7.5624 mm from the inboard edge, 2.81 mm material inboard of the hole) |
| Geometry | 50.8 mm hole leg + 3.175 mm flange into the bay on the outboard edge; hole legs at local X 22.65..73.45 and 523.45..574.25; clear opening between them **450.0 mm (17.72")**; each rail overlaps the bottom/top long beams by **15.45 mm** in X and its flange foot rests on the bottom beam (50.8 mm along Y) |
| Placement | Back pair: hole face plane flush with the back end-frame inner face (Y 76.2), flange into the bay to Y 127.0. PC-side pair: outer face flush with the PC inner face (Y 837.76), flange into the bay to Y 786.96 |
| Bay | Y 76.2..837.76 local = **761.56 mm (30.0") deep**, open to the back through the 520.7 x 609.6 mm back-frame opening |
| Gap to the PC | **0 mm** - the rack bay runs flush up to the Torrent's inner face |

No rack gear is modelled yet. The angle rails are a simplified fabrication
(plain L-section with square holes); 19" equipment ears mount on the back
pair's hole faces at any U, and the 450 mm clear opening takes standard 19"
chassis (up to ~17.7" wide).

## Plexiglass panels (3 mm clear)

| Panel | Qty | Size | Holes |
|---|---:|---|---|
| Side (outside the long rails) | 2 | 1361.76 x 630 x 3 mm (Y 20..1381.76, Z 30..660) | 8 x Ø6.6 on the rail slots: Y 150/500/850/1200 x Z 57.15 / 628.65 mm |
| Lower front (on the front verticals' faces) | 1 | **602.9 x 355 x 3 mm** (X -3..599.9, Z 40..395) | 4 x Ø6.6: X 19.05 / 577.85 x Z 110 / 330 mm; top edge 10.7 mm below the PC |

The top is open (you can see the PC's glass panel from above) and the rear
rack face stays open for gear.

## Torrent TG inside at the top, flush with the front, feet removed

- `fractal-torrent` `VARIANTS["tg"]` with its four feet omitted in the sidecar
  build: 544 x 242 x 530 mm with feet, 11.1 kg; **514 mm across the sidecar
  without the feet** (case z 16..530: the front grille/filter hang 19 mm below
  the 495 mm body), 118 solids in the assembly.
- **Inside the frame**, world box **X -893.95..-379.95, Y 986.0..1530.0,
  Z 185.7..427.7** (local X 41.45..555.45, Y 837.76..1381.76, Z 405.7..647.7):
  514 mm across (X, **3.35 mm clear each side** of the verticals), 544 mm
  along (Y), 242 mm tall (Z).
- **Top face at local Z 647.7 = 685.8 - 38.1: 1.5" below the very top of the
  frame.** The PC's rear (I/O) face is **flush with the front face of the
  frame** (local Y 1381.76, world 1530.0) behind the 1.5" front top bezel.
- **Orientation (turned 180 deg vs v0.1):** left glass panel **up**, right
  panel on the slide rails; **top-panel controls / I/O face the rig (+X)**;
  **PC rear faces the front (+Y, pedal end)** so it **slides out the front**;
  the case front grille faces the rack bay.
- **Slide-out:** front opening 520.7 x 609.6 mm; PC passes with 3.35 mm each
  side and flush under the 1.5" top bezel; forward sweep is clear. (If the
  feet are left on, the PC is 530 mm across and does not fit this frame.)
- **Provisional slide rails:** two 2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm)
  aluminium angle rails, **544 mm long** (local Y 837.76..1381.76, flush from
  the PC inner face to the front face), top flange flush with the PC
  underside at Z 405.7. Bearing **47.45 mm** under each long edge of the PC;
  the front **76.2 mm** of each rail lies against the inner face of a front
  end-frame vertical for bolting.

## Clearance to the moving rig (full 6-DOF motion)

The sim rig rides on the **eRacing-Lab RS ULTIMATE Gen 2** platform: four
vertical actuators (150 mm stroke -> +/-75 mm) at (+/-376, +/-510) mm about
the platform centre (world 290, 725), two Traction-Loss actuators and one
Surge actuator (100 mm working stroke -> +/-50 mm). The pose domain is the
exact actuator-feasible set of all seven strokes (`pose_feasible`).

`motion.swept_envelope` sweeps the actual rig geometry (body vertices) over
that domain inside the sidecar's Y/Z window (Y 148.24..1533.0, Z -220..465.8):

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

`check_sidecar(spec)` runs twelve design-rule checks; with the full sim-rig
bodies it adds three more. All fifteen pass (`exports/fit/sidecar-fit.json`):

`long_rails`, `end_frames`, `rack_19inch`, `rack_rails`, `monitor_clearance`,
`rig_motion_clearance`, `pc_inside_at_top`, `torrent_orientation`,
`pc_slides_out_front`, `pc_slide_rails`, `plexi_mounting`,
`junctions_disjoint`, plus `rig_reference`, `rig_no_overlap` and
`rig_motion_swept`.

## Design notes and open questions

See [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md) for the junction
diagram, rack details, motion-clearance notes, mass estimate and open items
(rack gear presets, final slide-rail design, clearance in special poses,
front bay use, feet/levellers, cabling access).

## Repository layout

| Path | What it is |
|---|---|
| `src/sim_rig_sidecar/params.py` | Every dimension as data: `SidecarSpec` (`SIDECAR`), rig reference constants |
| `src/sim_rig_sidecar/frame.py` | v0.4 1530 layout, 12-piece cut list, placed frame instances |
| `src/sim_rig_sidecar/profiles.py` | 15-series 1530 simplified T-slot section |
| `src/sim_rig_sidecar/rack_rails.py` | Angle-iron 12U rack rails (one part, four placements) |
| `src/sim_rig_sidecar/plexi.py` | 3 mm plexiglass panels and hole patterns |
| `src/sim_rig_sidecar/slide_rails.py` | Provisional 2" x 2" x 1/8" angle slide rails (544 mm) |
| `src/sim_rig_sidecar/torrent_mount.py` | Footless Torrent TG placement inside at the top, flush with the front |
| `src/sim_rig_sidecar/motion.py` | RS ULTIMATE Gen 2 6-DOF kinematics and swept-envelope calculation |
| `src/sim_rig_sidecar/rig_reference.py` | Full sim-rig reference bodies from pinned `sim-rig` (chassis + RS platform + monitors) |
| `src/sim_rig_sidecar/fit.py` | Fit, clearance, motion-envelope, rack and mass checks |
| `src/sim_rig_sidecar/model.py` | Placed instances, unique parts, BOM |
| `src/sim_rig_sidecar/export.py` | Regenerates `exports/` |
| `tools/generate_viewer.py` | Writes `models/sim-rig-sidecar.glb` and `viewer.json` |
| `exports/` | `sidecar-frame.step` (12 extrusions), `sim-rig-sidecar.step` (139 solids), `parts/*.step` (25), `fit/sidecar-fit.json`, `bom.json`, `metrics.json`, viewer HTML |
| `docs/` | `index.html`, `SIDECAR_DESIGN.md`, images |
| `tests/` | 34 geometry, motion, fit and viewer regression tests |

Exports are committed: the `CAD` workflow reruns `python -m
sim_rig_sidecar.export` and fails if the committed files drift. The `Pages`
workflow deploys `docs/`.

## Licensing

Mixed-license repository following Fortney Manufacturing LLC policy:

- Sidecar design, geometry source (`params.py`, `geom.py`, `profiles.py`,
  `frame.py`, `rack_rails.py`, `plexi.py`, `slide_rails.py`,
  `torrent_mount.py`, `motion.py`, `rig_reference.py`, `fit.py`, `model.py`)
  and CAD outputs (`exports/`, `models/`): **CERN-OHL-S-2.0** (`LICENSE`,
  `LICENSES/CERN-OHL-S-2.0.txt`)
- Python software (`export.py`, `tools/`, `tests/`, workflows):
  **GPL-3.0-only** (`LICENSES/GPL-3.0-only.txt`)
- Documentation (`README.md`, `docs/SIDECAR_DESIGN.md`, policy documents):
  **CC-BY-SA-4.0** (`LICENSES/CC-BY-SA-4.0.txt`)

See [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
