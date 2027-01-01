# SPDX-License-Identifier: CERN-OHL-S-2.0
"""6-DOF rig motion on the eRacing-Lab RS ULTIMATE Gen 2 platform.

Mirrors the actuator kinematics of ``rs-ultimate/tools/motion.js`` (rs-ultimate
@ 7986ca1, vendor copy in sim-rig @ a6bb4ee) in the sim-rig world frame (+X
across the rig, +Y toward the pedals, +Z up, room floor at Z = -300 mm: the
RS origin sits at (290, 725, -300) = ``TK_RACING_PRO_OFFSET_MM`` with the
cockpit base frame mounted at RS Z 300).  Evaluated at the default 752 x 1020
mm actuator spacing; the viewer's spacing sliders can widen it to 826 x 1100
mm, which moves the left vertical actuators further out toward the sidecar, so
the swept clearance below is the default-spacing figure.

Pose inputs (each centred on 0):

========  ======  =========================================================
heave     mm      + up
pitch     deg     + lean back (rear down, front up) about the actuator feet
roll      deg     + right side down (left side up)
surge     mm      + rearward (+Y in the sim-rig frame)
sway      mm      + right (+X)
yaw       deg     + nose right (clockwise seen from above)
========  ======  =========================================================

Actuator limits (the true feasible pose set is bounded by all seven):

* four vertical actuators at the suspension pucks (world X 290 +/- 376,
  Y 725 +/- 510), 150 mm stroke -> +-75 mm: corner travel
  ``heave +/- 510*pitch_rad +/- 376*roll_rad`` (four sign combinations);
* two Traction-Loss actuators (neutral rod eyes at world (122, 980) and
  (458, 470)) and one Surge actuator (eye at (290, 205)), 100 mm working
  stroke -> +-50 mm: exact eye-to-trunnion distance change
  ``|eye' - trunnion| - 450`` where ``eye'`` follows the upper layer
  (sway, surge, yaw).

What moves (all 7 actuators are the same two-piece RS unit: cylinder assembly
+ piston rod with conical foot):

* ``rig``      - the chassis, monitors and the four vertical actuator
  cylinder assemblies (plus their piston rods, conservatively grouped here):
  upper-layer plan transform (sway/surge/yaw) plus heave and pitch/roll about
  the foot plane at world Z = -100 mm (RS Z 200 - 300);
* ``upper``    - upper-layer frame (D/E extrusions), slick tyres, suspension
  pucks, Slick Pod / Omni Pod, pivot bridge, clevises and upper mounts:
  sway/surge/yaw only (the Slick Pod and pivot bridge actually stay put in
  surge; treating them as upper is conservative for the Y-window check);
* ``horizontal`` - the 2 TL + 1 Surge actuator cylinder assemblies pivot and
  their rods follow the upper clevises (they stay inside the static platform
  footprint);
* ``static``   - bottom layer, corner brackets, sliding plates, lower mounts.

The viewer slider ranges are the pure-axis feasible travels rounded;
:func:`pose_feasible` uses the exact 7-actuator limits, which is what
"full range of rig motion" means for the clearance check.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

#: RS ULTIMATE Gen 2 platform position in the sim-rig frame.
PLATFORM_CENTRE_X_MM = 290.0
PLATFORM_CENTRE_Y_MM = 725.0
#: Actuator-foot plane: RS model Z = 200, offset -300 into the sim-rig frame.
PIVOT_Z_MM = -100.0
PIVOT_MM = (PLATFORM_CENTRE_X_MM, PLATFORM_CENTRE_Y_MM, PIVOT_Z_MM)
#: Vertical actuator positions relative to the platform centre and stroke.
PUCK_HALF_X_MM = 376.0
PUCK_HALF_Y_MM = 510.0
VERTICAL_STROKE_MM = 150.0
VERTICAL_HALF_MM = VERTICAL_STROKE_MM / 2.0  # 75
#: Working stroke of the three auxiliary actuators.
HORIZONTAL_STROKE_MM = 100.0
HORIZONTAL_HALF_MM = HORIZONTAL_STROKE_MM / 2.0  # 50
TL_ARM_MM = 255.0
TL_EYE_X_MM = 168.0
SURGE_EYE_Y_MM = -520.0
TRUNNION_LEG_MM = 450.0

#: Horizontal actuators in the sim-rig frame: (name, eye (x, y), trunnion (x, y)).
HORIZONTAL_ACTUATORS: tuple[tuple[str, tuple[float, float], tuple[float, float]], ...] = (
    (
        "tl_rear",
        (PLATFORM_CENTRE_X_MM - TL_EYE_X_MM, PLATFORM_CENTRE_Y_MM + TL_ARM_MM),  # (122, 980)
        (PLATFORM_CENTRE_X_MM - TL_EYE_X_MM + TRUNNION_LEG_MM, PLATFORM_CENTRE_Y_MM + TL_ARM_MM),  # (572, 980)
    ),
    (
        "tl_front",
        (PLATFORM_CENTRE_X_MM + TL_EYE_X_MM, PLATFORM_CENTRE_Y_MM - TL_ARM_MM),  # (458, 470)
        (PLATFORM_CENTRE_X_MM + TL_EYE_X_MM - TRUNNION_LEG_MM, PLATFORM_CENTRE_Y_MM - TL_ARM_MM),  # (8, 470)
    ),
    (
        "surge",
        (PLATFORM_CENTRE_X_MM, PLATFORM_CENTRE_Y_MM + SURGE_EYE_Y_MM),  # (290, 205)
        (PLATFORM_CENTRE_X_MM, PLATFORM_CENTRE_Y_MM + SURGE_EYE_Y_MM + TRUNNION_LEG_MM),  # (290, 655)
    ),
)

#: Pure-axis viewer slider ranges (rounded from the actuator-limited travel).
PITCH_SLIDER_LIMIT_DEG = 8.4
ROLL_SLIDER_LIMIT_DEG = 11.4
YAW_SLIDER_LIMIT_DEG = 10.0


@dataclass(frozen=True)
class Pose:
    """One 6-DOF rig pose (mm / degrees, each centred on 0)."""

    heave: float = 0.0
    pitch: float = 0.0
    roll: float = 0.0
    surge: float = 0.0
    sway: float = 0.0
    yaw: float = 0.0


NEUTRAL = Pose()


@dataclass(frozen=True)
class StrokeState:
    """All seven actuator strokes (mm, signed; + = extension) for a pose."""

    vertical: dict[str, float]
    horizontal: dict[str, float]

    @property
    def max_vertical_abs(self) -> float:
        return max(abs(v) for v in self.vertical.values())

    @property
    def max_horizontal_abs(self) -> float:
        return max(abs(v) for v in self.horizontal.values())


def vertical_strokes(pose: Pose) -> dict[str, float]:
    """Corner travel (mm) of the four vertical actuators: FL, FR, RR, RL."""
    p = PUCK_HALF_Y_MM * math.radians(pose.pitch)
    r = PUCK_HALF_X_MM * math.radians(pose.roll)
    h = pose.heave
    return {"FL": h + p + r, "FR": h + p - r, "RR": h - p - r, "RL": h - p + r}


def horizontal_extensions(pose: Pose) -> dict[str, float]:
    """Signed extension (mm) of the two TL actuators and the Surge actuator."""
    psi = math.radians(pose.yaw)
    c, s = math.cos(psi), math.sin(psi)
    out: dict[str, float] = {}
    for name, (ex, ey), (tx, ty) in HORIZONTAL_ACTUATORS:
        xr = ex - PLATFORM_CENTRE_X_MM
        yr = ey - PLATFORM_CENTRE_Y_MM
        bx = c * xr - s * yr + pose.sway + PLATFORM_CENTRE_X_MM
        by = s * xr + c * yr + pose.surge + PLATFORM_CENTRE_Y_MM
        out[name] = math.hypot(bx - tx, by - ty) - TRUNNION_LEG_MM
    return out


def strokes(pose: Pose) -> StrokeState:
    """All seven actuator strokes for ``pose``."""
    return StrokeState(vertical_strokes(pose), horizontal_extensions(pose))


def pose_feasible(pose: Pose, tol: float = 1e-6) -> bool:
    """True when every one of the seven actuators stays inside its stroke."""
    state = strokes(pose)
    return (
        state.max_vertical_abs <= VERTICAL_HALF_MM + tol
        and state.max_horizontal_abs <= HORIZONTAL_HALF_MM + tol
    )


# --------------------------------------------------------------------- transforms
def vertical_rotation(pitch_deg: float, roll_deg: float) -> np.ndarray:
    """Rotation matrix ``Rx(-pitch) @ Ry(roll)`` (about the foot-plane pivot)."""
    p = math.radians(pitch_deg)
    r = math.radians(roll_deg)
    cp, sp = math.cos(p), math.sin(p)
    cr, sr = math.cos(r), math.sin(r)
    return np.array(
        [
            [cr, 0.0, sr],
            [-sp * sr, cp, sp * cr],
            [-cp * sr, -sp, cp * cr],
        ]
    )


def upper_points(points: np.ndarray, pose: Pose) -> np.ndarray:
    """Apply the upper-layer plan transform (sway, surge, yaw) to world points."""
    pts = np.atleast_2d(np.asarray(points, dtype=float))
    psi = math.radians(pose.yaw)
    c, s = math.cos(psi), math.sin(psi)
    dx = pts[:, 0] - PLATFORM_CENTRE_X_MM
    dy = pts[:, 1] - PLATFORM_CENTRE_Y_MM
    out = pts.copy()
    out[:, 0] = c * dx - s * dy + PLATFORM_CENTRE_X_MM + pose.sway
    out[:, 1] = s * dx + c * dy + PLATFORM_CENTRE_Y_MM + pose.surge
    return out


def rig_points(points: np.ndarray, pose: Pose) -> np.ndarray:
    """Apply the full rig transform (heave/pitch/roll then upper) to world points."""
    pts = np.atleast_2d(np.asarray(points, dtype=float))
    rot = vertical_rotation(pose.pitch, pose.roll)
    pivot = np.array(PIVOT_MM)
    q = (pts - pivot) @ rot.T + pivot
    q[:, 2] += pose.heave
    return upper_points(q, pose)


def upper_xy_reach(
    dx: np.ndarray,
    dy: np.ndarray,
    yaw_deg: np.ndarray,
    sway: np.ndarray,
) -> np.ndarray:
    """World X after the upper plan transform for relative offsets (dx, dy)."""
    yaw = np.radians(np.asarray(yaw_deg, dtype=float))
    c, s = np.cos(yaw), np.sin(yaw)
    return PLATFORM_CENTRE_X_MM + c * dx - s * dy + sway


# ------------------------------------------------------------------ horizontal domain
def _horizontal_frontier_numpy(
    yaw_grid: np.ndarray,
    surge_grid: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Minimum feasible sway and its surge interval for every yaw.

    For each yaw the allowed sway of one horizontal actuator at a given surge is
    ``|sway - A| in [sqrt(400^2 - B^2), sqrt(500^2 - B^2)]`` (the eye must stay
    between 400 and 500 mm from the trunnion).  The three actuators' outer
    intervals are intersected and the inner (too-close) holes stepped out of.
    Returns ``(fsway, ok)``: the minimum feasible sway (NaN where no pose is
    feasible) and a boolean feasibility mask per yaw.
    """
    yaws = np.asarray(yaw_grid, dtype=float)
    surge = np.asarray(surge_grid, dtype=float)
    n_y, n_s = len(yaws), len(surge)
    psi = np.radians(yaws)[:, None]
    c, s = np.cos(psi), np.sin(psi)
    L = np.full((n_y, n_s), -1e9)
    U = np.full((n_y, n_s), 1e9)
    holes = []
    for _name, (ex, ey), (tx, ty) in HORIZONTAL_ACTUATORS:
        xr = ex - PLATFORM_CENTRE_X_MM
        yr = ey - PLATFORM_CENTRE_Y_MM
        ax = c * xr - s * yr  # eye x offset before sway
        ay = s * xr + c * yr  # eye y offset before surge
        A = tx - (ax + PLATFORM_CENTRE_X_MM)
        B = ty - (ay + surge[None, :] + PLATFORM_CENTRE_Y_MM)
        b2 = B * B
        r_out = np.sqrt(np.maximum(0.0, (TRUNNION_LEG_MM + HORIZONTAL_HALF_MM) ** 2 - b2))
        L = np.maximum(L, A - r_out)
        U = np.minimum(U, A + r_out)
        inside = b2 < (TRUNNION_LEG_MM - HORIZONTAL_HALF_MM) ** 2
        r_in = np.sqrt(np.maximum(0.0, (TRUNNION_LEG_MM - HORIZONTAL_HALF_MM) ** 2 - b2))
        holes.append((inside, A - r_in, A + r_in))
    valid = (L <= U) & np.isfinite(L) & np.isfinite(U)
    for _ in range(4):
        moved = False
        for inside, lo, hi in holes:
            m = valid & inside & (L > lo) & (L < hi)
            if m.any():
                L = np.where(m, hi, L)
                moved = True
        valid = (L <= U) & np.isfinite(L) & np.isfinite(U)
        if not moved:
            break
    big = 1e9
    score = np.where(valid, L, big)
    idx = np.argmin(score, axis=1)
    rows = np.arange(n_y)
    ok = valid.any(axis=1)
    fsway = np.where(ok, score[rows, idx], np.nan)
    return fsway, ok


def horizontal_feasible(yaw_deg, sway, surge) -> np.ndarray:
    """Boolean feasibility of broadcastable (yaw deg, sway mm, surge mm) arrays."""
    yaw = np.radians(np.asarray(yaw_deg, dtype=float))
    sway = np.asarray(sway, dtype=float)
    surge = np.asarray(surge, dtype=float)
    yaw, sway, surge = np.broadcast_arrays(yaw, sway, surge)
    c, s = np.cos(yaw), np.sin(yaw)
    ok = np.ones(yaw.shape, dtype=bool)
    for _name, (ex, ey), (tx, ty) in HORIZONTAL_ACTUATORS:
        xr = ex - PLATFORM_CENTRE_X_MM
        yr = ey - PLATFORM_CENTRE_Y_MM
        bx = c * xr - s * yr + sway + PLATFORM_CENTRE_X_MM
        by = s * xr + c * yr + surge + PLATFORM_CENTRE_Y_MM
        ext = np.abs(np.hypot(bx - tx, by - ty) - TRUNNION_LEG_MM)
        ok &= ext <= HORIZONTAL_HALF_MM + 1e-9
    return ok


def feasible_surge_interval(yaw_deg: float, sway: float, step: float = 0.02) -> tuple[float, float] | None:
    """Feasible surge interval at a fixed yaw/sway (fine grid scan), or None."""
    surge = np.arange(-HORIZONTAL_HALF_MM, HORIZONTAL_HALF_MM + 1e-9, step)
    ok = horizontal_feasible(yaw_deg, sway, surge)
    if not ok.any():
        return None
    s = surge[ok]
    return float(s.min()), float(s.max())


# ------------------------------------------------------------------- swept envelope
@dataclass(frozen=True)
class SweptEnvelope:
    """Leftmost reach of the rig over its full actuator-feasible motion range."""

    left_x_mm: float
    pose: Pose
    body: str
    point_mm: tuple[float, float, float]
    sway_mm: float
    heave_mm: float
    static_left_x_mm: float
    upper_left_x_mm: float

    def to_dict(self) -> dict:
        return {
            "left_x_mm": self.left_x_mm,
            "pose": {
                "heave": self.pose.heave,
                "pitch": self.pose.pitch,
                "roll": self.pose.roll,
                "surge": self.pose.surge,
                "sway": self.pose.sway,
                "yaw": self.pose.yaw,
            },
            "body": self.body,
            "point_mm": list(self.point_mm),
            "heave_mm": self.heave_mm,
            "static_left_x_mm": self.static_left_x_mm,
            "upper_left_x_mm": self.upper_left_x_mm,
        }


def _body_vertices(body) -> np.ndarray:
    pts = np.array([[v.X, v.Y, v.Z] for v in body.vertices()], dtype=float)
    if len(pts) == 0:
        bb = body.bounding_box()
        pts = np.array(
            [[x, y, z] for x in (bb.min.X, bb.max.X) for y in (bb.min.Y, bb.max.Y) for z in (bb.min.Z, bb.max.Z)],
            dtype=float,
        )
    return pts


def swept_envelope(
    bodies,
    *,
    y_window_mm: tuple[float, float],
    z_window_mm: tuple[float, float],
    yaw_step_deg: float = 0.05,
    roff_step_deg: float = 0.5,
    pitch_step_deg: float = 0.5,
) -> SweptEnvelope:
    """Worst-case left reach of the rig inside the sidecar's Y/Z window.

    ``bodies`` is an iterable of ``(name, motion_group, shape)`` where
    ``motion_group`` is one of ``rig``, ``upper``, ``static``, ``horizontal``
    (see module docstring).  Body vertices are swept over the exact
    actuator-feasible domain: the vertical corner slabs
    (``|heave| + 510|pitch| + 376|roll| <= 75 mm``, with heave chosen per point
    to bring it into the Z window) and the horizontal actuator frontier
    (minimum feasible sway for each yaw, with a feasible surge).
    """
    y0, y1 = y_window_mm
    z0, z1 = z_window_mm
    yaw_grid = np.arange(-11.9, 12.0 + 1e-9, yaw_step_deg)
    surge_grid = np.arange(-HORIZONTAL_HALF_MM, HORIZONTAL_HALF_MM + 1e-9, 0.02)
    fsway, feas = _horizontal_frontier_numpy(yaw_grid, surge_grid)
    yaw_f = yaw_grid[feas]
    fsw_f = fsway[feas]
    # feasible surge interval at each (yaw, frontier sway)
    s_lo = np.full(len(yaw_f), np.nan)
    s_hi = np.full(len(yaw_f), np.nan)
    for j, (yd, sw) in enumerate(zip(yaw_f, fsw_f)):
        es = np.arange(-HORIZONTAL_HALF_MM, HORIZONTAL_HALF_MM + 1e-9, 0.02)
        ok = horizontal_feasible(yd, sw + 1e-6, es)
        if ok.any():
            s_lo[j], s_hi[j] = es[ok].min(), es[ok].max()
    good = ~np.isnan(s_lo)
    yaw_f, fsw_f, s_lo, s_hi = yaw_f[good], fsw_f[good], s_lo[good], s_hi[good]

    psi = np.radians(yaw_f)
    c_psi, s_psi = np.cos(psi), np.sin(psi)

    max_roll_deg = math.degrees(VERTICAL_HALF_MM / PUCK_HALF_X_MM)
    max_pitch_deg = math.degrees(VERTICAL_HALF_MM / PUCK_HALF_Y_MM)
    static_pts, upper_pts, rig_pts, rig_names = [], [], [], []
    for name, group, shape in bodies:
        pts = _body_vertices(shape)
        if group == "rig":
            # a point can only reach the Z window if even the largest possible
            # vertical drop (full roll + pitch + heave) brings it down to z1
            drop = (
                VERTICAL_HALF_MM
                + math.sin(math.radians(max_roll_deg)) * np.abs(pts[:, 0] - PLATFORM_CENTRE_X_MM)
                + math.sin(math.radians(max_pitch_deg)) * np.abs(pts[:, 1] - PLATFORM_CENTRE_Y_MM)
            )
            keep = (pts[:, 0] < 60.0) & (pts[:, 2] <= z1 + drop)
            rig_pts.append(pts[keep])
            rig_names.extend([name] * int(keep.sum()))
        elif group == "upper":
            upper_pts.append(pts)
        else:  # static and horizontal actuators (which stay inside the static footprint)
            static_pts.append(pts)

    static_min = math.inf
    if static_pts:
        sp = np.vstack(static_pts)
        m = (sp[:, 1] >= y0) & (sp[:, 1] <= y1) & (sp[:, 2] >= z0) & (sp[:, 2] <= z1)
        if m.any():
            static_min = float(sp[m, 0].min())

    def _joint_min_x(qx: np.ndarray, qy: np.ndarray) -> tuple[float, int, int]:
        """Min X over the horizontal frontier, honouring the Y window.

        Returns ``(min_x, point_index, yaw_index)``.
        """
        qx = np.asarray(qx, dtype=float)
        qy = np.asarray(qy, dtype=float)
        dx = qx[:, None] - PLATFORM_CENTRE_X_MM
        dy = qy[:, None] - PLATFORM_CENTRE_Y_MM
        yc = PLATFORM_CENTRE_Y_MM + s_psi[None, :] * dx + c_psi[None, :] * dy
        valid = (yc + s_hi[None, :] >= y0) & (yc + s_lo[None, :] <= y1)
        x = PLATFORM_CENTRE_X_MM + c_psi[None, :] * dx - s_psi[None, :] * dy + fsw_f[None, :]
        x = np.where(valid, x, np.inf)
        flat = int(np.argmin(x))
        i, j = divmod(flat, x.shape[1])
        return float(x[i, j]), i, j

    upper_min = math.inf
    upper_info = None
    if upper_pts:
        up = np.vstack(upper_pts)
        up = up[(up[:, 2] >= z0) & (up[:, 2] <= z1)]
        if len(up):
            val, i, j = _joint_min_x(up[:, 0], up[:, 1])
            if math.isfinite(val):
                upper_min = val
                px, py, _pz = up[i]
                yc = (
                    PLATFORM_CENTRE_Y_MM
                    + s_psi[j] * (px - PLATFORM_CENTRE_X_MM)
                    + c_psi[j] * (py - PLATFORM_CENTRE_Y_MM)
                )
                surge = float(min(max(y0 - yc, s_lo[j]), s_hi[j]))
                upper_info = SweptEnvelope(
                    left_x_mm=val,
                    pose=Pose(heave=0.0, surge=surge, sway=float(fsw_f[j]), yaw=float(yaw_f[j])),
                    body="upper",
                    point_mm=tuple(float(v) for v in up[i]),
                    sway_mm=float(fsw_f[j]),
                    heave_mm=0.0,
                    static_left_x_mm=static_min,
                    upper_left_x_mm=upper_min,
                )

    best = SweptEnvelope(
        left_x_mm=static_min,
        pose=NEUTRAL,
        body="static",
        point_mm=(static_min, 0.0, 0.0),
        sway_mm=0.0,
        heave_mm=0.0,
        static_left_x_mm=static_min,
        upper_left_x_mm=upper_min,
    )
    if upper_info is not None and upper_info.left_x_mm < best.left_x_mm:
        best = upper_info

    if not rig_pts:
        return best
    rp = np.vstack(rig_pts)
    rnames = np.array(rig_names)

    # vertical feasible domain: |heave| + |pitchW| + |rollW| <= 75.
    # Only roll <= 0 (left side down) can move a left-side point further left.
    max_roll = max_roll_deg  # 11.433 deg
    roll_grid = np.unique(np.concatenate([np.arange(-max_roll, 0.0 + 1e-9, roff_step_deg), [-max_roll, 0.0]]))
    pivot = np.array(PIVOT_MM)
    best_rig = math.inf
    best_info = None
    for rdeg in roll_grid:
        r_rad = math.radians(float(rdeg))
        r_budget = abs(PUCK_HALF_X_MM * r_rad)
        if r_budget > VERTICAL_HALF_MM + 1e-9:
            continue
        max_pitch = math.degrees((VERTICAL_HALF_MM - r_budget) / PUCK_HALF_Y_MM)
        pitches = np.unique(
            np.concatenate(
                [
                    np.arange(-max_pitch, max_pitch + 1e-9, pitch_step_deg),
                    [max_pitch, -max_pitch, 0.0],
                ]
            )
        )
        pitches = pitches[np.abs(pitches) <= max_pitch + 1e-9]
        for pdeg in pitches:
            p_rad = math.radians(float(pdeg))
            hlim = VERTICAL_HALF_MM - abs(PUCK_HALF_Y_MM * p_rad) - r_budget
            if hlim < -1e-9:
                continue
            rot = vertical_rotation(float(pdeg), float(rdeg))
            q = (rp - pivot) @ rot.T + pivot
            qz = q[:, 2]
            m = (qz >= z0 - hlim) & (qz <= z1 + hlim)
            if not m.any():
                continue
            idx = np.where(m)[0]
            val, k, j = _joint_min_x(q[idx, 0], q[idx, 1])
            if val < best_rig and math.isfinite(val):
                pi = int(idx[k])
                yc = (
                    PLATFORM_CENTRE_Y_MM
                    + s_psi[j] * (q[pi, 0] - PLATFORM_CENTRE_X_MM)
                    + c_psi[j] * (q[pi, 1] - PLATFORM_CENTRE_Y_MM)
                )
                surge = float(min(max(y0 - yc, s_lo[j]), s_hi[j]))
                h = float(min(max(z0 - qz[pi], -hlim), hlim))
                best_rig = val
                best_info = SweptEnvelope(
                    left_x_mm=val,
                    pose=Pose(
                        heave=h,
                        pitch=float(pdeg),
                        roll=float(rdeg),
                        surge=surge,
                        sway=float(fsw_f[j]),
                        yaw=float(yaw_f[j]),
                    ),
                    body=str(rnames[pi]),
                    point_mm=tuple(float(v) for v in rp[pi]),
                    sway_mm=float(fsw_f[j]),
                    heave_mm=h,
                    static_left_x_mm=static_min,
                    upper_left_x_mm=upper_min,
                )
    if best_info is not None and best_rig < best.left_x_mm:
        best = best_info
    return best


__all__ = [
    "HORIZONTAL_ACTUATORS",
    "HORIZONTAL_HALF_MM",
    "HORIZONTAL_STROKE_MM",
    "NEUTRAL",
    "PITCH_SLIDER_LIMIT_DEG",
    "PIVOT_MM",
    "PLATFORM_CENTRE_X_MM",
    "PLATFORM_CENTRE_Y_MM",
    "ROLL_SLIDER_LIMIT_DEG",
    "VERTICAL_HALF_MM",
    "VERTICAL_STROKE_MM",
    "YAW_SLIDER_LIMIT_DEG",
    "Pose",
    "StrokeState",
    "SweptEnvelope",
    "feasible_surge_interval",
    "horizontal_extensions",
    "horizontal_feasible",
    "pose_feasible",
    "rig_points",
    "strokes",
    "swept_envelope",
    "upper_points",
    "vertical_rotation",
    "vertical_strokes",
]
