<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar

<p align="center">
  <img src="docs/images/sidecar-iso.png" alt="Sim-Rig-Sidecar: raw-silver 1530 extrusion sidecar with plexiglass panels, a 12U rear rack and a Fractal Design Torrent TG on the top deck, parked to the left of the Fortney sim rig" width="920">
</p>

<p align="center">
  <a href="https://github.com/gumyr/build123d"><img alt="CAD: build123d" src="https://img.shields.io/badge/CAD-build123d-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="https://github.com/FortneyManufacturingLLC/fortney-cad"><img alt="Toolkit: fortney-cad v0.1.4" src="https://img.shields.io/badge/toolkit-fortney--cad%20v0.1.4-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <img alt="15-series 1530 extrusion, raw silver, 17 cuts" src="https://img.shields.io/badge/frame-1530%20raw%20silver%20%C2%B7%2017%20cuts%20%C2%B7%2011.83%20m-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Rear rack: 12U, 19 inch, 24 inch deep" src="https://img.shields.io/badge/rear%20rack-12U%20%C2%B7%2019%20in%20%C2%B7%2024%20in%20deep-19457D?style=flat-square&labelColor=BCC4CC">
  <a href="https://fortneymanufacturingllc.github.io/sim-rig-sidecar/"><img alt="Interactive 3D viewer" src="https://img.shields.io/badge/LIVE%203D%20VIEWER-Open%20in%20browser-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="LICENSE"><img alt="License: CERN-OHL-S-2.0" src="https://img.shields.io/badge/license-CERN--OHL--S--2.0-2F855A?style=flat-square&labelColor=BCC4CC"></a>
</p>

Working concept for a **15-series 1530 aluminium sidecar** that parks to the
left of the [Fortney sim rig](https://fortneymanufacturingllc.github.io/sim-rig/)
and holds the electronics that should not vibrate on the rig:

- **4 long rails**, 48.4 in (1229.36 mm) long, raw-silver 1530 oriented 1.5 in
  wide x 3.0 in tall, running front to back through every corner;
- a **12U, 19-inch, 24-inch-deep rear server rack** built from 1530 posts and
  flat 1.5-in-tall top/bottom rails;
- **3 mm clear plexiglass panels** (left/right sides + front) bolted into the
  1530 slots;
- the **Fractal Design Torrent TG** from the
  [`fractal-torrent`](https://github.com/FortneyManufacturingLLC/fractal-torrent)
  reference model lying on its side on the very top at the front - **glass
  side panel pointing up**, **top-panel controls facing the rig**, **PC rear
  at the sidecar rear** so it slides out the back. Angle-aluminium slide
  rails are a planned addition on the top long rails.

Everything is parametric Python on [`fortney-cad`](https://github.com/FortneyManufacturingLLC/fortney-cad).
The sim rig is pulled in at a pinned commit (`sim-rig` @ a689f7a) as a
reference overlay and for real clearance checks.

> **Working concept, not for fabrication.** Corner overlaps, deck height, the
> rack U layout and the slide rails are first-pass decisions. See
> [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md) for the full reasoning
> and open questions. Not affiliated with Fractal Design, TK Racing or any
> extrusion vendor. See [`TRADEMARKS.md`](TRADEMARKS.md).

## Interactive 3D viewer

**Live:** <https://fortneymanufacturingllc.github.io/sim-rig-sidecar/>

Open [`docs/index.html`](docs/index.html) (offline from disk; same file in
`exports/sim-rig-sidecar-viewer.html`): five toggleable layers - **sim rig
reference**, **1530 frame**, **plexiglass panels**, **Torrent TG body**,
**Torrent TG glass** - plus presets:

- **Sidecar + rig + Torrent** (default), **Sidecar + Torrent only**
- **Frame only - 17 x 1530**, **Plexi panels off**
- **No Torrent - see deck + rack**, **Rear rack view - frame only**, **Top view - Torrent on deck**

<p align="center">
  <img src="docs/images/sidecar-only-iso.png" alt="Sidecar and Torrent without the sim rig: silver 1530 frame, translucent plexiglass panels and the Torrent TG on the top deck" width="460">
  <img src="docs/images/sidecar-frame.png" alt="The 17-piece 1530 raw silver frame beside the sim rig, without plexiglass or Torrent" width="460">
</p>

<p align="center">
  <img src="docs/images/sidecar-top-deck.png" alt="Top view: the Torrent TG on the front deck (top of image), the empty rear rack bay at the rear, and the sim rig to the right" width="620">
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

spec = SIDECAR                       # 23.0 x 48.4 in footprint, 27.0 in deck, 12U rack
cut_list(spec)                       # {1229.36: 4, 584.2: 2, 533.4: 6, 508.0: 5}
report = check_sidecar(spec)         # 10 design-rule checks (12 with the sim-rig bodies)
model = build_sidecar_assembly(spec) # sidecar + Torrent TG in the sim-rig world frame
estimate_mass_kg(spec)               # extrusions 60.6 + plexi 6.7 + Torrent 11.1 = 78.4 kg
```

## Dimensions

World frame = the `sim-rig` frame: **X** across (left = negative), **+Y
toward the pedals**, **+Z** up, origin at the rig's rear-left floor corner.

| Item | mm | inches |
|---|---|---|
| Sidecar frame (17 extrusions) | 584.2 W x 1229.36 D x 685.8 H | 23.0 x 48.4 x 27.0 |
| With plexiglass panels | 590.2 x 1232.36 x 685.8 | 23.24 x 48.52 x 27.0 |
| With the Torrent TG on the deck | 590.2 x 1232.36 x 927.8 | 23.24 x 48.52 x 36.53 |
| World placement | X -658.2..-68.0, Y 300.64..1533.0, Z 0..927.8 | - |
| Deck top (Z) | 685.8 | 27.0 |
| Clear width between long rails | 508.0 | 20.0 |
| Gap to the rig's left floor body | 25.0 | 0.98 |

## 1530 cut list (raw silver, 17 pieces, 11.83 m, ~60.6 kg)

| Length | Inches | Qty | Use |
|---:|---:|---:|---|
| 1229.36 mm | 48.4 | 4 | Long rails: bottom-left/right + top-left/right, 1.5" wide x 3.0" tall |
| 584.2 mm | 23.0 | 2 | Rack top crossbars, full width, flat (1.5" tall), under the top long rails |
| 533.4 mm | 21.0 | 6 | Verticals (1.5" wide x 3.0" deep): 2 front legs + 4 rack posts |
| 508.0 mm | 20.0 | 5 | Inner-width flat crossbars: 2 rack bottom crossbars, front bottom crossbar, front top tie, Torrent support crossbar |

The 4 long rails are the only 48.4" cuts; 97" stock cut in half minus 0.1"
kerf. **Corner overlap chosen for v0.1:** long rails run through, rack top
crossbars go full width underneath them, rack bottom and front deck crossbars
butt between the long rails, verticals butt between the members they sit on.
Alternative (verticals through the corners) is noted in the design notes.

## Rear server rack

| Item | Value |
|---|---|
| Units | **12U** (1U = 44.45 mm, 533.4 mm clear between flat rack rails) |
| Mounting columns | 465.1248 mm (18.312 in) EIA-310 spacing, centred on the width |
| Posts | 4 x 1530, 38.1 mm wide looking from the back x 76.2 mm deep x 533.4 mm tall; rear pair Y 0..76.2, front pair Y 533.4..609.6 |
| Flat rails | 38.1 mm (1.5 in) tall: bottom Z 0..38.1, top Z 571.5..609.6 |
| Clear opening | 427.0 mm between posts; 482.6 mm (19 in) panels span the posts and mount into their slots |
| Bay depth | 609.6 mm (24.0 in), open at the rear face for gear |
| Torrent gap | 45.76 mm between the rack front and the seated Torrent's rear face |

No rack gear is modelled yet - the bay is intentionally empty for this first
pass.

## Plexiglass panels (3 mm clear)

| Panel | Qty | Size | Holes |
|---|---:|---|---|
| Side (left + right, outside the long rails) | 2 | 1209.36 x 630 x 3 mm | 8 x Ø6.6 on the rail slots: Y 140/480/820/1160 x Z 57.15 / 628.65 mm |
| Front (on the front legs' faces) | 1 | 590.2 x 600 x 3 mm | 4 x Ø6.6: X 19.05 / 565.15 x Z 110 / 575 mm |

## Torrent TG on the deck

- `fractal-torrent` `VARIANTS["tg"]`: 544 x 242 x 530 mm, 4 mm tempered glass
  both sides, 11.1 kg, 122 solids.
- World bounding box **X -628.1..-98.1, Y 956.0..1500.0, Z 685.8..927.8**:
  530 mm across the deck (X), 544 mm along it (Y), 242 mm thick.
- Orientation: **right glass panel down, left glass panel up** (glass side
  pointing up); **top-panel controls / I/O strip at +X toward the rig**;
  **case rear at -Y, the sidecar rear**, so the PC **slides out the back**.
- Sits centred on the deck (27.1 mm side margins, 30 mm front margin),
  11.0 mm bearing on each top long rail plus the flush support crossbar and
  front tie underneath. Nothing on the sidecar rises above the deck, so the
  slide-out path is clear.
- Clear of the rig: **92.2 mm** under the left monitor arm, **128 mm** ahead
  of the left VESA plate, **40 mm** ahead of the pivot bolt.

## Fit checks

`check_sidecar(spec)` runs ten design-rule checks; with the real sim-rig
bodies (`rig_bboxes()`) it adds two more. All twelve pass for the default
spec (`exports/fit/sidecar-fit.json`):

`long_rails`, `deck_and_width`, `rack_19inch`, `monitor_arm_clearance`,
`rig_gap`, `torrent_seat`, `torrent_orientation`, `slide_out_path`,
`plexi_mounting`, `junctions_disjoint`, plus `rig_reference` (constants match
the live sim-rig: 91 solids, left floor body at X -43, left arm
X -624.7..-388.7 / Z 1020..1100, left VESA Y 619.9..828) and `rig_no_overlap`
(no sidecar part box overlaps any of the 91 rig body boxes).

## Design notes and open questions

See [`docs/SIDECAR_DESIGN.md`](docs/SIDECAR_DESIGN.md) for junctions,
clearances, mass estimate and the open items: corner overlap choice, deck
height (27.0 in), angle-aluminium slide rails (future), front bay use
(UPS/amp), rack gear presets, feet/levellers, cabling access.

## Repository layout

| Path | What it is |
|---|---|
| `src/sim_rig_sidecar/params.py` | Every dimension as data: `SidecarSpec` (`SIDECAR`), rig reference constants |
| `src/sim_rig_sidecar/frame.py` | 1530 layout, 17-piece cut list, placed frame instances |
| `src/sim_rig_sidecar/profiles.py` | 15-series 1530 simplified T-slot section |
| `src/sim_rig_sidecar/plexi.py` | 3 mm plexiglass panels and hole patterns |
| `src/sim_rig_sidecar/torrent_mount.py` | Torrent TG placement on the deck (world transform) |
| `src/sim_rig_sidecar/rig_reference.py` | Sim-rig reference bodies from pinned `sim-rig` |
| `src/sim_rig_sidecar/fit.py` | Fit, clearance, rack and mass checks |
| `src/sim_rig_sidecar/model.py` | Placed instances, unique parts, BOM |
| `src/sim_rig_sidecar/export.py` | Regenerates `exports/` |
| `tools/generate_viewer.py` | Writes `models/sim-rig-sidecar.glb` and `viewer.json` |
| `exports/` | `sidecar-frame.step`, `sim-rig-sidecar.step`, `parts/*.step` (25), `fit/sidecar-fit.json`, `bom.json`, `metrics.json`, viewer HTML |
| `docs/` | `index.html`, `SIDECAR_DESIGN.md`, images |
| `tests/` | 24 geometry, fit and viewer regression tests |

Exports are committed: the `CAD` workflow reruns `python -m
sim_rig_sidecar.export` and fails if the committed files drift. The `Pages`
workflow deploys `docs/`.

## Licensing

Mixed-license repository following Fortney Manufacturing LLC policy:

- Sidecar design, geometry source (`params.py`, `geom.py`, `profiles.py`,
  `frame.py`, `plexi.py`, `torrent_mount.py`, `fit.py`, `model.py`) and CAD
  outputs (`exports/`, `models/`): **CERN-OHL-S-2.0** (`LICENSE`,
  `LICENSES/CERN-OHL-S-2.0.txt`)
- Python software (`export.py`, `tools/`, `tests/`, workflows):
  **GPL-3.0-only** (`LICENSES/GPL-3.0-only.txt`)
- Documentation (`README.md`, `docs/SIDECAR_DESIGN.md`, policy documents):
  **CC-BY-SA-4.0** (`LICENSES/CC-BY-SA-4.0.txt`)

See [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
