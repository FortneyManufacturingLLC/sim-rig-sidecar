# SPDX-License-Identifier: GPL-3.0-only
"""Shared, session-scoped fixtures for the sidecar geometry tests."""
from __future__ import annotations

import pytest

from sim_rig_sidecar.model import sidecar_instances_world
from sim_rig_sidecar.params import SIDECAR
from sim_rig_sidecar.rig_reference import rig_bboxes


@pytest.fixture(scope="session")
def world_instances():
    return sidecar_instances_world(SIDECAR)


@pytest.fixture(scope="session")
def rig_boxes():
    return rig_bboxes()
