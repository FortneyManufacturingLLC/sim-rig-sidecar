<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar - design notes (concept v0.5)

Working concept: a 24" wide 1530-extrusion sidecar that holds the Fractal
Design Torrent TG inside at the top and a 12U 19-inch server rack at the back.
The rack hangs off a flat **laser-cut rear rack plate** (EIA square holes cut
straight into the plate), and cheap **2" x 2" x 1/8" aluminium angle shelf
rails** carry each server.  It parks to the left of the Fortney sim rig
(`sim-rig` @ b6874ac, with the eRacing-Lab RS ULTIMATE Gen 2 motion platform
and 3-monitor array).

Units: millimetres (inch source values in brackets). World frame = the
`sim-rig` frame: **X** across (negative = left of the rig), **+Y toward the
pedals = front**, **+Z up**, origin at the rig's rear-left base-frame corner.
The room floor is the bottom of the RS ULTIMATE platform, world **Z = -220**.
Sidecar local frame: X 0..width (0 = outer/left face), Y 0 = back face of the
1530 frame (the rear rack plate is at Y -3.175..0), Y = length = front face,
Z 0 = floor (world Z -220).

## What changed from v0.4

| Note | v0.5 change |
|---|---|
| "make the left/right's 24 inch ... standard 24 inch piece of stock for the table top ... cut list is easier" | Frame width 23.5" -> **24.0" (609.6 mm)**; end-frame horizontals 609.6 mm, same as the 24.0" corner verticals -> **8 x 24.0"** pieces; with the 4 x 48.4" beams that is two lengths until the mid uprights add a third (21.0").  A standard 24" wide board now sits on the frame as a table top. Clear opening between the uprights 520.7 -> **533.4 mm (21.0")**; PC (footless, 514 mm) clearance 3.35 -> **9.7 mm** each side |
| "one more set of uprights 21 tall each that sit half way across for all our server/pc rails to bolt to" | **Two 21.0" (533.4 mm) mid uprights** at Y centred on 690.88 (Y 652.78..728.98), X 0..38.1 and 571.5..609.6, butted between the bottom long beams (top Z 76.2) and top long beams (underside Z 609.6) - exactly 12U tall.  Inner faces X 38.1 / 571.5 are the mid bolt station: shelf rails and PC slide rails bolt there with 76.2 mm overlap.  **PC slide rails lengthened 544 -> 728.98 mm (28.7")** to run from the mid uprights' rear face to the front face |
| "get rid of your current server angle things" | The four vertical 2" x 2" x 1/8" angle rack rails of v0.4 are removed |
| "on the rear I want flat laser cut plate ... only be left and right ... a few inches wide" | **Two narrow 1/8" aluminium laser-cut rear rack plate strips**, each **3-1/8" (79.375 mm) wide x 27.0" (685.8 mm) tall** (full frame height), bolted onto the back face of the rear end frame: left strip X 0..79.375, right strip X 530.225..609.6.  Nothing spans the top or bottom between them: **clear opening 450.85 mm (17.75") full height**.  Each strip carries **36 square 9.5 mm cage-nut holes** (3 per U per column, 72 total) at the EIA hole columns (local X 72.2376 / 537.3624) and **6 x O6.6 mounting holes** (4 into the rear corner upright, 1 each into the bottom/top horizontals) |
| "front/back is where we will put angle stock to serve as dirt cheap server rails ... basically shelfs" | **Provisional angle-stock shelf rails**: two 2" x 2" x 1/8" aluminium angles (same stock as the PC slides), 54.4" long, running front-to-back at X 38.1..88.9 / 520.7..571.5 and bolted to the **rear end-frame verticals, the mid uprights and the front end-frame verticals** (76.2 mm overlap each).  One pair is modelled as a placeholder shelf with its top face at the bottom of U1 (Z 120.65) |

## Overall dimensions

| Item | mm | inches |
|---|---|---|
| Sidecar frame (14 extrusions) | **609.6 W x 1381.76 L x 685.8 H** | 24.0 x 54.4 x 27.0 |
| Clear width between the uprights | **533.4** | 21.0 |
| With plexi (3 mm proud each side + front) and rear plate (3.175 mm proud at the back) | 615.6 x 1387.935 x 685.8 | 24.24 x 54.64 x 27.0 |
| With the Torrent inside (PC top 647.7 local) | same | same |
| World placement (frame) | X -948.1..-338.5, Y 148.24..1530.0, Z -220.0..465.8 | - |
| World placement (with plexi + rack plate) | X -951.1..-335.5, Y 145.065..1533.0, Z -220.0..465.8 | - |
| Front opening (inside the front end frame) | 533.4 x 609.6 | 21.0 x 24.0 |

Vertical stack (local Z): bottom end-frame horizontals 0..38.1, bottom long
beams 0..76.2 -> rack space (rack plate opening / mid uprights) 76.2..609.6 =
12U -> top long beams 609.6..685.8; top end-frame horizontals 647.7..685.8;
corner verticals 38.1..647.7; PC top at Z 647.7 (1.5" below the top).

```
WIDTH (front view).  609.6 mm = 24.0 in
 0.0        38.1                       571.5       609.6
 |<- 1.5" 1530 ->|                        |<- 1.5" 1530 ->|
 |  corner/mid   |  9.7 [ Torrent 514 ] 9.7 | corner/mid  |
 |               |<47.8      (feet off)  561.8>|             |
                 |<--------- 533.4 clear --------->|
                 |  rack plate opening: 79.8..529.8 (450.0) |
                 |  EIA columns: 72.2376 / 537.3624        |
```

### Width / clearance notes

- 533.4 mm clear opening = 21.0": the footless Torrent (514 mm across) has
  **9.7 mm each side**; with the feet on (530 mm) it would have 1.7 mm each
  side (below our 3 mm rule but physically fits).  The 24.0" outside width is
  a standard stock/table-top size.
- The 19" rack panel (482.6 mm) fits through the 533.4 mm back opening with
  25.4 mm each side; its chassis uses the 450.0 mm plate opening.

## 1530 cut list (14 pieces, 10,861.04 mm = 10.861 m, ~55.7 kg)

| Length (mm) | Inches | Qty | Where |
|---:|---:|---:|---|
| 1229.36 | 48.4 | 4 | Left/right beams between the end frames: bottom-left, bottom-right, top-left, top-right (1.5" wide x 3.0" tall); also the rack's top/bottom rails |
| 609.6 | 24.0 | 8 | 4 end-frame horizontals (front/back x top/bottom; flat 1.5" tall x 3.0" deep) + 4 end-frame corner verticals (1.5" wide x 3.0" deep), same stock length |
| 533.4 | 21.0 | 2 | Mid uprights: left + right at Y 652.78..728.98, X 0..38.1 / 571.5..609.6, Z 76.2..609.6 (butted between the bottom/top long beams, 12U tall) |

Total extrusion length **10,861.04 mm**; at 5.13 kg/m (simplified 1899 mm2
section) about **55.69 kg** of aluminium.  No 1530 rack members.

## Junctions

```
FRONT / BACK VIEW (looking along Y)            SIDE VIEW (X = 0 plane, Y to the right = front)
   +------------------------------+              +-------------------------------+   <- Z 685.8 top
   |  top horizontal 1.5" tall    |  <- Z H      | top long rail 48.4" (Z 609.6..685.8) |      +---- front end frame (Y L-76.2..L)
   +--+----------------------+--+                |                                       |      |  top horizontal Z 647.7..685.8
   |v |                      |v |                |  (mid uprights at Y 652.78..728.98)  |      +-- front vertical Z 38.1..647.7
   |e |   opening 533.4 x    |e |                |   +-------------------------------+  |      |
   |r |   609.6 (PC 514 wide |r |                |   | top long rail Z 609.6..685.8  |  |      |
   |t |   slides out here)   |t |                |   +-------------------------------+  |
   |i |                      |i |                | bottom long rail Z 0..76.2            |      +-- back end frame (Y 0..76.2)
   |c |                      |c |                +-------------------------------+       |
   |a |                      |a |                   ^ 48.4" beams between the end frames ^
   |l |                      |l |                   overall length = 76.2 + 1229.36 + 76.2 = 1381.76 (54.4")
   +--+----------------------+--+
   |  bottom horizontal 1.5" tall |
   +------------------------------+
```

- **End frames**: verticals butt **between** the top and bottom horizontals
  (Z 38.1..647.7); the horizontals run the full 609.6 mm width -> 1.5" bezel
  all the way around from front/back.
- **Long beams**: four 48.4" beams butt **between the front and back end
  frames** (local Y 76.2..1305.56): bottom beams top face Z 76.2, top beams
  underside Z 609.6 -> exactly 533.4 mm = 12U.
- **Mid uprights**: two 21.0" verticals at Y 652.78..728.98 (centre 690.88 =
  half the frame length), X lanes 0..38.1 / 571.5..609.6, Z 76.2..609.6:
  butted between the long beams, 12U tall.  Inner faces X 38.1 / 571.5 carry
  the shelf rails and PC slide rails.
- **Rack plate**: on the back face of the rear end frame, Y -3.175..0.

## Rear rack (12U, 19-inch, laser-cut plate + angle shelves)

### Laser-cut rear rack plate strips (left + right only)

| Item | Value |
|---|---|
| Part | `rack-plate-strip-79.375x685.8x3.175` (one part, qty 2), 1/8" (3.175 mm) aluminium, raw silver |
| Strip size | **79.375 x 685.8 mm** each (3-1/8" wide x 27.0" tall = full frame height); 6 mm corner radius |
| Position | Bolted onto the back face of the rear end frame: local Y **-3.175..0**; left strip **X 0..79.375**, right strip **X 530.225..609.6**.  Nothing spans across the top or bottom between them |
| Clear opening | **450.85 mm (17.75")** between the strips, full height - the standard 19" rack opening (minimum 450.0 mm) |
| Mounting holes (6 x O6.6 per strip) | On the 1530 slot centres of the members behind the strip, at X **19.05 / 590.55**: Z **19.05** (bottom horizontal), **150 / 300 / 450 / 600** (rear corner upright), **666.75** (top horizontal) -> 12 holes total |
| EIA square cage-nut holes | **36 per strip** (72 total): 9.5 x 9.5 mm, R1.2 corners, 3 per U per column |
| Hole columns | 465.1248 mm (18.312 in) apart, centred: local X **72.2376 / 537.3624**; 7.1374 mm from the strip's inboard edge to the hole centre, leaving 2.39 mm of strip inboard of the 9.5 mm hole (67.49 mm outboard) |
| Hole Z pattern | Z = 76.2 + u x 44.45 + 6.35 / 22.225 / 38.1 mm for u = 0..11 (first hole 82.55, last 603.25), symmetric about mid-height |
| Usable rack depth | Mounting face Y -3.175 to PC inner face Y 837.76 = **840.935 mm (33.11")**; frame bay behind the strips 761.56 mm (30.0") |
| Back opening in the frame | 533.4 x 609.6 mm; 19" panel 482.6 mm fits with 25.4 mm each side and overlaps the strips (panel edge X 63.5..546.1) |
| Mass | ~0.87 kg for the pair (2 x 0.051 m2 net strip area x 3.175 mm x 2.70 g/cm3) |

A 19" server's ears sit against the strips' rear face at Y -3.175, holes on
the 465.1248 mm columns; its chassis (up to 450.85 mm wide) passes between
the strips into the bay.  Two narrow strips keep the laser-cut bill small and
still carry all 12U of holes, so no separate rack rails are needed.

### Angle-stock server shelf rails (provisional)

| Item | Value |
|---|---|
| Part | `shelf-rail-angle-2x2x1-8-1381.76`, 2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm) aluminium angle, raw silver - same stock as the PC slide rails |
| Length | **1381.76 mm (54.4")**, Y **0..1381.76** (plate inner face to the frame front face) |
| X lanes | Left X **38.1..88.9** (vertical leg 38.1..41.275 against the uprights' inner faces), right X **520.7..571.5** |
| Z (modelled pair) | Shelf top face **Z 120.65** = bottom of U1 (76.2 + 44.45) - the lowest full 2" angle shelf that clears the bottom end-frame horizontals (Z 0..38.1); flange Z 117.475..120.65, vertical leg Z 69.85..117.475 |
| Bolting | Rear end-frame verticals (Y 0..76.2), **mid uprights** (Y 652.78..728.98) and front end-frame verticals (Y 1305.56..1381.76): 76.2 mm overlap each |
| Capacity | 9.525 mm bearing under each bottom edge of a chassis filling the opening between the strips (opening edges at X 79.375 / 530.225; flanges reach to 88.9 / 520.7) |
| Mass | ~2.33 kg for the pair (~1.17 kg each) |

One provisional pair is modelled at U1; add one pair per server at its U
height (bolt to the uprights' inner faces).  For shelves at U6/U7 note the PC
slide rails' rear overhang in the rack bay (below).

## Plexiglass panels (3 mm clear acrylic)

| Panel | Qty | Size (mm) | Position | Holes |
|---|---:|---|---|---|
| Side | 2 | 1361.76 x 630 x 3 (Y 20..1381.76, Z 30..660) | Outside faces of the long rails: X -3..0 and X 609.6..612.6 | 8 x O6.6: Y 150 / 500 / 850 / 1200 on the long-rail slots Z 57.15 (bottom rail upper slot) and Z 628.65 (top rail lower slot) |
| Lower front | 1 | **615.6 x 355 x 3** (X -3..612.6, Z 40..395) | Front faces of the front end-frame verticals, Y 1381.76..1384.76 | 4 x O6.6: X 19.05 / 590.55 (vertical slot centres), Z 110 / 330 |

The lower front panel's top edge (395) stays 10.7 mm below the PC underside
(405.7) so the PC slides out above it.  Top and back stay open.

## Torrent TG inside at the top, flush with the front, feet removed

- Variant: `fractal-torrent` `VARIANTS["tg"]` (4 mm tempered glass both
  sides, 11.1 kg) with the 4 `foot` bodies omitted (`pc_feet_installed =
  False`); 23 bodies / 118 solids in the assembly.
- Local box: **X 47.8..561.8, Y 837.76..1381.76, Z 405.7..647.7**.
  World box: **X -900.3..-386.3, Y 986.0..1530.0, Z 185.7..427.7**.
  Across X: **514 mm** = case z 16..530 (front grille lowest point to top
  lid; the case-frame origin z = 0 is 16 mm outboard of the PC's left face).
- **1.5" below the top**: local Z top 647.7 = frame top 685.8 - 38.1.
- **Flush with the front**: case rear (I/O) face at local Y 1381.76 = the
  sidecar front face; the front top horizontal (Y 1305.56..1381.76,
  Z 647.7..685.8) is the 1.5" lip it passes under.
- Orientation: case x -> world -Z (left glass panel up, right panel on the
  rails), case y -> world +Y (rear I/O at the front, pedal end), case z ->
  world +X (top-panel controls face the rig).
- Slide-out: front opening 533.4 wide x 609.6 tall; the 514 mm-wide PC passes
  with **9.7 mm each side**, flush under the top bezel (0 mm nominal
  clearance - allow 1-2 mm shim in the real build); forward sweep is clear of
  frame and plexi.  The rack bay starts flush at the PC's inner face
  (Y 837.76).
- Slide rails: two 2" x 2" x 1/8" angle rails, **728.98 mm (28.7") long**,
  local Y **652.78..1381.76** - from the rear face of the mid uprights to the
  front face; top flange face at Z 405.7 = PC underside; bearing **41.1 mm**
  under each long edge (flanges reach to X 88.9 and 520.7).  The rail lies
  flat on the inner faces of the mid uprights (Y 652.78..728.98) and the
  front end-frame verticals (Y 1305.56..1381.76) - **76.2 mm overlap each**
  for bolting.  Own part key (`slide-rail-angle-2x2x1-8-728.98`) and viewer
  layer (`slide_rails`).  The rear 185.1 mm (Y 652.78..837.76) projects into
  the rack bay at Z 354.9..405.7: rack gear at U6/U7 deeper than ~656 mm from
  the plate mounting face would meet the rails.

## Rig motion and swept clearance

Reference: `sim-rig` @ b6874ac (85 rig bodies + 42 RS ULTIMATE bottom-assembly
solids + 4 vertical actuators + 12 LG 27GP83B-B monitor solids = 143 solids,
envelope X -580.73..1160.73, Y 0..1530, Z -220..1242.4).  Motion kinematics
mirror `rs-ultimate` @ b7fad8a (`tools/motion.js`), implemented in
`sim_rig_sidecar/motion.py`.

| Actuators (RS ULTIMATE Gen 2) | Geometry |
|---|---|
| 4 vertical, 150 mm stroke (+/-75 mm) | Pucks world X 290 +/- 376, Y 725 +/- 510; vertical corner travel `heave +/- 510*pitch_rad +/- 376*roll_rad`; foot plane Z -20 |
| 2 Traction-Loss, 100 mm working stroke (+/-50 mm) | Rod eyes world (122, 980) and (458, 470), trunnions 450 mm outboard in +X / -X; extension `|eye' - trunnion| - 450` |
| 1 Surge, 100 mm working stroke (+/-50 mm) | Rod eye world (290, 205), trunnion (290, 655); extension `|eye' - trunnion| - 450` |

The pose domain is the exact 7-actuator-feasible set: `|heave| + 510|pitch| +
376|roll| <= 75 mm` and the three horizontal extensions within +/-50 mm.

`swept_envelope` sweeps every rig body's vertices over that domain, restricted
to the sidecar's Y/Z window (Y 145.065..1533.0 including the rear plate,
Z -220..465.8):

| Item | Value |
|---|---|
| Worst-case left reach | **X = -325.47 mm** (fine tessellation); body-vertex check in the fit report gives **-325.25 mm** |
| Reference constant | `RIG_SWEPT_LEFT_X_MM` = **-325.5 mm** |
| Worst body / point | Left vertical actuator cylinder, top-left corner (-123.7, 184.6, 532) local |
| Worst pose | heave 0.00, pitch 0.00, roll **-11.43 deg** (left side down, full budget), surge **-48.80 mm**, sway **-3.49 mm**, yaw **-11.46 deg** |
| Upper-layer reach | X = -290.42 mm (upper-layer D-beam corner) |
| Static reach | X = -260.0 mm (RS platform bottom layer) |
| Sidecar right face | X = -325.5 - 10.0 = **-335.5 mm** -> **10.03 mm** clearance to the fine swept reach, **10.25 mm** in the vertex-based check |
| Rest gaps | 75.5 mm to the static RS platform footprint (-260), 295.5 mm to the rig's left uprights (-40) |

The width change (23.5" -> 24.0") keeps the right face at X -335.5 (motion
clearance unchanged); the left face moves from -938.4 to -951.1.

Monitors: at rest the left monitor arm is X -580.73..-142.32, Y 272.91..711.32,
Z 1020..1100; left VESA plate X -358.49..-200.10, Y 392.19..550.59,
Z 950..1170; left pivot bolt X -229.64..-217.64, Y 624..636, Z 970..1066;
monitor shells Z 877.6..1242.4.  The sidecar top is world Z 465.8, so the
static gaps are 411.8 mm (shells) / 484.2 mm (VESA) / 554.2 mm (arm); the
swept-envelope check covers the monitors in motion too.

## Mass estimate (planning only)

| Part | kg |
|---|---:|
| 1530 extrusions (10.861 m at 5.13 kg/m, simplified section) | 55.69 |
| 1/8" aluminium laser-cut rear rack plate strips (2 x 3-1/8" x 27") | 0.87 |
| Angle shelf rails (2 x 2" x 1/8" x 54.4" aluminium angle) | 2.33 |
| Plexiglass (PMMA 1.19 g/cm3, 3 mm: 2 sides + 615.6 x 355 lower front) | 6.90 |
| Angle PC slide rails (2 x 2" x 1/8" x 28.7" aluminium angle) | 1.23 |
| Sidecar subtotal | 67.03 |
| Torrent TG (published with feet; feet removed ~negligible) | 11.10 |
| **Total** | **78.13** |

## Open questions / next steps

1. **Plate strips** - modelled as two 3-1/8" x 27" x 1/8" (79.375 x 685.8 x
   3.175 mm) aluminium strips, one per side, so only a few inches of plate
   are cut and nothing spans the top/bottom (clear opening 450.85 mm).
   Confirm 1/8" is stiff enough for loaded rack ears, whether the shop can
   keep the 9.5 mm square holes with 1.2 mm corners (or just cut sharp
   squares), and whether 3-1/8" or a round 3" (76.2 mm - would not quite
   reach past the 9.5 mm hole at X 72.24) / 3.25" is the best stock width.
2. **Shelf rails** - the modelled pair is a placeholder at U1 (Z 120.65).  For
   each server add a pair at its U height; the rails bolt to the uprights'
   inner faces at the rear, mid and front stations.  Confirm 2" x 2" x 1/8"
   angle is enough for the server load over the 48.4" span (the mid upright
   splits it into two 24.2" spans).  Shelves at U6/U7 are limited by the PC
   slide rails' rear overhang (rails occupy Z 354.9..405.7 from Y 652.78
   back to the plate).
3. **PC slide rails** - now 28.7" long and bolted to the mid uprights and
   front verticals (76.2 mm each); the rear 185.1 mm hangs into the rack bay.
   Could be trimmed if it conflicts with deep U6/U7 gear.
4. **PC top clearance** - the PC top is nominally flush with the underside of
   the 1.5" front top bezel (0 mm); lower the rails 1-2 mm for running
   clearance.
5. **Motion envelope assumptions** - the swept check uses the RS ULTIMATE
   rigid-body 6-DOF model (sim-rig's vendored single-piece RS blockouts, with
   vertical actuators conservatively treated as riding with the rig).  Real
   actuator compliance and cabling are not modelled; 10 mm is a nominal swept
   clearance, not a safety factor.
6. **Table top** - the 24.0" width matches a standard 24" wide board/stock;
   it would sit on the top faces of the 1530 frame at Z 685.8 (local).
7. **Feet / levellers** - sits directly on the bottom extrusions on the room
   floor (world Z -220).
8. **Rig-side plexi** - right side panel is 295.5 mm from the rig's uprights
   and 75.5 mm from the RS platform at rest; confirm cable access from the
   rig.
