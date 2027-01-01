<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar - design notes (concept v0.4)

Working concept: the narrowest 1530-extrusion sidecar that holds the Fractal
Design Torrent TG inside at the top and a 12U 19-inch server rack at the back.
It parks to the left of the Fortney sim rig (`sim-rig` @ b6874ac, with the
eRacing-Lab RS ULTIMATE Gen 2 motion platform and 3-monitor array).

Units: millimetres (inch source values in brackets). World frame = the
`sim-rig` frame: **X** across (negative = left of the rig), **+Y toward the
pedals = front**, **+Z up**, origin at the rig's rear-left base-frame corner.
The room floor is the bottom of the RS ULTIMATE platform, world **Z = -220**.
Sidecar local frame: X 0..width (0 = outer/left face), Y 0 = back face,
Y = length = front face, Z 0 = floor (world Z -220).

## What changed from v0.3

| Note | v0.4 change |
|---|---|
| "try to make it as narrow as possible" | Width cut 26.0" -> **23.5" (596.9 mm)**; clear opening between the end-frame verticals 584.2 -> **520.7 mm (20.5")**. Height 27.0" and length 54.4" unchanged |
| "I might even end up removing the feet from the pc if its helpful" | Feet removed in the sidecar model (`pc_feet_installed = False`). The 35 mm feet stick 16 mm past the front grille; the footless case spans case z 16..530 = **514 mm across** (the front grille hangs 19 mm below the 495 mm body), so the PC passes the 520.7 mm opening with **3.35 mm each side**. With the feet on (530 mm) the frame would need to be 612.9 mm (24.13") wide |
| "maybe we dont need separate rack rails and we can just do angle iron 'slides' like we were going to do for the pc" | The four off-the-shelf 2.5 mm steel 1.75"-face rack rails are gone. The rack is carried by **four 2" x 2" x 1/8" aluminium angle rails** (same stock as the PC slide rails), 533.4 mm (12U) long, with 36 square cage-nut holes each, one part cut four times. The hole legs overlap the bottom/top long beams by 15.45 mm and their flanges rest on the bottom beam; clear opening between them is **450.0 mm** (standard 19" rack opening) |
| (implied) | End-frame horizontals 26.0" -> **23.5"**; lower front plexi panel 666.4 -> **602.9 mm** wide; slide-rail bearing grows 23.7 -> **47.45 mm** each side; Torrent origin shifts with the X re-centring |

Frame footprint: **596.9 x 1381.76 x 685.8 mm (23.5 x 54.4 x 27.0 in)**;
world placement moved right to X -935.4..-338.5 (frame) because the right
face stays at the motion-clearance line X -335.5.

## Overall dimensions

| Item | mm | inches |
|---|---|---|
| Sidecar frame (12 extrusions) | **596.9 W x 1381.76 L x 685.8 H** | 23.5 x 54.4 x 27.0 |
| Clear width between the end-frame verticals | **520.7** | 20.5 |
| With plexi (3 mm proud each side + front) | 602.9 x 1384.76 x 685.8 | 23.74 x 54.52 x 27.0 |
| With the Torrent inside (PC top 647.7 local) | 602.9 x 1384.76 x 685.8 | 23.74 x 54.52 x 27.0 |
| World placement (frame) | X -935.4..-338.5, Y 148.24..1530.0, Z -220.0..465.8 | - |
| World placement (with plexi) | X -938.4..-335.5, Y 148.24..1533.0, Z -220.0..465.8 | - |
| Front opening (inside the front end frame) | 520.7 x 609.6 | 20.5 x 24.0 |

Vertical stack (local Z) unchanged: bottom end-frame horizontals 0..38.1,
bottom long beams 0..76.2 -> rack rails 76.2..609.6 -> top long beams
609.6..685.8; top end-frame horizontals 647.7..685.8; corner verticals
38.1..647.7; PC top at Z 647.7 (1.5" below the top).

### Width budget

```
 0.0          38.1                                558.8        596.9
 |<- 1.5" 1530 ->|                                 |<- 1.5" 1530 ->|
 |  vertical    |  3.35   [   Torrent 514   ]  3.35  |  vertical    |
 |              |<-41.45      (feet off)      555.45->|              |
                 |<-------------- 520.7 clear -------------->|
```

With the feet installed the Torrent is 530 mm across and does not fit the
520.7 mm opening (it would need a 612.9 mm frame with the same 3.35 mm
clearance). The 16 mm saved is the feet height (35 mm) minus the 19 mm the
front grille/filter hang below the case body bottom.

## 1530 cut list (12 pieces, 9,743.44 mm = 9.743 m, ~50 kg)

| Length (mm) | Inches | Qty | Where |
|---:|---:|---:|---|
| 1229.36 | 48.4 | 4 | Left/right beams between the end frames: bottom-left, bottom-right, top-left, top-right (1.5" wide x 3.0" tall); also the rack's top/bottom rails |
| 596.9 | 23.5 | 4 | End-frame horizontals: front/back x top/bottom (flat 1.5" tall x 3.0" deep) |
| 609.6 | 24.0 | 4 | End-frame corner verticals: front/back x left/right (1.5" wide x 3.0" deep), butted between the horizontals |

Total extrusion length **9,743.44 mm**; at 5.13 kg/m (simplified 1899 mm2
section) about **49.96 kg** of aluminium. No 1530 rack members.

## Junctions

```
FRONT / BACK VIEW (looking along Y)            SIDE VIEW (X = 0 plane, Y to the right = front)
   +------------------------------+              +-------------------------------+   <- Z 685.8 top
   |  top horizontal 1.5" tall    |  <- Z H      | top long rail 48.4" (Z 609.6..685.8) |      +---- front end frame (Y L-76.2..L)
   +--+----------------------+--+                |                                       |      |  top horizontal Z 647.7..685.8
   |v |                      |v |                |  (open top over the PC)              |      +-- front vertical Z 38.1..647.7
   |e |   opening 520.7 x    |e |                |   +-------------------------------+  |      |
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
  (Z 38.1..647.7); the horizontals run the full 596.9 mm width -> 1.5"
  bezel all the way around from front/back.
- **Long beams**: four 48.4" beams butt **between the front and back end
  frames** (local Y 76.2..1305.56): bottom beams top face Z 76.2, top beams
  underside Z 609.6 -> exactly 533.4 mm = 12U of rack height.
- **Rack angle rails**: stand on the bottom beams' top face and end at the
  top beams' underside (see below).

## Rear rack (12U, 19-inch, angle-iron rails, 30.0" bay)

| Item | Value |
|---|---|
| Units | 12U (1U = 44.45 mm) = 533.4 mm between the bottom and top long beams (rack rails Z 76.2..609.6) |
| Hole columns | 465.1248 mm (18.312 in) apart, centred: local X 65.8876 / 531.0124 mm |
| Rack rails | 4 x identical **2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm) aluminium angle** rails, 533.4 mm long, part key `rack-rail-angle-2x2x1-8-533.4` (same stock as the PC slide rails) |
| Holes | 36 square cage-nut holes 9.5 x 9.5 mm (1.2 mm corner radius), 3 per U at Z = u*44.45 + 6.35 / 22.225 / 38.1 mm from the rail bottom; hole row at 43.2376 mm from the outboard bend edge (7.5624 mm from the inboard edge, 2.81 mm material inboard of the 9.5 mm hole) |
| Rail geometry | hole leg (2.0" = 50.8 mm wide, 3.175 mm thick) in the XZ plane carrying the holes; 3.175 mm side flange turning 50.8 mm into the bay on the outboard edge. Local X: left rail 22.65..73.45, right rail 523.45..574.25 |
| Support | Each rail's outboard 15.45 mm of hole leg overlaps the bottom long beam's top face and the top long beam's underside (beams occupy X 0..38.1 and 558.8..596.9); the flange foot (3.175 x 50.8 mm) rests on the bottom beam and picks up the top beam |
| Clear opening | **450.0 mm (17.72")** between the left/right hole legs - the standard 19-inch rack opening; 19" equipment (482.6 mm front panel) ears sit on the hole columns, chassis up to ~450 mm passes between the legs |
| Back pair | Hole face plane at local Y 76.2 (flush with the inner face of the back end frame), facing the back opening; flange runs into the bay to Y 127.0; hole columns at X 65.8876 / 531.0124 |
| PC-side pair | Outer rail face flush with the PC inner face at Y 837.76; flange runs into the bay to Y 786.96 |
| Rack bay | local Y 76.2..837.76 = **761.56 mm (30.0") deep** |
| Back opening | 520.7 x 609.6 mm through the back end frame (gear enters from the back) |
| Gap to the PC | 0 mm (bay flush against the Torrent's inner face) |
| One-part placement | left-back identity; right-back 180 deg about Y; left-PC 180 deg about X; right-PC 180 deg about Z (exact axis permutations, holes stay on the EIA grid) |

The angle rack rail is a simplified fabrication (plain L-section with square
holes); no rack equipment is modelled yet. Mass estimate: 156.5 cm3 per rail
-> **1.69 kg** for four (down from 3.74 kg for the steel rails in v0.3).

## Plexiglass panels (3 mm clear acrylic)

| Panel | Qty | Size (mm) | Position | Holes |
|---|---:|---|---|---|
| Side | 2 | 1361.76 x 630 x 3 (Y 20..1381.76, Z 30..660) | Outside faces of the long rails: X -3..0 and X 596.9..599.9 | 8 x O6.6: Y 150 / 500 / 850 / 1200 on the long-rail slots Z 57.15 (bottom rail upper slot) and Z 628.65 (top rail lower slot) |
| Lower front | 1 | **602.9 x 355 x 3** (X -3..599.9, Z 40..395) | Front faces of the front end-frame verticals, Y 1381.76..1384.76 | 4 x O6.6: X 19.05 / 577.85 (vertical slot centres), Z 110 / 330 |

The lower front panel's top edge (395) stays 10.7 mm below the PC underside
(405.7) so the PC slides out above it. Top and back stay open.

## Torrent TG inside at the top, flush with the front, feet removed

- Variant: `fractal-torrent` `VARIANTS["tg"]` (4 mm tempered glass both
  sides, 11.1 kg) with the 4 `foot` bodies omitted (`pc_feet_installed =
  False`); 23 bodies / 118 solids in the assembly.
- Local box: **X 41.45..555.45, Y 837.76..1381.76, Z 405.7..647.7**.
  World box: **X -893.95..-379.95, Y 986.0..1530.0, Z 185.7..427.7**.
  Across X: **514 mm** = case z 16..530 (front grille lowest point to top
  lid; the case-frame origin z = 0 is 16 mm outboard of the PC's left face).
- **1.5" below the top**: local Z top 647.7 = frame top 685.8 - 38.1.
- **Flush with the front**: case rear (I/O) face at local Y 1381.76 = the
  sidecar front face; the front top horizontal (Y 1305.56..1381.76,
  Z 647.7..685.8) is the 1.5" lip it passes under.
- Orientation: case x -> world -Z (left glass panel up, right panel on the
  rails), case y -> world +Y (rear I/O at the front, pedal end), case z ->
  world +X (top-panel controls face the rig).
- Slide-out: front opening 520.7 wide x 609.6 tall; the 514 mm-wide PC passes
  with **3.35 mm each side**, flush under the top bezel (0 mm nominal
  clearance - allow 1-2 mm shim in the real build); forward sweep is clear of
  frame and plexi. The rack bay starts flush at the PC's inner face
  (Y 837.76).
- Feet: with the 4 feet installed the PC is 530 mm across and would need a
  612.9 mm frame; removing them is what buys the 16 mm.
- Slide rails (provisional): two 2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm)
  aluminium angle rails, **544 mm long**, local Y 837.76..1381.76 (flush from
  the PC inner face to the front face). Top flange face at Z 405.7 = PC
  underside; bearing **47.45 mm** under each long edge (flanges reach to
  X 88.9 and 508.0). The front 76.2 mm of each rail lies flat on the inner
  face of a front end-frame vertical (X 38.1..41.275 and
  555.625..558.8, Z 354.9..402.525) for two bolts each. Own part key
  (`slide-rail-angle-2x2x1-8-544`) and viewer layer (`slide_rails`).

## Rig motion and swept clearance

Reference: `sim-rig` @ b6874ac (85 rig bodies + 42 RS ULTIMATE bottom-assembly
solids + 4 vertical actuators + 12 LG 27GP83B-B monitor solids = 143 solids,
envelope X -580.73..1160.73, Y 0..1530, Z -220..1242.4). Motion kinematics
mirror `rs-ultimate` @ b7fad8a (`tools/motion.js`), implemented in
`sim_rig_sidecar/motion.py`.

| Actuators (RS ULTIMATE Gen 2) | Geometry |
|---|---|
| 4 vertical, 150 mm stroke (+/-75 mm) | Pucks world X 290 +/- 376, Y 725 +/- 510; vertical corner travel `heave +/- 510*pitch_rad +/- 376*roll_rad`; foot plane Z -20 |
| 2 Traction-Loss, 100 mm working stroke (+/-50 mm) | Rod eyes world (122, 980) and (458, 470), trunnions 450 mm outboard in +X / -X; extension `|eye' - trunnion| - 450` |
| 1 Surge, 100 mm working stroke (+/-50 mm) | Rod eye world (290, 205), trunnion (290, 655); extension `|eye' - trunnion| - 450` |

What moves with which pose:

- `rig` group (chassis, monitors, vertical actuator cylinders): upper-layer
  plan transform (sway + surge + yaw) plus heave and pitch/roll about the foot
  plane Z -20;
- `upper` group (upper-layer D/E beams, slick tyres, pucks, Omni Pod, pivot
  bridge, clevises, vertical actuator rods): sway/surge/yaw only;
- `horizontal` group (TL and Surge actuators) and the bottom layer: stay
  inside the static platform footprint (X -260..840, Y 30..1420).

The pose domain is the exact 7-actuator-feasible set: `|heave| + 510|pitch| +
376|roll| <= 75 mm` and the three horizontal extensions within +/-50 mm.
Pure-axis travel allowed by the actuators: heave +/-75 mm, pitch up to
+/-8.43 deg, roll up to +/-11.43 deg, yaw up to about +11.7 / -11.5 deg,
surge and sway +/-50 mm (not at the same time).

`swept_envelope` sweeps every rig body's vertices over that domain, restricted
to the sidecar's Y/Z window (Y 148.24..1533.0, Z -220..465.8 - unchanged by
v0.4 because the length, height and world Z stay the same):

| Item | Value |
|---|---|
| Worst-case left reach | **X = -325.47 mm** (fine tessellation); body-vertex check in the fit report gives **-325.25 mm** |
| Reference constant | `RIG_SWEPT_LEFT_X_MM` = **-325.5 mm** |
| Worst body / point | Left vertical actuator cylinder, top-left corner (-123.7, 184.6, 532) local |
| Worst pose | heave 0.00, pitch 0.00, roll **-11.43 deg** (left side down, full budget), surge **-48.80 mm**, sway **-3.49 mm**, yaw **-11.46 deg** |
| Upper-layer reach | X = -290.42 mm (upper-layer D-beam corner, yaw -11.46 deg / sway -3.49) |
| Static reach | X = -260.0 mm (RS platform bottom layer) |
| Sidecar right face | X = -325.5 - 10.0 = **-335.5 mm** -> **10.03 mm** clearance to the fine swept reach, **10.25 mm** in the vertex-based check |
| Rest gaps | 75.5 mm to the static RS platform footprint (-260), 295.5 mm to the rig's left uprights (-40) |

The narrowing does not change the motion clearance: the right face stays at
X -335.5 (the left face moves right from -1001.9 to -938.4 with the 26 mm
narrower frame), and the sidecar's Y/Z window is unchanged.

Monitors: at rest the left monitor arm is X -580.73..-142.32, Y 272.91..711.32,
Z 1020..1100; left VESA plate X -358.49..-200.10, Y 392.19..550.59,
Z 950..1170; left pivot bolt X -229.64..-217.64, Y 624..636, Z 970..1066;
monitor shells Z 877.6..1242.4. The sidecar top is world Z 465.8, so the
static gaps are 411.8 mm (shells) / 484.2 mm (VESA) / 554.2 mm (arm); the
swept-envelope check covers the monitors in motion too.

## Mass estimate (planning only)

| Part | kg |
|---|---:|
| 1530 extrusions (9.743 m at 5.13 kg/m, simplified section) | 49.96 |
| Aluminium angle rack rails (4 x 156.5 cm3 at 2.70 g/cm3) | 1.69 |
| Plexiglass (PMMA 1.19 g/cm3, 3 mm: 2 sides + 602.9 x 355 lower front) | 6.89 |
| Aluminium angle slide rails (2 x 312.5 mm2 x 544 mm, 2.70 g/cm3) | 0.92 |
| Sidecar subtotal | 59.45 |
| Torrent TG (published with feet; feet removed ~negligible) | 11.10 |
| **Total** | **70.55** |

## Open questions / next steps

1. **Width margin** - 3.35 mm each side is tight (0.13"): fine if the PC is
   guided on the rails, but check the Torrent's real width (panel clips,
   glass thickness tolerances) before cutting 23.5" horizontals. The frame
   could go to 23.5" only with the feet off; if the feet stay on, 24.13"
   (612.9 mm) is the minimum with the same clearance.
2. **Angle rack rails** - the four angle rails are a first-pass fabrication.
   Decide how they fix to the bottom/top long beams (T-nuts/bolts through the
   15.45 mm overlap and flange foot), whether 3.175 mm aluminium angle is
   stiff enough for loaded gear, and whether the PC-side pair is needed at
   all for shallow (<= 30") gear. Real rack ears/cage nuts are 9.5 mm square;
   standard 10-32 or M6 cage nuts fit.
3. **Slide rails** - 2" x 2" x 1/8" angle, 544 mm, bolted only to the front
   verticals (76.2 mm overlap); the rear 467.8 mm is unsupported. A rear
   hanger/bracket from the rack area, full-length rails or drawer slides may
   be wanted once the PC load is known.
4. **PC top clearance** - the PC top is nominally flush with the underside of
   the 1.5" front top bezel (0 mm); lower the rails 1-2 mm for running
   clearance.
5. **Motion envelope assumptions** - the swept check uses the RS ULTIMATE
   rigid-body 6-DOF model (sim-rig's vendored single-piece RS blockouts, with
   vertical actuators conservatively treated as riding with the rig). Real
   actuator compliance, cabling and any overhang beyond the CAD bodies are
   not modelled; 10 mm is a nominal swept clearance, not a safety factor.
6. **Front bay under the PC** - open floor-to-PC inside the frame below the
   PC; could take a shelf or UPS.
7. **Feet / levellers** - sits directly on the bottom extrusions on the room
   floor (world Z -220).
8. **Rig-side plexi** - right side panel is 295.5 mm from the rig's uprights
   and 75.5 mm from the RS platform at rest; confirm cable access from the
   rig.
