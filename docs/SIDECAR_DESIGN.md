<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar — design notes (concept v0.1)

Working concept: a 1530-extrusion sidecar that parks to the left of the
Fortney sim rig (`sim-rig` @ a689f7a), carries a 12U 19-inch server rack at
the rear, has 3 mm clear plexiglass panels, and holds the Fractal Design
Torrent TG on its top deck at the front.

Units: millimetres (inch source values in brackets). World frame = the
`sim-rig` frame: **X** across (negative = left of the rig), **+Y toward the
pedals**, **+Z up**, origin at the rig's rear-left floor corner.

## What the brief asked for

| Brief | v0.1 answer |
|---|---|
| 15-series 1530 extrusion, raw silver | Simplified 1530 section (38.1 x 76.2 mm, 6 T-slots, Ø12.7 bore, 4 corner voids), 17 cuts, raw-silver material |
| "four front to back extrusions ... 48.4 in long, oriented 1.5 wide and 3 tall" | 4 long rails, 1229.36 mm (48.4 in = 97 in cut in half minus 0.1 in kerf), 38.1 mm wide (X) x 76.2 mm tall (Z): bottom-left/right and top-left/right, running the full length |
| "rear is a server rack ... top and bottoms 1.5 in tall, verticals 1.5 in wide looking from the back" | 4 rack posts 38.1 (X) x 76.2 (Y) x 533.4 (Z) mm at the 19-inch EIA hole columns (465.12 mm apart); flat top and bottom rack crossbars 38.1 mm tall (1.5 in) and 76.2 mm deep; 12U of clear space; 609.6 mm (24 in) deep bay |
| "not sure where the corner overlap should be yet" | Long rails run through every corner; rack top crossbars are full width (584.2 mm) directly under the top long rails; rack bottom crossbars and all front deck crossbars butt between the long rails; verticals butt between the bottom/top members they sit on (see "Junctions") |
| plexiglass panels and stuff | 3 mm clear acrylic: outer left + right side panels (1209.36 x 630 mm, 8 holes each) and a front panel (590.2 x 600 mm, 4 holes), bolted into the 1530 T-slot rows |
| Torrent at the front on the very top, glass side panel up, slide out the back, top controls face the rig, PC back at the sidecar back | Torrent TG (fractal-torrent @ 39f40fe) on the deck at the front: right glass panel down, left glass panel up, case top/I/O controls at +X (toward the rig), case rear at -Y (sidecar rear); slides out the back on the top long rails |
| sits to the left of the sim rig | Sidecar right face at world X = -68 mm, 25 mm clear of the rig's leftmost low-level body (X = -43); front face flush with the rig front uprights at Y = 1530 |

## Overall dimensions

| Item | mm | inches |
|---|---|---|
| Sidecar frame (extrusions) | 584.2 W x 1229.36 D x 685.8 H | 23.0 x 48.4 x 27.0 |
| With plexi (3 mm proud each side + front) | 590.2 x 1232.36 x 685.8 | 23.24 x 48.52 x 27.0 |
| With the Torrent TG on the deck | 590.2 x 1232.36 x 927.8 | 23.24 x 48.52 x 36.53 |
| World placement (sim-rig frame) | X -658.2..-68.0, Y 300.64..1533.0, Z 0..927.8 | - |
| Deck top (top of the top long rails) | Z = 685.8 | 27.0 |
| Clear width between the long rails | 508.0 | 20.0 |

Vertical stack: bottom long rails Z 0..76.2 -> rack bottom crossbars Z 0..38.1
(and front bottom crossbar) -> verticals Z 38.1..571.5 (rack posts) and
Z 76.2..609.6 (front legs, same 533.4 mm cut length) -> rack top crossbars
Z 571.5..609.6 -> top long rails Z 609.6..685.8.

## 1530 cut list (17 pieces, 11,826.24 mm = 11.83 m, ~60.6 kg)

| Length (mm) | Inches | Qty | Where |
|---:|---:|---:|---|
| 1229.36 | 48.4 | 4 | Long rails: bottom-left, bottom-right, top-left, top-right (1.5" wide x 3.0" tall) |
| 584.2 | 23.0 | 2 | Rack top crossbars (full width, flat 1.5" tall), under the top long rails, rear and front of the rack bay |
| 533.4 | 21.0 | 6 | Verticals: 2 front legs (outer side planes, Y 1153.16..1229.36) + 4 rack posts (rear pair Y 0..76.2, front pair Y 533.4..609.6) |
| 508.0 | 20.0 | 5 | Inner-width flat crossbars: 2 rack bottom crossbars (Y 0..76.2 and 533.4..609.6), front bottom crossbar (Y 1153.16..1229.36, Z 0..38.1), front top tie (Y 1153.16..1229.36, Z 647.7..685.8), Torrent support crossbar (Y 685.36..761.56, Z 647.7..685.8) |

Total extrusion length 11,826.24 mm. With the simplified section (1899 mm²,
5.13 kg/m) that is ~60.6 kg of aluminium - a heavy sidecar, driven mostly by
the four 48.4" long 1530 rails. The cut list is data: `frame.cut_list()`.

## Junctions (the corner-overlap question)

```
rear view (looking forward, +Y)                    side view (X = 0 plane)
                                                     top long rail  ==========   Z 609.6..685.8
  +---------+---------------------+---------+            (through, 48.4")
  | top rail|   top crossbar      | top rail|        front leg  ||   front tie + Torrent bar (flush deck)
  | (end)   |  Z 571.5..609.6     | (end)   |                     ||
  +---------+---------------------+---------+        bottom long rail ======== Z 0..76.2 (through, 48.4")
  | post    |                     | post    |        rack bay at rear (left in local Y = 0)
  | Z 38.1..571.5 (1.5" wide)     |         |
  +---------+---------------------+---------+
  | bottom rail | bottom crossbar | bottom rail |
  +---------+---------------------+---------+
```

- **Long rails through**: the four 48.4" rails are continuous through the
  rear corners and the front corners.
- **Rack top crossbars** (584.2 mm) are full-width and sit directly under the
  top long rails at Z 571.5..609.6, so the top rails rest on them.
- **Rack bottom crossbars** (508.0 mm) butt between the bottom long rails on
  the floor, Z 0..38.1 (they share the corner lanes with the 3"-tall bottom
  rails, which run through).
- **Verticals** butt between the members above and below them: rack posts
  Z 38.1..571.5; front legs Z 76.2..609.6 (same 533.4 mm cut).
- **Front deck crossbars** (front bottom, front top tie, Torrent support) butt
  between the long rails; the two deck-level bars are flush with the deck top
  at Z 685.8.
- Alternative to consider later: verticals through the corners (posts
  full height, top/bottom rails butting between them) - heavier at the
  corners, different fastener access.

## Rear server rack (12U, 19-inch, 24-inch deep)

| Item | Value |
|---|---|
| Rack units | 12U (1U = 44.45 mm) = 533.4 mm clear vertical space between the flat rack rails |
| Mounting columns | 465.1248 mm (18.312 in) apart, centred on the sidecar width (X = 59.54 / 524.66 mm) |
| Posts | 4 x 1530, 38.1 mm wide (seen from the back) x 76.2 mm deep x 533.4 mm; rear pair Y 0..76.2, front pair Y 533.4..609.6 |
| Clear opening between posts | 427.02 mm; a 482.6 mm (19 in) front panel spans across the posts and its ears land on the rear faces / slots |
| Post outer span | 503.2 mm, inside the 508.0 mm clear width between the long rails (2.4 mm each side) |
| Flat rails | 38.1 mm (1.5 in) tall: bottom Z 0..38.1, top Z 571.5..609.6 |
| Bay depth | 609.6 mm (24.0 in) overall; gear is inserted from the rear (-Y) face at local Y = 0 |
| Mounting | 1/4"-20 or M6 T-nuts / rack studs in the post slots; no holes are drilled in the posts |
| Gap to Torrent | 45.76 mm between the rack front and the seated Torrent's rear face |

No rack equipment is modelled yet; the bay is empty so gear can be added as
presets (switch, PDU, UPS, servers) later. Rack top crossbars leave the bay
roof at Z 609.6, i.e. 76.2 mm below the deck - a natural cable well behind
the Torrent.

## Plexiglass panels (3 mm clear acrylic)

| Panel | Qty | Size (mm) | Position | Holes |
|---|---:|---|---|---|
| Side panels | 2 | 1209.36 x 630 x 3 (Y 20..1229.36, Z 30..660) | Outside faces of the long rails: X -3..0 and X 584.2..587.2 | 8 x Ø6.6 each: Y 140 / 480 / 820 / 1160 on the rail slot rows Z 57.15 (bottom rail upper slot) and Z 628.65 (top rail lower slot) |
| Front panel | 1 | 590.2 x 600 x 3 (X -3..587.2, Z 40..640) | On the front faces of the front legs, Y 1229.36..1232.36 | 4 x Ø6.6: X 19.05 / 565.15 (front leg slot centres), Z 110 / 575 |

The rear rack face stays open for equipment. The plexi skin closes the front
bay under the Torrent and both sides of the whole sidecar. The shared
hardware-viewer renders the panels as glossy tinted sheets (glTF BLEND,
alpha 0.32); other glTF viewers blend them translucently.

## Torrent TG deck

- Variant: `fractal-torrent` `VARIANTS["tg"]` (4 mm tempered glass both
  sides, 11.1 kg), 122 solids.
- Placement: origin world (-628.1, 1500.0, 685.8); bounding box
  X -628.1..-98.1, Y 956.0..1500.0, Z 685.8..927.8.
- Orientation: case +Z (top panel / I/O controls) -> world +X (toward the
  rig); case +Y (rear I/O) -> world -Y (sidecar rear); case +X (right side
  panel) -> world +Z (up). The right glass panel is up (glass side pointing
  up), the left glass panel rests on the deck.
- On the deck: 530 mm (case height) across X, 544 mm (depth) along Y, 242 mm
  (width) thick. It is centred across the 584.2 mm width (27.1 mm each side),
  30 mm back from the front edge, 45.76 mm ahead of the rack bay.
- Support: 11.0 mm bearing on each top long rail, plus the Torrent support
  crossbar and the front top tie flush with the deck under the front/rear
  ends. The Torrent support crossbar rear edge is 30 mm ahead of the PC's
  rear edge.
- Slide-out: nothing on the sidecar rises above the deck; the top long rails
  run the full 1229.36 mm, so the Torrent slides out the back (-Y) at deck
  level. Angle-aluminium slide rails are a future addition - intended to bolt
  on top of the two top long rails (raising the PC by the angle height) and
  guide the case along Y.
- Clearances to the rig: 92.2 mm between the Torrent top (Z 927.8) and the
  underside of the left monitor arm (Z 1020.0); 128.0 mm between the Torrent
  rear face (Y 956) and the left VESA plate (Y 828.0); 40.0 mm to the left
  monitor pivot bolt (Y 916).

## Clearances to the sim rig

| Item | Value |
|---|---|
| Rig reference | `sim-rig` @ a689f7af4d9314f2658df5bb32a210ffe03ab1f9, 91 solids, envelope X -624.7..1204.7, Y 0..1530, Z 0..1210 |
| Rig left floor body | plexi-vertical-left-outer X -43..-40, Z 0..760 |
| Sidecar right face | X = -68.0 (includes the 3 mm right plexi); gap = 25.0 mm |
| Left monitor arm | X -624.7..-388.7, Y 447.4..1006.1, Z 1020.0..1100.0 (92.2 mm above the Torrent) |
| Left VESA plate | X -523.8..-444.8, Y 619.9..828.0, Z 950..1170 (behind the Torrent in Y) |
| Overlap test | none: 21 sidecar part boxes vs 91 rig body boxes, 0.5 mm tolerance |

## Mass estimate (planning only)

| Part | kg |
|---|---:|
| 1530 extrusions (11.83 m at 5.13 kg/m, simplified section) | 60.64 |
| Plexiglass (PMMA 1.19 g/cm3, 3 mm) | 6.70 |
| Sidecar subtotal | 67.34 |
| Torrent TG | 11.10 |
| **Total** | **78.44** |

## Open questions / next steps

1. **Corner overlap** - v0.1 uses long rails through + full-width rack top
   crossbars. Confirm or switch to verticals-through.
2. **Deck height 27.0 in** - driven by 12U + flat rails + 3" top rails; gives
   92 mm under the left monitor arm and puts the PC's controls at about
   Z 900..928 mm. Could go taller if the sidecar moves further left, or add U.
3. **Slide rails** - angle aluminium stock on top of the top long rails, with
   front stops; not modelled yet.
4. **Front bay** - the enclosed space under the deck ahead of the rack is
   currently empty (future UPS / amp / shelf).
5. **Rack gear presets** - 1U/2U switch, PDU, UPS, servers to be modelled in
   the 12U bay (cable pass between rack top and deck).
6. **Feet / levellers** - sidecar sits on the 1530 rails; no pads or casters
   modelled yet.
7. **Rig-side panel** - right plexi sits 25 mm from the rig; confirm access
   for cabling from the rig.
