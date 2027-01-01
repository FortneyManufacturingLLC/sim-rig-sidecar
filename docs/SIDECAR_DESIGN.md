<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Sim-Rig-Sidecar - design notes (concept v0.3)

Working concept: a 1530-extrusion sidecar that parks to the left of the
Fortney sim rig (`sim-rig` @ b6874ac, with the eRacing-Lab RS ULTIMATE Gen 2
motion platform and 3-monitor array), carries a 12U 19-inch server rack at
the back on four off-the-shelf vertical rack rails, has 3 mm clear plexiglass
panels, and holds the Fractal Design Torrent TG **inside the enclosure at the
very top** - 1.5" below the top of the frame, pushed all the way forward
(rear face flush with the sidecar front face) so it slides out the front (the
pedal end of the rig).

Units: millimetres (inch source values in brackets). World frame = the
`sim-rig` frame: **X** across (negative = left of the rig), **+Y toward the
pedals = front**, **+Z up**, origin at the rig's rear-left base-frame corner.
The room floor is the bottom of the RS ULTIMATE platform, world **Z = -220**.
Sidecar local frame: X 0..width (0 = outer/left face), Y 0 = back face,
Y = length = front face, Z 0 = floor (world Z -220).

## What changed from v0.2

| Note | v0.3 change |
|---|---|
| "push the pc back ... flush with the front of the chassis" | Torrent moved 76.2 mm forward: rear (I/O) face at local Y = length (1381.76), flush with the front face; `pc_y0` = 837.76 |
| "server rack in the back should be flush with the front ... reuse the left/right beams ... vertical beams ... off the shelf rack rails" | All eight 1530 rack members deleted. The four long beams are the rack's top and bottom rails (exactly 12U between them); the rack is carried by four off-the-shelf 12U vertical rack rails at the EIA hole columns, and the bay runs 761.56 mm (30.0") from the back end frame flush to the PC's inner face |
| (implied) | 1530 frame is now **12 pieces** (was 20): 4 x 48.4" + 4 x 26.0" + 4 x 24.0", 9,997.44 mm (~51 kg) |
| slide rails | Shortened to 544 mm (Y 837.76..1381.76), flush from the PC inner face to the front face; 76.2 mm bolt overlap on the front verticals |
| "switch the racing sim over to the sim-rig repo with its full motion setup and what not" | `sim-rig` pin moved a689f7a -> **b6874ac**: shared wheel/monitor uprights, 45 deg LG 27GP83B-B triple monitors and the RS ULTIMATE Gen 2 nodes (bottom assembly + 4 vertical actuators). Viewer `sim_rig` node now has all **143 solids** |
| "make sure the box is as close as we can get without hitting the rig at full range of rig motion" | Sidecar now stands on the room floor (**Z -220**) and is placed by swept-envelope clearance: right face X **-335.5** clears the rig's worst-case left reach (-325.47 mm over all 7-actuator-feasible poses) by **10.0 mm**. Rest gap to the static RS platform (X -260) is 75.5 mm |

Frame footprint stayed 26.0 x 54.4 x 27.0 in (660.4 x 1381.76 x 685.8 mm);
only its world placement moved (left by 267.5 mm and down 220 mm).

## Overall dimensions

| Item | mm | inches |
|---|---|---|
| Sidecar frame (12 extrusions) | **660.4 W x 1381.76 L x 685.8 H** | 26.0 x 54.4 x 27.0 |
| With plexi (3 mm proud each side + front) | 666.4 x 1384.76 x 685.8 | 26.24 x 54.52 x 27.0 |
| With the Torrent inside (PC top 647.7 local) | 666.4 x 1384.76 x 685.8 | 26.24 x 54.52 x 27.0 |
| World placement (frame) | X -998.9..-338.5, Y 148.24..1530.0, Z -220.0..465.8 | - |
| World placement (with plexi) | X -1001.9..-335.5, Y 148.24..1533.0, Z -220.0..465.8 | - |
| Clear width between long rails / inside of end frames | **584.2** | 23.0 |
| Front opening (inside the front end frame) | 584.2 x 609.6 | 23.0 x 24.0 |

Vertical stack (local Z): bottom end-frame horizontals 0..38.1, bottom long
beams 0..76.2 -> rack rails 76.2..609.6 -> top long beams 609.6..685.8; top
end-frame horizontals 647.7..685.8; end-frame corner verticals 38.1..647.7.
The PC top sits at Z 647.7, exactly under the top horizontals, 38.1 mm (1.5")
below the very top.

## 1530 cut list (12 pieces, 9,997.44 mm = 10.00 m, ~51 kg)

| Length (mm) | Inches | Qty | Where |
|---:|---:|---:|---|
| 1229.36 | 48.4 | 4 | Left/right beams between the end frames: bottom-left, bottom-right, top-left, top-right (1.5" wide x 3.0" tall); also the rack's top/bottom rails |
| 660.4 | 26.0 | 4 | End-frame horizontals: front/back x top/bottom (flat 1.5" tall x 3.0" deep) |
| 609.6 | 24.0 | 4 | End-frame corner verticals: front/back x left/right (1.5" wide x 3.0" deep), butted between the horizontals |

Total extrusion length 9,997.44 mm; at 5.13 kg/m (simplified 1899 mm2
section) about **51.26 kg** of aluminium. No 1530 rack members.

## Junctions (v0.3 corner scheme)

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
  frames** (local Y 76.2..1305.56). A beam's 38.1 x 76.2 end face lands half
  on the end-frame horizontal and half on the vertical.
- **Rack height**: bottom beams top at Z 76.2, top beams underside at
  Z 609.6 -> exactly 533.4 mm = 12U. The rack rails stand on the bottom beams'
  top plane and end at the top beams' underside.
- **Rack rails** (steel) bolt to the inner faces of the long beams / end
  frames; no additional 1530 members.

## Rear server rack (12U, 19-inch, 30-inch bay)

| Item | Value |
|---|---|
| Units | 12U (1U = 44.45 mm) = 533.4 mm between the bottom and top long beams (rack rails Z 76.2..609.6) |
| Hole columns | 465.1248 mm (18.312 in) apart, centred: local X 97.6376 / 562.7624 mm |
| Vertical rack rails | 4 x identical off-the-shelf 12U rails, part key `rack-rail-19in-12u-vertical` |
| Rail section | L-section, 2.5 mm steel: 44.45 mm (1.75") hole face x 50.8 mm (2.0") flange; 533.4 mm tall |
| Rail holes | 36 square cage-nut holes 9.5 x 9.5 mm (1.2 mm corner radius), 3 per U at Z = u*44.45 + 6.35 / 22.225 / 38.1 mm from the rail bottom (EIA-310 pattern, symmetric about rail mid-height) |
| Back pair | Hole face plane at local Y 76.2 (flush with the inner face of the back end frame), facing the back opening; flange runs into the bay to Y 127.0; hole columns at X 97.6376 / 562.7624 |
| PC-side pair | Outer rail face flush with the PC inner face at Y 837.76; flange runs into the bay to Y 786.96 |
| Rack bay | local Y 76.2..837.76 = **761.56 mm (30.0") deep** |
| Back opening | 584.2 x 609.6 mm through the back end frame (gear enters from the back) |
| Gap to the PC | 0 mm (bay flush against the Torrent's inner face) |
| One-part placement | left-back identity; right-back 180 deg about Y; left-PC 180 deg about X; right-PC 180 deg about Z (exact axis permutations, so the hole pattern stays on the EIA grid) |

The rack rail is a simplified blockout (flat face + flange + square holes);
no rack equipment is modelled yet. Mass estimate: 119.0 cm3 per rail ->
**3.74 kg** for four.

## Plexiglass panels (3 mm clear acrylic)

| Panel | Qty | Size (mm) | Position | Holes |
|---|---:|---|---|---|
| Side | 2 | 1361.76 x 630 x 3 (Y 20..1381.76, Z 30..660) | Outside faces of the long rails: X -3..0 and X 660.4..663.4 | 8 x O6.6: Y 150 / 500 / 850 / 1200 on the long-rail slots Z 57.15 (bottom rail upper slot) and Z 628.65 (top rail lower slot) |
| Lower front | 1 | 666.4 x 355 x 3 (X -3..663.4, Z 40..395) | Front faces of the front end-frame verticals, Y 1381.76..1384.76 | 4 x O6.6: X 19.05 / 641.35 (vertical slot centres), Z 110 / 330 |

The lower front panel's top edge (395) stays 10.7 mm below the PC underside
(405.7) so the PC slides out above it. Top and back stay open.

## Torrent TG inside at the top, flush with the front

- Variant: `fractal-torrent` `VARIANTS["tg"]` (4 mm tempered glass both
  sides, 11.1 kg), 122 solids.
- Local box: **X 65.2..595.2, Y 837.76..1381.76, Z 405.7..647.7**.
  World box: **X -933.7..-403.7, Y 986.0..1530.0, Z 185.7..427.7**.
- **1.5" below the top**: local Z top 647.7 = frame top 685.8 - 38.1.
- **Flush with the front**: case rear (I/O) face at local Y 1381.76 = the
  sidecar front face; the front top horizontal (Y 1305.56..1381.76,
  Z 647.7..685.8) is the 1.5" lip it passes under.
- Orientation: case x -> world -Z (left glass panel up, right panel on the
  rails), case y -> world +Y (rear I/O at the front, pedal end), case z ->
  world +X (top-panel controls face the rig).
- Slide-out: front opening 584.2 wide x 609.6 tall; PC 530 wide passes with
  27.1 mm each side, flush under the top bezel (0 mm nominal clearance - allow
  1-2 mm shim in the real build); forward sweep is clear of frame and plexi.
  The rack bay starts flush at the PC's inner face (Y 837.76).
- Slide rails (provisional): two 2" x 2" x 1/8" (50.8 x 50.8 x 3.175 mm)
  aluminium angle rails, **544 mm long**, local Y 837.76..1381.76 (flush from
  the PC inner face to the front face). Top flange face at Z 405.7 = PC
  underside; bearing 23.7 mm under each long edge (flanges reach to X 88.9 and
  571.5). The front 76.2 mm of each rail lies flat on the inner face of a
  front end-frame vertical (X 38.1..41.275 and 619.125..622.3,
  Z 354.9..402.525) for two bolts each. Own part key
  (`slide-rail-angle-2x2x1-8-544`) and viewer layer (`slide_rails`).

## Rig motion and swept clearance (v0.3)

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

The pose domain is the exact 7-actuator-feasible set (not just the viewer's
pure-axis slider limits): `|heave| + 510|pitch| + 376|roll| <= 75 mm` and the
three horizontal extensions within +/-50 mm. Pure-axis travel allowed by the
actuators: heave +/-75 mm, pitch up to +/-8.43 deg, roll up to +/-11.43 deg,
yaw up to about +11.7 / -11.5 deg, surge and sway +/-50 mm (not at the same
time).

`swept_envelope` sweeps every rig body's vertices over that domain, restricted
to the sidecar's Y/Z window (Y 148.24..1533.0, Z -220..465.8):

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

Monitors: at rest the left monitor arm is X -580.73..-142.32, Y 272.91..711.32,
Z 1020..1100; left VESA plate X -358.49..-200.10, Y 392.19..550.59,
Z 950..1170; left pivot bolt X -229.64..-217.64, Y 624..636, Z 970..1066;
monitor shells Z 877.6..1242.4. The sidecar top is world Z 465.8, so the
static gaps are 411.8 mm (shells) / 484.2 mm (VESA) / 554.2 mm (arm); the
swept-envelope check covers the monitors in motion too (they remain above the
sidecar window).

## Mass estimate (planning only)

| Part | kg |
|---|---:|
| 1530 extrusions (10.00 m at 5.13 kg/m, simplified section) | 51.26 |
| Steel 12U rack rails (4 x 119.0 cm3 at 7.85 g/cm3) | 3.74 |
| Plexiglass (PMMA 1.19 g/cm3, 3 mm: 2 sides + lower front) | 6.97 |
| Aluminium angle slide rails (2 x 312.5 mm2 x 544 mm, 2.70 g/cm3) | 0.92 |
| Sidecar subtotal | 62.88 |
| Torrent TG | 11.10 |
| **Total** | **73.98** |

## Open questions / next steps

1. **Slide rails** - 2" x 2" x 1/8" angle, 544 mm, bolted only to the front
   verticals (76.2 mm overlap); the rear 467.8 mm is unsupported. A rear
   hanger/bracket from the rack-area beams, full-length rails or drawer
   slides may be wanted once the PC load is known.
2. **PC top clearance** - the PC top is nominally flush with the underside of
   the 1.5" front top bezel (0 mm); lower the rails 1-2 mm for running
   clearance.
3. **Rack rails** - the section is a simplified L-angle (44.45 x 50.8 x 2.5 mm,
   square holes only). Pick the real off-the-shelf part (mounting ears/bracket
   pattern, cage nuts or threaded holes) and confirm how it fixes to the 1530
   beams; no rack gear presets are modelled yet.
4. **Motion envelope assumptions** - the swept check uses the RS ULTIMATE
   rigid-body 6-DOF model (sim-rig's vendored single-piece RS blockouts, with
   vertical actuators conservatively treated as riding with the rig). Real
   actuator compliance, cabling and any seat/wheel/pedal overhang beyond the
   CAD bodies (and the documented chassis-to-E-rail interference at extreme
   roll) are not modelled; 10 mm is a nominal swept clearance, not a safety
   factor. If the real rig cannot reach full roll, the sidecar can move closer.
5. **Feet / levellers** - sits directly on the bottom extrusions on the room
   floor (world Z -220).
6. **Rig-side plexi** - right side panel is 295.5 mm from the rig's uprights
   and 75.5 mm from the RS platform at rest; confirm cable access from the
   rig.
