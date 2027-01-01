# SPDX-License-Identifier: GPL-3.0-only
"""Kinematics and swept-envelope checks for the rig's RS ULTIMATE Gen 2 motion model."""
from __future__ import annotations

import math

import pytest

from sim_rig_sidecar.motion import (
    HORIZONTAL_HALF_MM,
    PITCH_SLIDER_LIMIT_DEG,
    PIVOT_MM,
    PLATFORM_CENTRE_X_MM,
    PLATFORM_CENTRE_Y_MM,
    ROLL_SLIDER_LIMIT_DEG,
    VERTICAL_HALF_MM,
    Pose,
    horizontal_extensions,
    horizontal_feasible,
    pose_feasible,
    rig_points,
    strokes,
    upper_points,
    vertical_strokes,
)


def test_neutral_pose_is_feasible_and_centred():
    st = strokes(Pose())
    assert all(v == pytest.approx(0.0) for v in st.vertical.values())
    assert all(v == pytest.approx(0.0) for v in st.horizontal.values())
    assert pose_feasible(Pose())


def test_vertical_pure_axis_limits():
    # heave: 150 mm stroke -> +/-75 mm
    assert pose_feasible(Pose(heave=75.0)) and pose_feasible(Pose(heave=-75.0))
    assert not pose_feasible(Pose(heave=75.5))
    assert not pose_feasible(Pose(heave=-75.5))
    # pitch: 510 * pitch_rad <= 75 mm
    pitch_max = math.degrees(75.0 / 510.0)  # 8.426 deg
    assert pitch_max == pytest.approx(8.426, abs=0.002)
    assert pose_feasible(Pose(pitch=pitch_max))
    assert pose_feasible(Pose(pitch=-pitch_max))
    assert not pose_feasible(Pose(pitch=pitch_max + 0.05))
    # roll: 376 * roll_rad <= 75 mm
    roll_max = math.degrees(75.0 / 376.0)  # 11.433 deg
    assert roll_max == pytest.approx(11.429, abs=0.002)
    assert pose_feasible(Pose(roll=roll_max))
    assert pose_feasible(Pose(roll=-roll_max))
    assert not pose_feasible(Pose(roll=roll_max + 0.05))
    # viewer slider ranges stay inside the actuator limits
    assert pose_feasible(Pose(pitch=PITCH_SLIDER_LIMIT_DEG))
    assert pose_feasible(Pose(roll=ROLL_SLIDER_LIMIT_DEG))


def test_coupled_vertical_limits_match_the_four_corners():
    # |heave| + 510|pitch| + 376|roll| <= 75 mm
    p = math.radians(PITCH_SLIDER_LIMIT_DEG)
    p_allow = 75.0 - 510.0 * p  # ~0.19 mm budget left for heave/roll
    assert p_allow == pytest.approx(0.23, abs=0.03)
    assert pose_feasible(Pose(heave=p_allow * 0.9, pitch=PITCH_SLIDER_LIMIT_DEG))
    assert not pose_feasible(Pose(heave=5.0, pitch=PITCH_SLIDER_LIMIT_DEG))
    # full lean back 8.4 deg + heave 75 mm is far outside the stroke limits
    assert vertical_strokes(Pose(heave=75.0, pitch=PITCH_SLIDER_LIMIT_DEG))["FL"] > VERTICAL_HALF_MM * 1.9
    assert not pose_feasible(Pose(heave=75.0, pitch=PITCH_SLIDER_LIMIT_DEG))
    # roll and pitch budgets trade linearly
    r = math.radians(ROLL_SLIDER_LIMIT_DEG)
    left = 75.0 - 376.0 * r  # ~0.1 mm margin
    assert pose_feasible(Pose(roll=ROLL_SLIDER_LIMIT_DEG, pitch=math.degrees(left / 510.0) * 0.5))


def test_horizontal_pure_axis_limits():
    # pure sway +/-50 saturates the two TL actuators; pure surge +/-50 saturates the Surge actuator
    assert pose_feasible(Pose(sway=HORIZONTAL_HALF_MM))
    assert pose_feasible(Pose(sway=-HORIZONTAL_HALF_MM))
    assert not pose_feasible(Pose(sway=HORIZONTAL_HALF_MM + 0.1))
    assert pose_feasible(Pose(surge=HORIZONTAL_HALF_MM))
    assert pose_feasible(Pose(surge=-HORIZONTAL_HALF_MM))
    assert not pose_feasible(Pose(surge=HORIZONTAL_HALF_MM + 0.1))
    # combined sway + surge is limited (the TL eye must stay within 400..500 mm of its trunnion)
    assert not pose_feasible(Pose(sway=50.0, surge=50.0))
    assert not pose_feasible(Pose(sway=50.0, surge=-50.0))
    # pure yaw: physically feasible slightly beyond the 10 deg slider
    assert pose_feasible(Pose(yaw=10.0))
    assert pose_feasible(Pose(yaw=-10.0))
    assert horizontal_feasible(11.4, 0.0, 0.0)
    assert not horizontal_feasible(12.0, 0.0, 0.0)
    # yaw and sway trade off: at +10 deg only about -8 mm of sway is left
    ext = horizontal_extensions(Pose(yaw=10.0, sway=-8.0))
    assert max(abs(v) for v in ext.values()) == pytest.approx(50.8, abs=0.5)
    assert not pose_feasible(Pose(yaw=10.0, sway=-15.0))
    # the surge actuator stays neutral for pure yaw/sway
    assert horizontal_extensions(Pose(yaw=10.0, sway=-6.0))["surge"] == pytest.approx(0.0, abs=0.5)


def test_rig_and_upper_point_transforms():
    centre = (PLATFORM_CENTRE_X_MM, PLATFORM_CENTRE_Y_MM, PIVOT_MM[2])
    # sway +50 moves the whole upper layer +50 in X; surge +50 moves it +50 in Y
    q = upper_points([centre], Pose(sway=50.0, surge=50.0))[0]
    assert (q[0], q[1], q[2]) == pytest.approx((centre[0] + 50.0, centre[1] + 50.0, centre[2]))
    # heave +75 raises the rig about the foot plane, upper-layer parts do not move with heave
    r = rig_points([centre], Pose(heave=75.0))[0]
    assert (r[0], r[1], r[2]) == pytest.approx((centre[0], centre[1], centre[2] + 75.0))
    assert upper_points([centre], Pose(heave=75.0))[0] == pytest.approx(centre)
    # roll -11.43 (left side down): a point 400 mm left of centre and 400 above the foot plane moves further left
    pt = (PLATFORM_CENTRE_X_MM - 400.0, PLATFORM_CENTRE_Y_MM, PIVOT_MM[2] + 400.0)
    out = rig_points([pt], Pose(roll=-math.degrees(75.0 / 376.0)))[0]
    assert out[0] < pt[0] - 70.0
    assert out[2] < pt[2] - 70.0


def test_swept_envelope_is_consistent_with_the_placement_constant():
    from sim_rig_sidecar.params import RIG_SWEPT_LEFT_X_MM, SIDECAR

    # the reference constant is rounded conservatively (more negative) from the accurate sweep (-327.97 mm)
    assert PIVOT_MM[2] == pytest.approx(-100.0)  # RS Z 200 + offset -300 (rounded base frame at RS Z 300)
    assert RIG_SWEPT_LEFT_X_MM == pytest.approx(-328.0)
    assert SIDECAR.world_right_face_x_mm == pytest.approx(RIG_SWEPT_LEFT_X_MM - 25.0)
