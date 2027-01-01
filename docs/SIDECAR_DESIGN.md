<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar - design notes (concept v0.7)

Working concept: a **22.0" wide** 1530-extrusion sidecar that holds the Fractal
Design Torrent TG **upright at the front-right** and an **8U 19-inch server
rack** at the back.  The rack hangs off **two 1/4" 6061-T6 tapped rack plate
strips** (#10 / 10-32 UNF, no cage nuts), cheap **2" x 2" x 1/8" aluminium
angle shelf rails** carry each server, and a **1/4" clear plexiglass top
panel** is set into the top T-slot with its mid-plane 0.75" below the frame
top.  No side or lower front panels are modelled in this revision.  It parks
to the left of the Fortney sim rig (`sim-rig` @ e2d9fb7, with the eRacing-Lab
RS ULTIMATE Gen 2 motion platform and 3-monitor array).

Units: millimetres (inch source values in brackets). World frame = the
`sim-rig` frame: **X** across (negative = left of the rig), **+Y toward the
pedals = front**, **+Z up**, origin at the rig's rear-left base-frame corner.
The room floor is the bottom of the RS ULTIMATE platform, world **Z = -300**
(the rig base frame is mounted at RS Z 300; RS origin at sim-rig
(290, 725, -300)).
Sidecar local frame: X 0..width (0 = outer/left face), Y 0 = back face of the
1530 frame (the 1/4" rack strips are at Y -6.35..0), Y = length = front face,
Z 0 = floor (world Z -300).

## What changed from v0.6

| Note | v0.7 change |
|---|---|
| "like a 18" opening, plus room on either side for the screws so we end up with 19" or so, plus 1.5 on each side makes 22? where are we getting to 22.5?" | Frame narrowed **22.5" -> 22.0" (558.8 mm)**: 1.5" upright + 19.0" EIA rack envelope + 1.5" upright = 22.0".  The earlier 22.5" came from wanting 19.5" clear between the uprights; that was unnecessary.  Now the clear opening is **482.6 mm (19.0")** = the 19" panel width; the 19" panel spans upright to upright and bolts onto the rear faces of the rack strips.  The strips narrow 60.75 -> **54.4 mm (2.14")** so the clear rack opening stays **450.0 mm (17.72")** with the same 465.1248 mm hole columns.  End-frame horizontals become 4 x 22.0", cut list 4 x 48.4 + 4 x 22.0 + 4 x 24.0 + 2 x 21.0 = 10,657.84 mm.  PC shifts to X 268.7..510.7; shelf rail bearings grow to 34.5 mm per side |
| "probably be like 1/4" plexi set into the top slot of the extrusion (so 0.75" on center from the top of the top extrusion)" | The 3/4" plywood table top is replaced by a **1/4" (6.35 mm) clear plexiglass sheet 495.3 x 1242.06 mm** (19.5" x 48.9"): edges engage **6.35 mm** into the upper T-slot of the top long beams and top end-frame horizontals on all four sides.  Mid-plane at **Z 666.75 = 0.75" (19.05 mm) below the frame top** (the top-slot centre line); top face Z 669.925 (0.625" below the top), underside Z 663.575 (0.875" below the top, 44.675 mm above the PC top).  The 7.6 mm slot mouth / 11 mm depth take the 6.35 mm sheet |
| "yeah #10 is easier for me I think" | Rack strips stay **10-32 UNF** tapped (3 per U per column x 8U = 24 per strip, 48 total) |
| "door? forget about panels for right now other than the top how about that" | **No side or lower front plexiglass panels** are modelled.  The open right side shows the Torrent's glass side directly; the open front lets the PC slide straight out with no door to remove.  Only the 1/4" plexi top panel remains |
| "5. later" | Frame brackets/fasteners, cables, power, networking and rig accessories remain deferred |

## Overall dimensions

| Item | mm | inches |
|---|---|---|
| Sidecar frame (14 extrusions) | **558.8 W x 1381.76 L x 685.8 H** | 22.0 x 54.4 x 27.0 |
| Clear width between the uprights | **482.6** | 19.0 |
| With the rear rack strips (no side/front panels) | 558.8 x 1388.11 x 685.8 (Y -6.35..1381.76) | 22.0 x 54.65 x 27.0 |
| Front opening (inside the front end frame) | 482.6 x 609.6 | 19.0 x 24.0 |
| World placement (frame) | X -911.8..-353.0, Y 68.24..1450.0, Z -300.0..385.8 | - |
| World placement (with rack strips) | X -911.8..-353.0, Y 61.89..1450.0, Z -300.0..385.8 | - |

Vertical stack (local Z): bottom end-frame horizontals 0..38.1, bottom long
beams 0..76.2 -> **PC base shelf 76.2..88.9** (PC top at 618.9) -> rack space
(rack strip opening / mid uprights) **76.2..431.8 = 8U**, open bay above to
the top long beams at 609.6 -> top long beams 609.6..685.8, top end-frame
horizontals 647.7..685.8; corner verticals 38.1..647.7.  **1/4" plexi top
panel 663.575..669.925** (mid-plane 666.75 = 0.75" below the top).

```
WIDTH (front view).  558.8 mm = 22.0 in = 1.5 + 19.0 + 1.5
 0.0       38.1                         520.7      558.8
 |<- 1.5" 1530 ->|                       |<- 1.5" ->|
 |  corner/mid   |  482.6 = 19.0" clear  | corner/mid|
 |               |  19" panel 482.6 spans upright to upright |
 |               |  rack opening 450.0 (X 54.4..504.4)       |
 |               |  EIA columns 46.8376 / 511.9624          |
 |               |  PC 242 wide at X 268.7..510.7 (10.0 right inset) |
```

### Width / clearance notes

- The 19" rack panel (482.6 mm) sits on the rear faces of the rack strips and
  spans exactly between the inner faces of the rear uprights (X 38.1..520.7).
  Its ears land on the 465.1248 mm (18.312") hole columns; the 450.0 mm
  (17.72") clear opening between the strips is the standard 19" rack opening.
- The rack strips are 54.4 mm (2.14") wide: 450.0 mm opening + 2 x 54.4 =
  558.8 mm frame width.  Each tapped hole has 5.54 mm of strip inboard and
  44.82 mm outboard.
- Upright Torrent 242 mm across X sits at 268.7..510.7: **10.0 mm** clear of
  the right uprights, 230.6 mm to the left ones.
- Front slide-out opening 482.6 wide x 609.6 tall: PC passes with 230.6 mm
  left / 10.0 mm right and 28.8 mm above.

## 1530 cut list (14 pieces, 10,657.84 mm = 10.658 m, ~54.7 kg)

| Length (mm) | Inches | Qty | Where |
|---:|---:|---:|---|
| 1229.36 | 48.4 | 4 | Left/right beams between the end frames: bottom-left, bottom-right, top-left, top-right (1.5" wide x 3.0" tall) |
| 558.8 | 22.0 | 4 | 4 end-frame horizontals (front/back x top/bottom; flat 1.5" tall x 3.0" deep, full width) |
| 609.6 | 24.0 | 4 | 4 end-frame corner verticals, butted between the horizontals (1.5" wide x 3.0" deep) |
| 533.4 | 21.0 | 2 | Mid uprights: left + right at Y 652.78..728.98, X 0..38.1 / 520.7..558.8, Z 76.2..609.6 (between the bottom/top long beams, 12U tall) |

Total extrusion length **10,657.84 mm**; at 5.13 kg/m (simplified 1899 mm2
section) about **54.65 kg** of aluminium.  No 1530 rack members.

## Junctions

```
FRONT / BACK VIEW (looking along Y)            SIDE VIEW (X = 0 plane, Y to the right = front)
   +----------------------------+                +-------------------------------+
   | top horizontal 1.5" tall   | <- Z 685.8     | top long rail 48.4" (Z 609.6..685.8) |
   +--+--------------------+----+                |  1/4" plexi top Z 663.575..669.925   |
   |v |   inner opening    |v   |                |   in the upper T-slot at Z 666.75   |
   |e |   482.6 x 609.6    |e   |                |   (mid-plane 0.75" below the top)   |
   |r |                    |r   |                |   +-------------------------------+  |
   |t |                    |t   |                |   | top long rail Z 609.6..685.8  |  |
   |i |                    |i   |                |   +-------------------------------+  |
   |c |                    |c   |                | bottom long rail Z 0..76.2            |
   |a |                    |a   |                +-------------------------------+       |
   |l |                    |l   |                      ^ 48.4" between end frames ^
   +--+--------------------+----+                      overall length = 76.2 + 1229.36 + 76.2 = 1381.76 (54.4")
   | bottom horizontal 1.5" tall|
   +----------------------------+
```

- **End frames**: verticals butt **between** the top and bottom horizontals
  (Z 38.1..647.7); the horizontals run the full 558.8 mm width -> 1.5" bezel
  all the way around from front/back.
- **Long beams**: four 48.4" beams butt **between the front and back end
  frames** (local Y 76.2..1305.56): bottom beams top face Z 76.2, top beams
  underside Z 609.6.
- **Mid uprights**: two 21.0" verticals at Y 652.78..728.98 (centre 690.88 =
  half the frame length), X lanes 0..38.1 / 520.7..558.8, Z 76.2..609.6:
  butted between the long beams.  Inner faces X 38.1 / 520.7 carry the shelf
  rails.
- **Rack strips**: on the back face of the rear end frame, Y -6.35..0.
- **Top panel**: sits in the upper T-slot line of the inner faces of the top
  long beams (X 38.1 / 520.7) and the top end-frame horizontals
  (Y 76.2 / 1305.56), centred at Z 666.75.

## Rear rack (8U, 19-inch, 1/4" tapped strips + angle shelves)

### Tapped rear rack plate strips (left + right only)

| Item | Value |
|---|---|
| Part | `rack-plate-strip-54.4x685.8x6.35` (one part, qty 2), **1/4" (6.35 mm) 6061-T6 aluminium**, raw silver |
| Strip size | **54.4 x 685.8 mm** each (2.14" wide x 27.0" tall = full frame height); 6 mm corner radius |
| Position | Bolted onto the back face of the rear end frame: local Y **-6.35..0**; left strip **X 0..54.4**, right strip **X 504.4..558.8**.  Nothing spans across the top or bottom between them |
| Clear opening | **450.0 mm (17.72")** between the strips, full height - the standard 19" rack opening, with the 19" panel (482.6 mm) spanning upright to upright behind the frame |
| Mounting holes (6 x O6.6 per strip) | On the 1530 slot centres of the members behind the strip, at X **19.05 / 539.75**: Z **19.05** (bottom horizontal), **150 / 300 / 450 / 600** (rear corner upright), **666.75** (top horizontal) -> 12 holes total |
| Tapped EIA holes | **24 per strip** (48 total): **#10 / 10-32 UNF**, modelled at the **4.04 mm (0.159") tap drill** (nominal major dia 4.826 mm) |
| Hole columns | 465.1248 mm (18.312 in) apart, centred: local X **46.8376 / 511.9624**; 5.54 mm of strip inboard of the hole edge, 44.82 mm outboard |
| Hole Z pattern | Z = 76.2 + u x 44.45 + 6.35 / 22.225 / 38.1 mm for u = 0..7 (first hole 82.55, last 425.45) |
| Rack space | **8U = 355.6 mm**, Z 76.2..431.8; 4U (177.8 mm) of open bay above it to the top long beams at Z 609.6 |
| Usable rack depth | Mounting face Y -6.35 to PC rear panel Y 761.56 = **767.91 mm (30.23")**; frame bay behind the strips 685.36 mm (26.98") |
| Back opening in the frame | 482.6 x 609.6 mm = 19.0" wide between the rear uprights, exactly the 19" panel width |
| Mass | ~1.26 kg for the pair (2 x 0.0368 m2 net strip area x 6.35 mm x 2.70 g/cm3) |

A 19" server's ears sit against the strips' rear face at Y -6.35 and its
chassis (up to 450.0 mm wide) passes between the strips into the bay.  1/4"
6061-T6 tapped 10-32 gives about six full threads per hole - enough for #10
rack screws without cage nuts.  Two narrow strips keep the plate bill small
while carrying all 8U of holes.

### Angle-stock server shelf rails (provisional)

| Item | Value |
|---|---|
| Part | `shelf-rail-angle-2x2x1-8-728.98`, 2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm) aluminium angle, raw silver |
| Length | **728.98 mm (28.7")**, Y **0..728.98** (strip inner face to the front face of the mid uprights) |
| X lanes | Left X **38.1..88.9** (vertical leg 38.1..41.275 against the uprights' inner faces), right X **469.9..520.7** |
| Z (modelled pair) | Shelf top face **Z 120.65** = bottom of U1 (76.2 + 44.45); flange Z 117.475..120.65, vertical leg Z 69.85..117.475 |
| Bolting | Rear end-frame verticals (Y 0..76.2) and **mid uprights** (Y 652.78..728.98): 76.2 mm overlap each |
| Capacity | **34.5 mm bearing per side** under a chassis filling the 450.0 mm opening (opening edges at X 54.4 / 504.4; flanges reach in to X 88.9 / 469.9) |
| Mass | ~1.23 kg for the pair (~0.61 kg each) |

One provisional pair is modelled at U1; add one pair per server at its U
height (bolt to the uprights' inner faces).  Nothing overhangs into the rack
bay.

## 1/4" plexiglass top panel in the top T-slot

| Item | Value |
|---|---|
| Sheet | **1/4" (6.35 mm) clear acrylic**, 1 off, **495.3 x 1242.06 x 6.35 mm** (19.5" x 48.9" x 0.25") |
| Position | X **31.75..527.05**, Y **69.85..1311.91**, Z **663.575..669.925** |
| Inner opening it spans | 482.6 x 1229.36 mm (between the top long beams X 38.1 / 520.7 and the top end-frame horizontals Y 76.2 / 1305.56) + 2 x 6.35 mm edge engagement = 495.3 x 1242.06 mm |
| Slot capture | Edges engage **6.35 mm (1/4")** into the upper T-slot of the top long beams and the top end-frame horizontals on all four sides.  The simplified 1530 slot has a 7.6 mm mouth, 15 mm cavity and 11 mm total depth, so the 6.35 mm sheet slips in with 0.625 mm clearance each side of the mouth |
| Height | **Mid-plane Z 666.75 = 0.75" (19.05 mm) below the top of the frame** (the top-slot centre line); top face Z 669.925 = **0.625" (15.875 mm) below the frame top**; underside Z 663.575 = **0.875" (22.225 mm) below the frame top** = **44.675 mm above the upright PC top** |
| Retention | Slips into the four top slots; no cleats, splines or fasteners modelled |
| Mass | ~4.65 kg (495.3 x 1242.06 x 6.35 mm at 1.19 g/cm3) |

No side or lower front plexiglass panels are modelled in this revision.
The top-frame members form a 0.75" lip above the panel's mid-plane around all
four sides (0.625" above its top face).

## 1/2" plywood PC base shelf

| Item | Value |
|---|---|
| Part | `pc-base-shelf-plywood-558.8x620.2x12.7`, 1/2" (12.7 mm) plywood |
| Overall blank | 558.8 x 620.2 x 12.7 mm (22.0" x 24.4" x 1/2"), Z 76.2..88.9 |
| Back part | **558.8 x 544 mm**, X 0..558.8, Y 761.56..1305.56, resting on both bottom long beams under the whole PC; the Torrent's four feet rest on it at Z 88.9 |
| Front tongue | **482.6 x 76.2 mm**, X 38.1..520.7, Y 1305.56..1381.76 (through the front end-frame opening to the front face) so the PC slides straight out the open front |
| Mass | ~2.94 kg |

## Torrent TG upright at the front-right, feet on

- Variant: `fractal-torrent` `VARIANTS["tg"]` (4 mm tempered glass both
  sides, 11.1 kg) **with its four feet installed** (`pc_feet_installed =
  True`): 27 bodies / 122 solids in the sidecar assembly (25 `torrent_body`,
  2 `torrent_glass`).
- Local box: **X 268.7..510.7, Y 761.56..1305.56, Z 88.9..618.9**.
  World box: **X -640.6..-398.6, Y 909.8..1453.8, Z -131.1..398.9**.
  Across X: **242 mm** (case width); along Y: **544 mm** (case depth);
  vertically: **530 mm** (case height including 35 mm feet; case-frame
  origin maps to world (-398.6, 1453.8, -131.1)).
- **Upright map:** case x -> world -X, case y -> world -Y, case z -> world
  +Z:
  - **Case front grille faces +Y** (the pedal end), flush with the inner face
    of the front end frame (local Y 1305.56 = 1381.76 - 76.2, recessed 76.2 mm
    behind the front face);
  - **Case rear panel / exhaust / cables face -Y** straight into the rack
    bay, whose front limit is the PC rear panel at Y 761.56;
  - **Case right glass side faces +X**, the open right side (glass at local
    X 506.7..510.7, 10.0 mm inboard of the right uprights at 520.7; no side
    plexi panel to look through) so the glass side is visible from the right;
  - **Case top lid / I/O panel faces up** at Z 618.9; relocating the
    Torrent's front-panel/top I/O onto the rig is a planned future `sim-rig`
    change.
- **Standing:** feet on the 1/2" plywood base shelf (top at local Z 88.9);
  top at 618.9 = **28.8 mm below** the top front horizontal underside at
  Z 647.7 and **44.675 mm below** the 1/4" plexi top panel underside at
  Z 663.575.
- **Slide-out:** front opening 482.6 x 609.6 mm, open (no front door panel);
  the PC plus base-shelf tongue slides straight forward with **230.6 mm
  left / 10.0 mm right** and **28.8 mm above**; forward sweep is clear of
  every modelled part.

## Rig motion and swept clearance

Reference: `sim-rig` @ e2d9fb7 (44 rig bodies + 53 RS ULTIMATE Gen 2 solids +
46 LG 27GP83B-B monitor-array solids = 143 solids; the RS kit is vendored from
`rs-ultimate` @ 2b93f1d, source identical to 7986ca1: 53 mechanical solids,
all 7 actuators the same two-piece RS unit, RS origin at sim-rig
(290, 725, -300) with the cockpit base frame mounted at RS Z 300).  Envelope
X -580.73..1160.73, Y 0..1450, Z -300..1210.  Motion kinematics mirror
`rs-ultimate` @ 7986ca1 (`tools/motion.js`), implemented in
`sim_rig_sidecar/motion.py` at the default 752 x 1020 mm actuator spacing
(widening the viewer's spacing sliders moves the left actuators outward).

| Actuators (RS ULTIMATE Gen 2) | Geometry |
|---|---|
| 4 vertical, 150 mm stroke (+/-75 mm) | Pucks world X 290 +/- 376, Y 725 +/- 510 at default spacing; vertical corner travel `heave +/- 510*pitch_rad +/- 376*roll_rad`; foot plane Z -100 (RS Z 200 - 300) |
| 2 Traction-Loss, 100 mm working stroke (+/-50 mm) | Rod eyes world (122, 980) and (458, 470), trunnions 450 mm outboard in +X / -X; extension `|eye' - trunnion| - 450` |
| 1 Surge, 100 mm working stroke (+/-50 mm) | Rod eye world (290, 205), trunnion (290, 655); extension `|eye' - trunnion| - 450` |

The pose domain is the exact 7-actuator-feasible set: `|heave| + 510|pitch| +
376|roll| <= 75 mm` and the three horizontal extensions within +/-50 mm.

`swept_envelope` sweeps every rig body's vertices over that domain, restricted
to the sidecar's Y/Z window (Y 61.89..1450.0 including the rear strips,
Z -300..385.8):

| Item | Value |
|---|---|
| Worst-case left reach | **X = -327.97 mm** (body-vertex sweep; checked in the fit report) |
| Reference constant | `RIG_SWEPT_LEFT_X_MM` = **-328.0 mm** |
| Worst body / point | Left front vertical actuator cylinder assembly (`rs-vertical-actuator-front-left-body`), point (-124.0, 187.0, 466.0) mm |
| Worst pose | heave 0.00, pitch 0.00, roll **-11.43 deg** (left side down, full budget), surge **-48.80 mm**, sway **-3.53 mm**, yaw **-11.45 deg** |
| Upper-layer reach | X = -290.37 mm (upper-layer D-beam corner) |
| Static reach | X = -260.0 mm (RS platform bottom layer) |
| Sidecar right face | X = -328.0 - 25.0 = **-353.0 mm** -> **25.03 mm** clearance to the swept reach |
| Rest gaps | 93.0 mm to the static RS platform footprint (-260), 313.0 mm to the rig's left uprights (-40) |

The origin is **(-911.8, 68.24, -300)**: right face at X -353.0
(25 mm from the swept reach at the default 752 x 1020 mm spacing), 22.0" frame width, front face flush with the
front uprights (Y 1450), on the room floor.  With no side panels the right
face is the frame's right outer face.

Monitors: at rest the left monitor arm is X -580.73..-142.32, Y 392.91..831.32,
Z 881.53..961.53; left VESA plate X -358.49..-200.10, Y 512.19..670.59,
Z 811.53..1031.53; left pivot bolt X -229.64..-217.64, Y 744..756, Z 831.53..927.53;
monitor shells Z 739.13..1103.93.  The sidecar top is world Z 385.8, so the
static gaps are 353.33 mm (shells) / 425.73 mm (VESA) / 495.73 mm (arm); the
swept-envelope check covers the monitors in motion too.

## Mass estimate (planning only)

| Part | kg |
|---|---:|
| 1530 extrusions (10.658 m at 5.13 kg/m, simplified section) | 54.65 |
| 1/4" 6061-T6 tapped rear rack plate strips (2 x 54.4 x 685.8 x 6.35) | 1.26 |
| Angle shelf rails (2 x 2" x 1/8" x 28.7" aluminium angle) | 1.23 |
| 1/4" clear plexiglass top panel (495.3 x 1242.06 x 6.35, 1.19 g/cm3) | 4.65 |
| 1/2" plywood PC base shelf (558.8 x 620.2 blank, 0.68 g/cm3) | 2.94 |
| Sidecar subtotal | 64.73 |
| Torrent TG (published with feet, feet on) | 11.10 |
| **Total** | **75.83** |

## Open questions / next steps

1. **Top panel retention** - the 1/4" plexi sheet is modelled seated 6.35 mm
   into the four top slots (mid-plane 0.75" below the top).  Confirm the real
   extrusion slot mouth (~7.6-8 mm) accepts 6.35 mm acrylic and how it is
   retained/stopped from sliding; no cleats or fasteners are modelled.
2. **Panels** - side and lower front plexi panels are deliberately omitted
   for now; the right side and front are open.  Revisit later if wanted.
3. **Rack strips** - 1/4" 6061-T6 tapped **10-32 UNF** (#10) confirmed;
   confirm 1/4" strip stiffness for loaded rack ears and whether 2.14" wide
   strips are enough bearing for the panel ears.  Rack is 8U with 4U open
   above.
4. **Shelf rails** - the modelled pair is a placeholder at U1 (Z 120.65).
   For each server add a pair at its U height; the rails bolt to the rear
   end-frame verticals and the mid uprights.  Confirm 2" x 2" x 1/8" angle
   carries the server load over the 28.7" span.
5. **I/O relocation** - the upright Torrent's top lid / I/O panel faces up.
   Relocating the Torrent front-panel/top I/O onto the rig is a planned
   future `sim-rig` repo change, not part of this model.
6. **Frame brackets / fasteners** - extrusion corner brackets, gussets and
   shelf-rail bolts are not modelled yet (deferred).
7. **Cables / power / networking / rig accessories** - deferred; not modelled.
8. **Motion envelope assumptions** - the swept check uses the RS ULTIMATE
   rigid-body 6-DOF model from sim-rig @ e2d9fb7 (vendored rs-ultimate @
   2b93f1d / 7986ca1): 7 identical two-piece actuators (cylinder assembly +
   piston rod), with the vertical cylinder assemblies and piston rods
   conservatively treated as riding with the rig, Slick Pod / pivot bridge as
   upper-layer parts, and the horizontal actuators inside the static footprint.
   Evaluated at the default 752 x 1020 mm actuator spacing; widening the
   viewer spacing sliders moves the left vertical actuators outward toward the
   sidecar.  Real actuator compliance and cabling are not modelled; 25 mm is a
   nominal swept clearance, not a safety factor.
9. **Feet / levellers** - the sidecar sits directly on the bottom extrusions
   on the room floor (world Z -300).
