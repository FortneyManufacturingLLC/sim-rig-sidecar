<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar - design notes (concept v0.6)

Working concept: a **22.5" wide** 1530-extrusion sidecar that holds the Fractal
Design Torrent TG **upright at the front-right** and an **8U 19-inch server
rack** at the back.  The rack hangs off **two 1/4" 6061-T6 tapped rack plate
strips** (10-32 UNF, no cage nuts), cheap **2" x 2" x 1/8" aluminium angle
shelf rails** carry each server, and a **recessed 3/4" plywood table top**
drops into the top slot line.  It parks to the left of the Fortney sim rig
(`sim-rig` @ b6874ac, with the eRacing-Lab RS ULTIMATE Gen 2 motion platform
and 3-monitor array).

Units: millimetres (inch source values in brackets). World frame = the
`sim-rig` frame: **X** across (negative = left of the rig), **+Y toward the
pedals = front**, **+Z up**, origin at the rig's rear-left base-frame corner.
The room floor is the bottom of the RS ULTIMATE platform, world **Z = -220**.
Sidecar local frame: X 0..width (0 = outer/left face), Y 0 = back face of the
1530 frame (the 1/4" rack strips are at Y -6.35..0), Y = length = front face,
Z 0 = floor (world Z -220).

## What changed from v0.5b

| Note | v0.6 change |
|---|---|
| "turn it upright ... turn it around so the front grille faces the front (pedals) and the rear/cables point back toward the servers ... move it to the right with a clear right panel" | The **Torrent TG stands upright, feet on**, at the **front-right**: X 281.4..523.4, Y 761.56..1305.56 (front grille at the inner face of the front end frame, rear panel/cables at the rack bay), Z 88.9..618.9 on a **1/2" plywood base shelf**.  Its right glass side faces the clear right side panel (48.1 mm away).  Slide rails are gone; the PC slides on its base shelf out the front once the **removable lower front clear door** is off.  Top lid / I/O faces up; relocating the I/O onto the rig is a future `sim-rig` change |
| "the sidecar tall enough" + table top into the top slot | Height stays **27.0" (685.8)**, now set by the upright PC (top at 618.9, **28.8 mm** under the top front horizontal / deck underside at 647.7).  **Recessed 3/4" plywood table top** 495.3 x 1229.36 x 19.05, top face at Z 666.75 = **0.75" below the frame top** on the top-slot line; top frame forms a 0.75" lip |
| "more like 8U originally" | Rack space **8U** (Z 76.2..431.8 = 355.6 mm), leaving **4U open above** to the top beams at Z 609.6 |
| "1/4 in aluminium strips with tapped holes ... 10-32 ... not square cage-nut holes" | **Two 1/4" (6.35 mm) 6061-T6 tapped rack plate strips**, 60.75 x 685.8 mm each, bolted on the back face of the rear end frame.  **48 x 10-32 UNF tapped holes** (24 per strip, 3 per U per column x 8U, modelled at the 4.04 mm tap drill) + 12 x O6.6 mounting holes.  **Clear opening 450.0 mm (17.72")** full height |
| "25 mm clearance" | Sidecar right face **X -350.5** = swept reach -325.5 + **25.0 mm** |
| width / table top | Frame narrowed **24.0" -> 22.5" (571.5 mm)**: the upright PC is only 242 mm across, so the floor is the 19" rack panel.  Clear opening between the uprights **495.3 mm (19.5")**; 19" panel passes with 6.35 mm each side.  1530 cut list becomes four lengths: 4 x 48.4", 4 x 22.5", 4 x 24.0", 2 x 21.0".  The table top is ripped to fit inside the top frame; it may overlap the frame footprint as far as desired |

## Overall dimensions

| Item | mm | inches |
|---|---|---|
| Sidecar frame (14 extrusions) | **571.5 W x 1381.76 L x 685.8 H** | 22.5 x 54.4 x 27.0 |
| Clear width between the uprights | **495.3** | 19.5 |
| With plexi (3 mm proud each side + front) and rack strips (6.35 mm proud at the back) | 577.5 x 1391.11 x 685.8 (Y -6.35..1384.76) | 22.74 x 54.77 x 27.0 |
| Front opening (inside the front end frame) | 495.3 x 609.6 | 19.5 x 24.0 |
| World placement (frame) | X -925.0..-353.5, Y 148.24..1530.0, Z -220.0..465.8 | - |
| World placement (with plexi + rack strips) | X -928.0..-350.5, Y 141.89..1533.0, Z -220.0..465.8 | - |

Vertical stack (local Z): bottom end-frame horizontals 0..38.1, bottom long
beams 0..76.2 -> **PC base shelf 76.2..88.9** -> rack space (rack strip
opening / mid uprights) **76.2..431.8 = 8U**, open bay above to the top long
beams at 609.6 -> top long beams 609.6..685.8, top end-frame horizontals
647.7..685.8; corner verticals 38.1..647.7.  **Table top 647.7..666.75**
(0.75" below the top); PC top at 618.9 (28.8 mm under the deck).

```
WIDTH (front view).  571.5 mm = 22.5 in
 0.0       38.1                         533.4      571.5
 |<- 1.5" 1530 ->|                       |<- 1.5" ->|
 |  corner/mid   |  495.3 clear opening  | corner/mid|
 |               |  19" panel 482.6 fits |           |
 |               |  6.35 each side       |           |
 |               |  rack opening 450.0 (X 60.75..510.75) |
 |               |  EIA columns 53.1876 / 518.3124      |
 |               |  PC 242 wide at X 281.4..523.4 (10.0 right inset) |
```

### Width / clearance notes

- 495.3 mm clear opening = 19.5": 19" rack panel 482.6 mm passes with
  **6.35 mm each side**; the 450.0 mm clear rack opening sits inboard of the
  verticals (X 60.75..510.75).
- Upright Torrent 242 mm across X sits at 281.4..523.4: **10.0 mm** clear of
  the right uprights, 243.3 mm to the left ones; the 242 mm width is the
  case side, so the feet stay inside that footprint (footprint 242 x 544).
- Front slide-out opening 495.3 wide x 609.6 tall: PC passes with 243.3 mm
  left / 10.0 mm right and 28.8 mm above.

## 1530 cut list (14 pieces, 10,708.64 mm = 10.709 m, ~54.9 kg)

| Length (mm) | Inches | Qty | Where |
|---:|---:|---:|---|
| 1229.36 | 48.4 | 4 | Left/right beams between the end frames: bottom-left, bottom-right, top-left, top-right (1.5" wide x 3.0" tall) |
| 571.5 | 22.5 | 4 | 4 end-frame horizontals (front/back x top/bottom; flat 1.5" tall x 3.0" deep, full width) |
| 609.6 | 24.0 | 4 | 4 end-frame corner verticals, butted between the horizontals (1.5" wide x 3.0" deep) |
| 533.4 | 21.0 | 2 | Mid uprights: left + right at Y 652.78..728.98, X 0..38.1 / 533.4..571.5, Z 76.2..609.6 (between the bottom/top long beams, 12U tall) |

Total extrusion length **10,708.64 mm**; at 5.13 kg/m (simplified 1899 mm2
section) about **54.91 kg** of aluminium.  No 1530 rack members.

## Junctions

```
FRONT / BACK VIEW (looking along Y)            SIDE VIEW (X = 0 plane, Y to the right = front)
   +----------------------------+                +-------------------------------+
   | top horizontal 1.5" tall   | <- Z 685.8     | top long rail 48.4" (Z 609.6..685.8) |
   +--+--------------------+----+                |  table top Z 647.7..666.75 inside    |
   |v |   table top       |v   |                |   +-------------------------------+  |
   |e |   Z 647.7..666.75  |e   |                |   | top long rail Z 609.6..685.8  |  |
   |r |                    |r   |                |   +-------------------------------+  |
   |t |   495.3 clear      |t   |                | bottom long rail Z 0..76.2            |
   |i |   609.6 tall       |i   |                +-------------------------------+       |
   |c |                    |c   |                      ^ 48.4" between end frames ^
   |a |                    |a   |                      overall length = 76.2 + 1229.36 + 76.2 = 1381.76 (54.4")
   |l |                    |l   |
   +--+--------------------+----+
   | bottom horizontal 1.5" tall|
   +----------------------------+
```

- **End frames**: verticals butt **between** the top and bottom horizontals
  (Z 38.1..647.7); the horizontals run the full 571.5 mm width -> 1.5" bezel
  all the way around from front/back.
- **Long beams**: four 48.4" beams butt **between the front and back end
  frames** (local Y 76.2..1305.56): bottom beams top face Z 76.2, top beams
  underside Z 609.6 -> 533.4 mm between them.
- **Mid uprights**: two 21.0" verticals at Y 652.78..728.98 (centre 690.88 =
  half the frame length), X lanes 0..38.1 / 533.4..571.5, Z 76.2..609.6:
  butted between the long beams.  Inner faces X 38.1 / 533.4 carry the shelf
  rails.
- **Rack strips**: on the back face of the rear end frame, Y -6.35..0.
- **Table top**: sits between the top long beams (X 38.1..533.4) and the
  end-frame top horizontals (Y 76.2..1305.56), underside on their underside
  line Z 647.7, top at Z 666.75.

## Rear rack (8U, 19-inch, 1/4" tapped strips + angle shelves)

### Tapped rear rack plate strips (left + right only)

| Item | Value |
|---|---|
| Part | `rack-plate-strip-60.75x685.8x6.35` (one part, qty 2), **1/4" (6.35 mm) 6061-T6 aluminium**, raw silver |
| Strip size | **60.75 x 685.8 mm** each (2.39" wide x 27.0" tall = full frame height); 6 mm corner radius |
| Position | Bolted onto the back face of the rear end frame: local Y **-6.35..0**; left strip **X 0..60.75**, right strip **X 510.75..571.5**.  Nothing spans across the top or bottom between them |
| Clear opening | **450.0 mm (17.72")** between the strips, full height - the standard 19" rack opening |
| Mounting holes (6 x O6.6 per strip) | On the 1530 slot centres of the members behind the strip, at X **19.05 / 552.45**: Z **19.05** (bottom horizontal), **150 / 300 / 450 / 600** (rear corner upright), **666.75** (top horizontal) -> 12 holes total |
| Tapped EIA holes | **24 per strip** (48 total): **10-32 UNF**, modelled at the **4.04 mm (0.159") tap drill** (nominal major dia 4.826 mm) |
| Hole columns | 465.1248 mm (18.312 in) apart, centred: local X **53.1876 / 518.3124**; 5.54 mm of strip inboard of the hole edge, 49.46 mm outboard |
| Hole Z pattern | Z = 76.2 + u x 44.45 + 6.35 / 22.225 / 38.1 mm for u = 0..7 (first hole 82.55, last 425.45) |
| Rack space | **8U = 355.6 mm**, Z 76.2..431.8; 4U (177.8 mm) of open bay above it to the top long beams at Z 609.6 |
| Usable rack depth | Mounting face Y -6.35 to PC rear panel Y 761.56 = **767.91 mm (30.23")**; frame bay behind the strips 685.36 mm (26.98") |
| Back opening in the frame | 495.3 x 609.6 mm; 19" panel 482.6 mm fits with 6.35 mm each side and overlaps the strips (panel edge X 44.6..526.9) |
| Mass | ~1.41 kg for the pair (2 x 0.041 m2 net strip area x 6.35 mm x 2.70 g/cm3) |

A 19" server's ears sit against the strips' rear face at Y -6.35, holes on
the 465.1248 mm columns; its chassis (up to 450.0 mm wide) passes between the
strips into the bay.  1/4" 6061-T6 tapped 10-32 gives about six full threads
per hole - enough for rack screws without cage nuts; 12-24 or M6 are the
alternatives if the shop prefers them.  Two narrow strips keep the plate bill
small while carrying all 8U of holes.

### Angle-stock server shelf rails (provisional)

| Item | Value |
|---|---|
| Part | `shelf-rail-angle-2x2x1-8-728.98`, 2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm) aluminium angle, raw silver |
| Length | **728.98 mm (28.7")**, Y **0..728.98** (strip inner face to the front face of the mid uprights) |
| X lanes | Left X **38.1..88.9** (vertical leg 38.1..41.275 against the uprights' inner faces), right X **482.6..533.4** |
| Z (modelled pair) | Shelf top face **Z 120.65** = bottom of U1 (76.2 + 44.45); flange Z 117.475..120.65, vertical leg Z 69.85..117.475 |
| Bolting | Rear end-frame verticals (Y 0..76.2) and **mid uprights** (Y 652.78..728.98): 76.2 mm overlap each |
| Capacity | **28.15 mm bearing per side** under a chassis filling the 450.0 mm opening (opening edges at X 60.75 / 510.75; flanges reach in to X 88.9 / 482.6) |
| Mass | ~1.23 kg for the pair (~0.61 kg each) |

One provisional pair is modelled at U1; add one pair per server at its U
height (bolt to the uprights' inner faces).  Nothing overhangs into the rack
bay.

## Plywood deck boards

| Board | Qty | Size (mm) | Position | Notes |
|---|---:|---|---|---|
| Recessed table top | 1 | **495.3 x 1229.36 x 19.05** (19.5" x 48.4" x 3/4") | X 38.1..533.4, Y 76.2..1305.56, Z **647.7..666.75** | Top face **0.75" (19.05 mm) below the top of the frame**; on the top-slot line shared by the inner faces of the top long beams and the end-frame top horizontals; underside flush with the top horizontals' underside.  The top members make a 0.75" lip around it.  Support on T-slot cleats/splines (not modelled) |
| PC base shelf | 1 | **571.5 x 620.2 x 12.7** (1/2" plywood): 571.5 x 544 back part (Y 761.56..1305.56) + 495.3 x 76.2 tongue (X 38.1..533.4, Y 1305.56..1381.76) | Z **76.2..88.9** | Rests on both bottom long beams; carries the upright PC on its feet; the tongue runs out through the front opening so the PC can slide out the front |

Planning density 0.68 g/cm3 -> ~10.9 kg for both boards.  If a wider table
top is preferred it can simply sit on top of the frame instead; the recessed
panel is the ripped-down version that uses the top-slot line.

## Plexiglass panels (3 mm clear acrylic)

| Panel | Qty | Size (mm) | Position | Holes |
|---|---:|---|---|---|
| Side | 2 | 1361.76 x 630 x 3 (Y 20..1381.76, Z 30..660) | Outside faces of the long rails: X -3..0 and X **571.5..574.5** | 8 x O6.6: Y 150 / 500 / 850 / 1200 on the long-rail slots Z 57.15 (bottom rail upper slot) and Z 628.65 (top rail lower slot) |
| Lower front (removable clear door) | 1 | **577.5 x 355 x 3** (X -3..574.5, Z 40..395) | Front faces of the front end-frame verticals, Y 1381.76..1384.76 | 4 x O6.6: X 19.05 / 552.45 (vertical slot centres), Z 110 / 330 |

The lower front panel is bolted on as the **removable clear door**; take it
off to slide the PC out the front.  The right side panel is the clear window
to the PC's right glass side (48.1 mm gap from the case).  Top and back stay
open.

## Torrent TG upright at the front-right, feet on

- Variant: `fractal-torrent` `VARIANTS["tg"]` (4 mm tempered glass both
  sides, 11.1 kg) **with its four feet installed** (`pc_feet_installed =
  True`): 27 bodies / 122 solids in the sidecar assembly (25 `torrent_body`,
  2 `torrent_glass`).
- Local box: **X 281.4..523.4, Y 761.56..1305.56, Z 88.9..618.9**.
  World box: **X -643.6..-401.6, Y 909.8..1453.8, Z -131.1..398.9**.
  Across X: **242 mm** (case width); along Y: **544 mm** (case depth);
  vertically: **530 mm** (case height including 35 mm feet; case-frame
  origin maps to world (-401.6, 1453.8, -131.1)).
- **Upright map:** case x -> world -X, case y -> world -Y, case z -> world
  +Z:
  - **Case front grille faces +Y** (the pedal end), flush with the inner face
    of the front end frame (local Y 1305.56 = 1381.76 - 76.2, recessed 76.2 mm
    behind the front face);
  - **Case rear panel / exhaust / cables face -Y** straight into the rack
    bay, whose front limit is the PC rear panel at Y 761.56;
  - **Case right glass side faces +X**, the clear right side panel: glass at
    local X 519.4..523.4, clear plexi inner face at 571.5 -> 48.1 mm gap;
  - **Case top lid / I/O panel faces up** at Z 618.9; relocating the
    Torrent's front-panel/top I/O onto the rig is a planned future `sim-rig`
    change.
- **Standing:** feet on the 1/2" plywood base shelf (top at local Z 88.9);
  top at 618.9 = **28.8 mm below** the top front horizontal / table-top
  underside at Z 647.7.
- **Slide-out:** front opening 495.3 x 609.6 mm; with the lower front clear
  door removed, the PC plus base-shelf tongue slides forward with **243.3 mm
  left / 10.0 mm right** and **28.8 mm above**; forward sweep is clear of
  every modelled part.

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
to the sidecar's Y/Z window (Y 141.89..1533.0 including the rear strips,
Z -220..465.8):

| Item | Value |
|---|---|
| Worst-case left reach | **X = -325.47 mm** (fine tessellation); body-vertex check in the fit report gives **-325.25 mm** |
| Reference constant | `RIG_SWEPT_LEFT_X_MM` = **-325.5 mm** |
| Worst body / point | Left vertical actuator cylinder, top-left corner (-123.7, 184.6, 532) local |
| Worst pose | heave 0.00, pitch 0.00, roll **-11.43 deg** (left side down, full budget), surge **-48.80 mm**, sway **-3.49 mm**, yaw **-11.46 deg** |
| Upper-layer reach | X = -290.42 mm (upper-layer D-beam corner) |
| Static reach | X = -260.0 mm (RS platform bottom layer) |
| Sidecar right face | X = -325.5 - 25.0 = **-350.5 mm** -> **25.03 mm** clearance to the fine swept reach, **25.25 mm** in the vertex-based check |
| Rest gaps | 90.5 mm to the static RS platform footprint (-260), 310.5 mm to the rig's left uprights (-40) |

The origin moved from (-948.1, 148.24, -220) to **(-925.0, 148.24, -220)**:
the right face is 15 mm further from the rig (10 -> 25 mm clearance), and the
frame is 38.1 mm narrower (609.6 -> 571.5), so the left face moves in by
23.1 mm (world X -951.1 -> -928.0 with plexi).

Monitors: at rest the left monitor arm is X -580.73..-142.32, Y 272.91..711.32,
Z 1020..1100; left VESA plate X -358.49..-200.10, Y 392.19..550.59,
Z 950..1170; left pivot bolt X -229.64..-217.64, Y 624..636, Z 970..1066;
monitor shells Z 877.6..1242.4.  The sidecar top is world Z 465.8, so the
static gaps are 411.8 mm (shells) / 484.2 mm (VESA) / 554.2 mm (arm); the
swept-envelope check covers the monitors in motion too.

## Mass estimate (planning only)

| Part | kg |
|---|---:|
| 1530 extrusions (10.709 m at 5.13 kg/m, simplified section) | 54.91 |
| 1/4" 6061-T6 tapped rear rack plate strips (2 x 60.75 x 685.8 x 6.35) | 1.41 |
| Angle shelf rails (2 x 2" x 1/8" x 28.7" aluminium angle) | 1.23 |
| Plexiglass (PMMA 1.19 g/cm3, 3 mm: 2 sides + 577.5 x 355 lower front) | 6.85 |
| Plywood deck (0.68 g/cm3: 3/4" table top + 1/2" PC base shelf) | 10.90 |
| Sidecar subtotal | 75.30 |
| Torrent TG (published with feet, feet on) | 11.10 |
| **Total** | **86.40** |

## Open questions / next steps

1. **Table top** - modelled as the recessed 3/4" plywood panel 495.3 x
   1229.36 mm with its top face 0.75" below the frame top on the top-slot
   line.  Still to choose: T-slot cleat/spline stock, how the panel is
   fastened down, and whether to rip 3/4" or 1/2" stock (the panel thickness
   only sets the underside height; 3/4" puts it flush with the top
   horizontals' underside).  A wider board on top of the frame also works if
   preferred.
2. **Rack strips** - 1/4" 6061-T6 tapped 10-32 UNF (about six threads per
   hole); confirm the thread (10-32 vs 12-24 vs M6) and that 1/4" strips are
   stiff enough for loaded rack ears.  Holes are modelled at the 4.04 mm tap
   drill; the shop taps them.  Rack is 8U with 4U open above.
3. **Shelf rails** - the modelled pair is a placeholder at U1 (Z 120.65).
   For each server add a pair at its U height; the rails bolt to the rear
   end-frame verticals and the mid uprights.  Confirm 2" x 2" x 1/8" angle
   carries the server load over the 28.7" span (the rear + mid stations
   bracket both ends).
4. **PC base shelf & removable front door** - 1/2" plywood shelf with a front
   tongue; the lower front clear panel is removed to slide the PC out.
   Confirm the door fasteners (4 x O6.6 on the front vertical slot centres)
   and whether the clear door over the lower front grille restricts intake
   (option: shorten the door, or vent it).
5. **I/O relocation** - the upright Torrent's top lid / I/O panel faces up.
   Relocating the Torrent front-panel/top I/O onto the rig is a planned
   future `sim-rig` repo change, not part of this model.
6. **Frame brackets / fasteners** - extrusion corner brackets, gussets and
   the base-shelf / table-top cleats are not modelled yet (deferred).
7. **Motion envelope assumptions** - the swept check uses the RS ULTIMATE
   rigid-body 6-DOF model (sim-rig's vendored single-piece RS blockouts, with
   vertical actuators conservatively treated as riding with the rig).  Real
   actuator compliance and cabling are not modelled; 25 mm is a nominal swept
   clearance, not a safety factor.
8. **Cables / power / networking / rig accessories** - not modelled yet.
9. **Feet / levellers** - the sidecar sits directly on the bottom extrusions
   on the room floor (world Z -220).
