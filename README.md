<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar

<p align="center">
  <img src="docs/images/sidecar-iso.png" alt="Sim-Rig-Sidecar v0.2: raw-silver 1530 sidecar with 1.5 inch bezel end frames, plexiglass panels, a 12U rear rack and the Fractal Design Torrent TG inside at the top, parked to the left of the Fortney sim rig" width="920">
</p>

<p align="center">
  <a href="https://github.com/gumyr/build123d"><img alt="CAD: build123d" src="https://img.shields.io/badge/CAD-build123d-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="https://github.com/FortneyManufacturingLLC/fortney-cad"><img alt="Toolkit: fortney-cad v0.1.4" src="https://img.shields.io/badge/toolkit-fortney--cad%20v0.1.4-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <img alt="15-series 1530 raw silver, 20 cuts, 14.62 m" src="https://img.shields.io/badge/frame-1530%20raw%20silver%20%C2%B7%2020%20cuts%20%C2%B7%2014.62%20m-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Rear rack: 12U, 19 inch, 24 inch deep" src="https://img.shields.io/badge/rear%20rack-12U%20%C2%B7%2019%20in%20%C2%B7%2024%20in%20deep-19457D?style=flat-square&labelColor=BCC4CC">
  <a href="https://fortneymanufacturingllc.github.io/sim-rig-sidecar/"><img alt="Interactive 3D viewer" src="https://img.shields.io/badge/LIVE%203D%20VIEWER-Open%20in%20browser-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="LICENSE"><img alt="License: CERN-OHL-S-2.0" src="https://img.shields.io/badge/license-CERN--OHL--S--2.0-2F855A?style=flat-square&labelColor=BCC4CC"></a>
</p>

Working concept (**v0.2**) for a **15-series 1530 aluminium sidecar** that parks
to the left of the [Fortney sim rig](https://fortneymanufacturingllc.github.io/sim-rig/)
and holds the electronics that should not vibrate on the rig.

- **Frame** - raw-silver 1530. Front and back **end frames** are picture-frame
  rectangles with a clean **1.5" bezel all the way around** seen from the
  front/back. The four **48.4" left/right beams** (1.5" wide x 3.0" tall) butt
  **between** the two end frames at the very top and bottom corners, so the
  overall length is 48.4" + 2 x 3.0" = **54.4"**.
- **Rear server rack** - **12U, 19-inch, 24-inch-deep** bay: 4 rack posts at
  the EIA hole columns between flat bottom rails and flat full-width top
  rails, at the back of the enclosure.
- **Plexiglass** - 3 mm clear: both side panels and a **lower front panel**
  below the PC slide-out opening.
- **Torrent TG inside the enclosure at the very top** - its top face is
  **1.5" below the top of the frame**, so it slides out under the 1.5" top
  bezel **out the front** (the pedal end of the rig). Glass side panel up,
  top-panel controls face the rig, PC rear at the front. Two provisional
  **2" x 2" x 1/8" aluminium angle slide rails** carry it inside the frame.

Everything is parametric Python on [`fortney-cad`](https://github.com/FortneyManufacturingLLC/fortney-cad).
The sim rig is pulled in at a pinned commit (`sim-rig` @ a689f7a) as a
reference overlay and for real clearance checks; the Torrent comes from the
pinned [`fractal-torrent`](https://github.com/FortneyManufacturingLLC/fractal-torrent)
model (TG variant, @ 39f40fe).

> **Working concept, not for fabrication.** Rack U layout, the provisional
> slide rails and the internal bay use are still open. See
> [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md). Not affiliated with
> Fractal Design, TK Racing or any extrusion vendor. See
> [`TRADEMARKS.md`](TRADEMARKS.md).

## Interactive 3D viewer

**Live:** <https://fortneymanufacturingllc.github.io/sim-rig-sidecar/>

Open [`docs/index.html`](docs/index.html) (offline from disk; same file in
`exports/sim-rig-sidecar-viewer.html`): six toggleable layers - **sim rig
reference**, **1530 frame**, **plexiglass panels**, **slide rails**, **Torrent
TG body**, **Torrent TG glass** - plus presets:

- **Sidecar + rig + Torrent** (default), **Sidecar + Torrent only**
- **Frame only - 20 x 1530**, **Plexi panels off**
- **No Torrent - see rack + rails**, **Rear rack view - frame only**, **Top view - Torrent inside at top**

<p align="center">
  <img src="docs/images/sidecar-only-iso.png" alt="Sidecar and Torrent without the sim rig: silver 1530 frame, translucent plexiglass panels and the Torrent TG inside at the top" width="460">
  <img src="docs/images/sidecar-frame.png" alt="The 20-piece 1530 raw silver frame beside the sim rig, without plexiglass, slide rails or Torrent" width="460">
</p>

<p align="center">
  <img src="docs/images/sidecar-top-deck.png" alt="Top view: the Torrent TG sits inside the 1530 frame at the top, the rack bay is at the rear (bottom of image)" width="460">
  <img src="docs/images/sidecar-rear-rack.png" alt="Rear rack view: the 1.5 inch bezel end frame with the 12U rack bay and the Torrent visible through the opening" width="460">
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

spec = SIDECAR                       # 26.0 x 54.4 in footprint, 27.0 in tall, 12U rack
cut_list(spec)                       # {1229.36: 4, 660.4: 6, 609.6: 4, 533.4: 4, 584.2: 2}
report = check_sidecar(spec)         # 11 design-rule checks (13 with the sim-rig bodies)
model = build_sidecar_assembly(spec) # sidecar + Torrent TG inside at the top (sim-rig world frame)
estimate_mass_kg(spec)               # 1530 74.96 + plexi 6.97 + rails 1.05 + Torrent 11.1 = 94.1 kg
```

## Dimensions (v0.2)

World frame = the `sim-rig` frame: **X** across (left = negative), **+Y
toward the pedals = front**, **+Z** up, origin at the rig's rear-left floor
corner. Sidecar local frame: X 0..width (0 = outer/left face), Y 0 back ..
length front, Z 0 floor.

| Item | mm | inches |
|---|---|---|
| Sidecar frame | **660.4 W x 1381.76 L x 685.8 H** | 26.0 x 54.4 x 27.0 |
| With plexiglass panels | 666.4 x 1384.76 x 685.8 | 26.24 x 54.52 x 27.0 |
| With the Torrent inside | 666.4 x 1384.76 x 685.8 (PC top 647.7) | 26.24 x 54.52 x 27.0 |
| World placement | X -734.4..-68.0, Y 148.24..1533.0, Z 0..685.8 | - |
| Clear width between the long rails / front opening | 584.2 | 23.0 |
| Gap to the rig's left floor body | 25.0 | 0.98 |

## 1530 cut list (raw silver, 20 pieces, 14.62 m, ~75 kg)

| Length | Inches | Qty | Use |
|---:|---:|---:|---|
| 1229.36 mm | 48.4 | 4 | Left/right beams between the end frames: top-left/right + bottom-left/right, 1.5" wide x 3.0" tall |
| 660.4 mm | 26.0 | 6 | 4 end-frame horizontals (top + bottom, front + back; 1.5" tall x 3.0" deep) + 2 full-width rack top rails (flat, 1.5" tall, under the top beams) |
| 609.6 mm | 24.0 | 4 | End-frame corner verticals, butted between the horizontals (1.5" wide x 3.0" deep) |
| 533.4 mm | 21.0 | 4 | Rack posts at the 19" EIA hole columns, between the flat rack rails |
| 584.2 mm | 23.0 | 2 | Rack bottom rails, flat 1.5" tall, butted between the bottom long rails |

**Corner scheme (v0.2):** verticals butt between the top/bottom horizontals
of each end frame -> a rectangular 1.5" bezel. The four long beams butt
between the front and back end frames at the very top/bottom. Rack top rails
are full-width flat 1530s directly under the top beams; rack bottom rails and
the rack posts sit between/on them. Total 1530 length 14,620 mm.

## Rear server rack

| Item | Value |
|---|---|
| Units | **12U** (1U = 44.45 mm, 533.4 mm between the flat rack rails) |
| Mounting columns | 465.1248 mm (18.312 in) EIA-310 spacing, centred: X 97.64 / 562.76 mm local |
| Posts | 4 x 1530, 38.1 mm wide seen from the back x 76.2 mm deep x 533.4 mm tall, Z 38.1..571.5 |
| Flat rails | 1.5" (38.1 mm) tall: bottom Z 0..38.1 (between the bottom long rails), top Z 571.5..609.6 (full width) |
| Bay | Y 76.2..685.8 local = **609.6 mm (24.0") deep**, open to the back through the 584.2 x 609.6 mm back-frame opening |
| Gap to the PC | 75.76 mm between the rack front and the Torrent's inner end |

No rack gear is modelled yet.

## Plexiglass panels (3 mm clear)

| Panel | Qty | Size | Holes |
|---|---:|---|---|
| Side (outside the long rails) | 2 | 1361.76 x 630 x 3 mm (Y 20..1381.76, Z 30..660) | 8 x Ø6.6 on the rail slots: Y 150/500/850/1200 x Z 57.15 / 628.65 mm |
| Lower front (on the front verticals' faces) | 1 | 666.4 x 355 x 3 mm (X -3..663.4, Z 40..395) | 4 x Ø6.6: X 19.05 / 641.35 x Z 110 / 330 mm; top edge 10.7 mm below the PC |

The top is open (you can see the PC's glass panel from above) and the rear
rack face stays open for gear.

## Torrent TG inside at the top

- `fractal-torrent` `VARIANTS["tg"]`: 544 x 242 x 530 mm, 4 mm glass both
  sides, 11.1 kg, 122 solids.
- **Inside the frame**, world box **X -666.2..-136.2, Y 909.8..1453.8,
  Z 405.7..647.7**: 530 mm across (X, 27.1 mm clear each side of the
  verticals), 544 mm along (Y), 242 mm tall (Z).
- **Top face at Z 647.7 = 685.8 - 38.1: 1.5" below the very top of the frame.**
  The PC's rear (I/O) face sits flush with the inner face of the front end
  frame (local Y 1305.56, world 1453.8) behind the 1.5" front top bezel.
- **Orientation (turned 180 deg vs v0.1):** left glass panel **up**, right
  panel on the slide rails; **top-panel controls / I/O face the rig (+X)**;
  **PC rear faces the front (+Y, pedal end)** so it **slides out the front**;
  the case front grille faces the rack-side gap.
- **Slide-out:** front opening 584.2 x 609.6 mm; PC passes with 27.1 mm each
  side and flush under the 1.5" top bezel; forward sweep is clear.
- **Provisional slide rails:** two 2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm)
  aluminium angle rails, 620 mm long (local Y 740..1360), top flange flush
  with the PC underside at Z 405.7. Bearing **23.7 mm** under each long edge
  of the PC; the front 54.4 mm of each rail lies against the inner face of a
  front end-frame vertical for bolting. Separate part + viewer layer so they
  are easy to swap when you design the real rails.

## Fit checks

`check_sidecar(spec)` runs eleven design-rule checks; with the real sim-rig
bodies it adds two more. All thirteen pass (`exports/fit/sidecar-fit.json`):

`long_rails`, `end_frames`, `rack_19inch`, `monitor_arm_clearance`,
`rig_gap`, `pc_inside_at_top`, `torrent_orientation`, `pc_slides_out_front`,
`pc_slide_rails`, `plexi_mounting`, `junctions_disjoint`, plus
`rig_reference` and `rig_no_overlap` (no sidecar part box overlaps any of the
91 sim-rig body boxes; the sidecar top is 264.2 mm below the lowest left
monitor hardware).

## Design notes and open questions

See [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md) for the junction
diagram, rack details, mass estimate and open items (rack gear presets,
final slide-rail design, front bay use, feet/levellers, cabling access).

## Repository layout

| Path | What it is |
|---|---|
| `src/sim_rig_sidecar/params.py` | Every dimension as data: `SidecarSpec` (`SIDECAR`), rig reference constants |
| `src/sim_rig_sidecar/frame.py` | v0.2 1530 layout, 20-piece cut list, placed frame instances |
| `src/sim_rig_sidecar/profiles.py` | 15-series 1530 simplified T-slot section |
| `src/sim_rig_sidecar/plexi.py` | 3 mm plexiglass panels and hole patterns |
| `src/sim_rig_sidecar/slide_rails.py` | Provisional 2" x 2" x 1/8" angle slide rails |
| `src/sim_rig_sidecar/torrent_mount.py` | Torrent TG placement inside at the top |
| `src/sim_rig_sidecar/rig_reference.py` | Sim-rig reference bodies from pinned `sim-rig` |
| `src/sim_rig_sidecar/fit.py` | Fit, clearance, rack and mass checks |
| `src/sim_rig_sidecar/model.py` | Placed instances, unique parts, BOM |
| `src/sim_rig_sidecar/export.py` | Regenerates `exports/` |
| `tools/generate_viewer.py` | Writes `models/sim-rig-sidecar.glb` and `viewer.json` |
| `exports/` | `sidecar-frame.step` (20 extrusions), `sim-rig-sidecar.step` (147 solids), `parts/*.step` (27), `fit/sidecar-fit.json`, `bom.json`, `metrics.json`, viewer HTML |
| `docs/` | `index.html`, `SIDECAR_DESIGN.md`, images |
| `tests/` | 27 geometry, fit and viewer regression tests |

Exports are committed: the `CAD` workflow reruns `python -m
sim_rig_sidecar.export` and fails if the committed files drift. The `Pages`
workflow deploys `docs/`.

## Licensing

Mixed-license repository following Fortney Manufacturing LLC policy:

- Sidecar design, geometry source (`params.py`, `geom.py`, `profiles.py`,
  `frame.py`, `plexi.py`, `slide_rails.py`, `torrent_mount.py`, `fit.py`,
  `model.py`) and CAD outputs (`exports/`, `models/`): **CERN-OHL-S-2.0**
  (`LICENSE`, `LICENSES/CERN-OHL-S-2.0.txt`)
- Python software (`export.py`, `tools/`, `tests/`, workflows):
  **GPL-3.0-only** (`LICENSES/GPL-3.0-only.txt`)
- Documentation (`README.md`, `docs/SIDECAR_DESIGN.md`, policy documents):
  **CC-BY-SA-4.0** (`LICENSES/CC-BY-SA-4.0.txt`)

See [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
