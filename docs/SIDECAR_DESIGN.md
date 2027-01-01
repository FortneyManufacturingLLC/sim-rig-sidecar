<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar — design notes (concept v0.2)

Working concept: a 1530-extrusion sidecar that parks to the left of the
Fortney sim rig (`sim-rig` @ a689f7a), carries a 12U 19-inch server rack at
the back, has 3 mm clear plexiglass panels, and holds the Fractal Design
Torrent TG **inside the enclosure at the very top** - 1.5" below the top of
the frame so it slides out the front (the pedal end of the rig).

Units: millimetres (inch source values in brackets). World frame = the
`sim-rig` frame: **X** across (negative = left of the rig), **+Y toward the
pedals = front**, **+Z up**, origin at the rig's rear-left floor corner.
Sidecar local frame: X 0..width (0 = outer/left face), Y 0 = back face,
Y = length = front face, Z 0 = floor.

## What changed from v0.1

| Note | v0.2 change |
|---|---|
| "turn the PC 180 degrees; the pedal end is the front" | PC yawed/rolled 180 deg: rear (I/O) now faces **+Y, the front (pedal end)** and it slides out the **front**; top-panel controls still face the rig; left glass panel up |
| "verticals right in between the front/back beams ... nice rectangle ... 1.5 inch bezel all the way around" | New frame: front + back **end frames** (top/bottom flat horizontals 1.5" tall, full width + corner verticals 1.5" wide butted between them) give a clean 1.5" bezel when viewed from the front/back |
| "left/right beams in between the front/back ones at the very top/bottom" | The four 48.4" beams butt **between** the two end frames; overall length grew to 48.4" + 2 x 3.0" = **54.4"** |
| "put the PC INSIDE the enclosure, at the very top (1.5 inch from the very top)" | PC sits inside the frame: top at Z 647.7 = frame top 685.8 - 38.1; the front top horizontal is the 1.5" lip above it |
| (implied) PC must pass out the front | Width grew **23.0" -> 26.0"** so the 530 mm-wide PC clears the 1.5" front verticals by 27.1 mm each side; front opening 584.2 x 609.6 mm |
| (implied) PC needs support inside | Two provisional 2" x 2" x 1/8" aluminium angle slide rails bolted to the front end-frame verticals under the PC (own layer, easy to replace) |
| plexi | Side panels now 1361.76 mm long; the front panel is now a **lower front** panel only (Z 40..395) so the PC can slide out above it |

Overall size went from 584.2 x 1229.36 x 685.8 (23.0 x 48.4 x 27.0 in) to
**660.4 x 1381.76 x 685.8 mm (26.0 x 54.4 x 27.0 in)**; height is unchanged.

## Overall dimensions

| Item | mm | inches |
|---|---|---|
| Sidecar frame (20 extrusions) | **660.4 W x 1381.76 L x 685.8 H** | 26.0 x 54.4 x 27.0 |
| With plexi (3 mm proud each side + front) | 666.4 x 1384.76 x 685.8 | 26.24 x 54.52 x 27.0 |
| With the Torrent inside (PC top 647.7) | 666.4 x 1384.76 x 685.8 | 26.24 x 54.52 x 27.0 |
| World placement (sim-rig frame) | X -734.4..-68.0, Y 148.24..1533.0, Z 0..685.8 | - |
| Clear width between long rails / inside of end frames | **584.2** | 23.0 |
| Front opening (inside the front end frame) | 584.2 x 609.6 | 23.0 x 24.0 |

Vertical stack: bottom end-frame horizontals + bottom long rails Z 0..76.2
(horizontals 0..38.1, long rails 0..76.2) -> rack bottom rails Z 0..38.1 ->
rack posts Z 38.1..571.5 -> rack top rails Z 571.5..609.6 -> top long rails
Z 609.6..685.8; end-frame verticals Z 38.1..647.7 and top end-frame
horizontals Z 647.7..685.8. The PC top sits at Z 647.7, i.e. exactly under
the top horizontals.

## 1530 cut list (20 pieces, 14,620.24 mm = 14.62 m, ~75 kg)

| Length (mm) | Inches | Qty | Where |
|---:|---:|---:|---|
| 1229.36 | 48.4 | 4 | Left/right beams between the end frames: bottom-left, bottom-right, top-left, top-right (1.5" wide x 3.0" tall) |
| 660.4 | 26.0 | 6 | 4 end-frame horizontals (front/back x top/bottom; flat 1.5" tall x 3.0" deep) + 2 rack top rails (full width, flat 1.5" tall, directly under the top long beams) |
| 609.6 | 24.0 | 4 | End-frame corner verticals (front-left/right, back-left/right), 1.5" wide (X) x 3.0" deep (Y), butted between the end-frame horizontals |
| 533.4 | 21.0 | 4 | Rack posts at the 19" EIA hole columns, between the flat rack rails |
| 584.2 | 23.0 | 2 | Rack bottom rails, flat 1.5" tall, butted between the bottom long beams at the floor |

Total extrusion length 14,620.24 mm; at 5.13 kg/m (simplified 1899 mm2
section) about **74.96 kg** of aluminium.

## Junctions (v0.2 corner scheme)

```
FRONT / BACK VIEW (looking along Y)            SIDE VIEW (X = 0 plane, Y to the right = front)
   +----------------------------------+          +-------------------------------+   <- Z 685.8 top
   |   top horizontal 1.5" tall       |  <- Z H  | top long rail 48.4" (Z 609.6..685.8) |      +---- front end frame (Y L-76.2..L)
   +--+----------------------------+--+          |                                       |      |  top horizontal Z 647.7..685.8
   |v |                            |v |          |  (open top over the PC)              |      +-- front vertical Z 38.1..647.7
   |e |                            |e |          |   +-------------------------------+  |      |
   |r |   opening 584.2 x 609.6    |r |          |   | top long rail Z 609.6..685.8  |  |      |
   |t |   (PC 530 x 242 slides     |t |          |   +-------------------------------+  |
   |i |    out here)               |i |          | bottom long rail Z 0..76.2            |      +-- back end frame (Y 0..76.2)
   |c |                            |c |          +-------------------------------+       |
   |a |                            |a |             ^ 48.4" beams between the end frames ^
   |l |                            |l |             overall length = 76.2 + 1229.36 + 76.2 = 1381.76 (54.4")
   +--+----------------------------+--+
   |   bottom horizontal 1.5" tall    |
   +----------------------------------+
```

- **End frames**: verticals butt **between** the top and bottom horizontals
  (Z 38.1..647.7); the horizontals run the full 660.4 mm width. Seen from the
  front or the back this is a clean rectangle with a **1.5" bezel all the
  way around**.
- **Long beams**: the four 48.4" beams butt **between the front and back end
  frames** (local Y 76.2..1305.56). At each end a beam's 38.1 x 76.2 end face
  lands on the inner face of the end frame, half on the horizontal and half
  on the vertical.
- **Rack top rails** (full width 660.4) sit under the top long beams at
  Z 571.5..609.6, at local Y 76.2..152.4 (rear) and 609.6..685.8 (front of
  the rack bay); their rear faces bear on the back end-frame verticals.
- **Rack bottom rails** (584.2) butt between the bottom long beams at the
  same Y positions, Z 0..38.1.
- **Rack posts** stand on the bottom rails and carry the top rails.

## Rear server rack (12U, 19-inch, 24-inch deep)

| Item | Value |
|---|---|
| Units | 12U (1U = 44.45 mm) = 533.4 mm between the flat rack rails |
| Hole columns | 465.1248 mm (18.312 in) apart, centred: local X 97.638 / 562.762 mm |
| Posts | 4 x 1530, 38.1 mm wide (seen from the back) x 76.2 mm deep x 533.4 mm; rear pair Y 76.2..152.4, front pair Y 609.6..685.8; Z 38.1..571.5 |
| Clear between posts | 427.02 mm; 482.6 mm (19 in) panels span the posts and land their ears on the post faces |
| Post outer span | 503.2 mm, inside the 584.2 mm clear width (40.5 mm each side) |
| Flat rails | 38.1 mm (1.5 in) tall: bottom Z 0..38.1, top Z 571.5..609.6 |
| Rack bay | local Y 76.2..685.8 = 609.6 mm (24.0 in) deep |
| Back opening | 584.2 x 609.6 mm through the back end frame (gear enters from the back) |
| Gap to the PC | 75.76 mm (rack front 685.8, PC inner end 761.56) |
| Mounting | 1/4"-20 / M6 T-nuts or rack studs in the post slots; no drilling |

No rack equipment is modelled yet.

## Plexiglass panels (3 mm clear acrylic)

| Panel | Qty | Size (mm) | Position | Holes |
|---|---:|---|---|---|
| Side | 2 | 1361.76 x 630 x 3 (Y 20..1381.76, Z 30..660) | Outside faces of the long rails: X -3..0 and X 660.4..663.4 | 8 x Ø6.6: Y 150 / 500 / 850 / 1200 on the long-rail slots Z 57.15 (bottom rail upper slot) and Z 628.65 (top rail lower slot) |
| Lower front | 1 | 666.4 x 355 x 3 (X -3..663.4, Z 40..395) | Front faces of the front end-frame verticals, Y 1381.76..1384.76 | 4 x Ø6.6: X 19.05 / 641.35 (vertical slot centres), Z 110 / 330 |

The lower front panel's top edge (395) stays 10.7 mm below the PC underside
(405.7) so the PC slides out above it. Top and back stay open.

## Torrent TG inside at the top

- Variant: `fractal-torrent` `VARIANTS["tg"]` (4 mm tempered glass both
  sides, 11.1 kg), 122 solids.
- World box: **X -666.2..-136.2, Y 909.8..1453.8, Z 405.7..647.7** (local
  X 65.2..595.2, Y 761.56..1305.56, Z 405.7..647.7).
- **1.5" below the top**: Z top 647.7 = frame top 685.8 - 38.1. The 1.5"
  front top horizontal at Z 647.7..685.8 is the lip it passes under.
- Orientation (v0.2): case x -> world -Z (left glass panel up, right panel on
  the rails), case y -> world +Y (rear I/O at the front, pedal end), case z ->
  world +X (top-panel controls face the rig).
- Slide-out: front opening 584.2 wide x 609.6 tall; PC 530 wide passes with
  27.1 mm each side, flush under the top bezel (0 mm nominal clearance -
  allow 1-2 mm shim in the real build); the forward sweep is clear of frame
  and plexi. The rack-side gap gives the PC's front grille 75.76 mm.
- Slide rails (provisional): two 2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm)
  aluminium angle rails, 620 mm long, local Y 740..1360. Top flange face at
  Z 405.7 = PC underside; bearing 23.7 mm under each long edge of the PC
  (flanges reach to X 88.9 and 571.5). The front 54.4 mm of each rail lies
  flat on the inner face of a front end-frame vertical (X 38.1..41.275 and
  619.125..622.3, Z 354.9..402.525) for two bolts each. The rails are their
  own part key (`slide-rail-angle-2x2x1-8-620`) and viewer layer
  (`slide_rails`).

## Clearances to the sim rig

| Item | Value |
|---|---|
| Rig reference | `sim-rig` @ a689f7af4d9314f2658df5bb32a210ffe03ab1f9, 91 solids, envelope X -624.7..1204.7, Y 0..1530, Z 0..1210 |
| Rig left floor body | X -43..-40, Z 0..760 |
| Sidecar right face | X = -68.0; gap 25.0 mm |
| Sidecar top vs left monitor hardware | frame top 685.8 vs VESA plate bottom 950.0 -> 264.2 mm; vs arm underside 1020.0 -> 334.2 mm; PC top 647.7 is 302.3 mm below the VESA plate |
| Overlap test | none: 26 sidecar part boxes vs 91 rig body boxes, 0.5 mm tolerance |

The PC no longer sits under the left monitor arm, so deck height is now set
only by the 12U stack (previously the arm clearance was the limit).

## Mass estimate (planning only)

| Part | kg |
|---|---:|
| 1530 extrusions (14.62 m at 5.13 kg/m, simplified section) | 74.96 |
| Plexiglass (PMMA 1.19 g/cm3, 3 mm: 2 sides + lower front) | 6.97 |
| Aluminium angle slide rails (2 x 312.5 mm2 x 620 mm, 2.70 g/cm3) | 1.05 |
| Sidecar subtotal | 82.98 |
| Torrent TG | 11.10 |
| **Total** | **94.08** |

## Open questions / next steps

1. **Frame size** - widened 23.0 -> 26.0 in and lengthened 48.4 -> 54.4 in
   (overall) as a consequence of the new corner scheme and the PC sliding out
   the front. Confirm.
2. **Slide rails** - 2" x 2" x 1/8" angle, 620 mm, bolted to the front
   verticals, is a placeholder. Alternatives: full-length rails (740..1360
   cantilever is long; a rear support bracket on the rack top rails could
   help), drawer slides, or a shallow tray.
3. **PC top clearance** - 1.5" is the exact nominal lip; slide rails under
   the PC should leave 1-2 mm running clearance (lower the rails 1.6 mm).
4. **Rack gear** - 12U bay is empty; add switch / PDU / UPS / server presets.
5. **Front bay under the PC** - now the space below the PC at the front is
   open floor-to-PC inside the frame; could take a shelf or UPS.
6. **Feet / levellers** - sits directly on the bottom extrusions.
7. **Rig-side plexi** - right side panel is 25 mm from the rig; confirm cable
   access from the rig.
