# SPDX-License-Identifier: GPL-3.0-only
"""Regenerate the committed CAD exports for the Sim-Rig-Sidecar.

Run from the repository root:

    uv run python -m sim_rig_sidecar.export

Writes under ``exports/``:

* ``sidecar-frame.step``        - the 14 cut 1530 extrusions (sidecar local frame)
* ``sim-rig-sidecar.step``     - frame + 2 tapped rack plate strips + angle shelf rails + 1/4" plexi top panel + 1/2" plywood PC base shelf + upright Torrent TG (world = sim-rig frame)
* ``parts/<part-key>.step``    - one STEP per unique part (4 extrusions, 1 rack plate strip, 1 shelf-rail angle, 1 top panel, 1 PC base shelf, 19 Torrent = 27)
* ``fit/sidecar-fit.json``     - design-rule checks incl. static clearance to the real sim-rig bodies and
  the swept-envelope clearance over the rig's full actuator-feasible 6-DOF motion range
* ``bom.json``, ``metrics.json`` - bill of materials and geometry metrics

The reusable CAD workflow reruns this module and fails when the committed
files differ, so all outputs are deterministic.
"""
from __future__ import annotations

import json
from pathlib import Path

from build123d import Compound
from fortney_cad import export_step, shape_metrics

from .fit import check_sidecar, estimate_mass_kg
from .frame import cut_list, frame_assembly, total_extrusion_length_mm
from .model import (
    bom_from_instances,
    build_unique_parts,
    sidecar_instances_world,
)
from .params import SIDECAR
from .rig_reference import rig_motion_bodies
from .torrent_mount import torrent_origin_world

ROOT = Path(__file__).resolve().parents[2]
EXPORTS = ROOT / "exports"
PARTS = EXPORTS / "parts"
FIT = EXPORTS / "fit"


def _write_json(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    spec = SIDECAR
    spec.validate()
    EXPORTS.mkdir(parents=True, exist_ok=True)
    PARTS.mkdir(parents=True, exist_ok=True)
    FIT.mkdir(parents=True, exist_ok=True)

    # --- unique parts first (a body cannot be re-exported once assembled) --
    parts = build_unique_parts(spec)
    part_metrics: dict[str, dict] = {}
    for stale in PARTS.glob("*.step"):
        if stale.stem not in parts:
            stale.unlink()
            print(f"removed stale exports/parts/{stale.name}")
    for key in sorted(parts):
        export_step(parts[key], PARTS / f"{key}.step")
        part_metrics[key] = shape_metrics(parts[key])
        print(f"wrote exports/parts/{key}.step ({part_metrics[key]['volume_mm3']:.1f} mm^3)")

    # --- sidecar frame only (sidecar local frame) ---------------------------
    frame = frame_assembly(spec)
    export_step(frame, EXPORTS / "sidecar-frame.step")
    print(f"wrote exports/sidecar-frame.step ({len(frame.solids())} solids)")

    # --- full sidecar + Torrent (world = sim-rig frame) ---------------------
    instances = sidecar_instances_world(spec)
    assembly = Compound(children=[inst.body for inst in instances], label="sim-rig-sidecar")
    export_step(assembly, EXPORTS / "sim-rig-sidecar.step")
    print(f"wrote exports/sim-rig-sidecar.step ({len(assembly.solids())} solids)")

    # --- design-rule / fit report against the real sim-rig bodies -----------
    report = check_sidecar(spec, rig_bodies=rig_motion_bodies())
    _write_json(FIT / "sidecar-fit.json", report.to_dict())
    status = "ok" if report.ok else "ERRORS: " + "; ".join(f"{c.name}: {c.detail}" for c in report.errors)
    print(f"wrote exports/fit/sidecar-fit.json ({status})")

    # --- BOM + metrics -------------------------------------------------------
    _write_json(EXPORTS / "bom.json", bom_from_instances(instances))
    metrics = {
        "sidecar": shape_metrics(assembly),
        "frame": shape_metrics(frame),
        "parts": part_metrics,
        "cut_list_mm": {f"{k:g}": v for k, v in sorted(cut_list(spec).items())},
        "total_extrusion_length_mm": round(total_extrusion_length_mm(spec), 2),
        "torrent_origin_world_mm": list(torrent_origin_world(spec)),
        "dimensions_mm": report.dimensions_mm,
        "rack": report.rack,
        "mass_estimate_kg": estimate_mass_kg(spec),
    }
    _write_json(EXPORTS / "metrics.json", metrics)
    print("wrote exports/bom.json and exports/metrics.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
