# SPDX-License-Identifier: GPL-3.0-only
"""Checks for the interactive hardware-viewer asset, manifest and exports (v0.7)."""
from __future__ import annotations

import json
import struct
from pathlib import Path

import pytest

from sim_rig_sidecar.model import SIDECAR_NODES, VIEWER_NODES

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "viewer.json"
MODELS = ROOT / "models"

NODES = (
    "sim_rig",
    "sidecar_frame",
    "rack_plate",
    "shelf_rails",
    "top_panel",
    "base_shelf",
    "torrent_body",
    "torrent_glass",
)
MATERIALS = (
    "sim_rig_reference_grey",
    "aluminium_1530_raw_silver",
    "aluminium_plate_raw_silver",
    "shelf_angle_raw_silver",
    "plexiglass_clear_6mm",
    "plywood_birch",
    "torrent_charcoal",
    "torrent_tempered_glass",
)


def _glb_json(path: Path) -> dict:
    blob = path.read_bytes()
    assert blob[:4] == b"glTF", f"{path} is not a binary GLB"
    chunk_length = struct.unpack_from("<I", blob, 12)[0]
    return json.loads(blob[20 : 20 + chunk_length])


def test_glb_contains_all_nodes_and_materials():
    glb = MODELS / "sim-rig-sidecar.glb"
    assert glb.is_file()
    doc = _glb_json(glb)
    names = {node.get("name") for node in doc["nodes"]}
    assert tuple(VIEWER_NODES) == NODES
    assert set(VIEWER_NODES) == set(NODES)
    assert names >= set(VIEWER_NODES)
    assert "sim_rig_sidecar" in names
    mats = {m["name"]: m for m in doc["materials"]}
    assert set(mats) == set(MATERIALS)
    for silver_name in (
        "aluminium_1530_raw_silver",
        "aluminium_plate_raw_silver",
        "shelf_angle_raw_silver",
    ):
        silver = mats[silver_name]["pbrMetallicRoughness"]
        assert silver["metallicFactor"] > 0.8  # raw aluminium
        assert mats[silver_name].get("alphaMode", "OPAQUE") == "OPAQUE"
    assert mats["aluminium_1530_raw_silver"]["pbrMetallicRoughness"]["baseColorFactor"][:3] == pytest.approx(
        [0.72, 0.74, 0.77]
    )
    assert mats["aluminium_plate_raw_silver"]["pbrMetallicRoughness"]["baseColorFactor"][:3] == pytest.approx(
        [0.70, 0.72, 0.75]
    )
    assert mats["shelf_angle_raw_silver"]["pbrMetallicRoughness"]["baseColorFactor"][:3] == pytest.approx(
        [0.64, 0.66, 0.69]
    )
    wood = mats["plywood_birch"]
    assert wood.get("alphaMode", "OPAQUE") == "OPAQUE"
    assert wood["pbrMetallicRoughness"]["baseColorFactor"][:3] == pytest.approx([0.56, 0.40, 0.23])
    assert wood["pbrMetallicRoughness"]["metallicFactor"] < 0.1
    for glass in ("plexiglass_clear_6mm", "torrent_tempered_glass"):
        assert mats[glass]["alphaMode"] == "BLEND"
        assert len(mats[glass]["pbrMetallicRoughness"]["baseColorFactor"]) == 4
        assert mats[glass]["pbrMetallicRoughness"]["roughnessFactor"] < 0.1
    assert mats["plexiglass_clear_6mm"]["pbrMetallicRoughness"]["baseColorFactor"][3] == pytest.approx(0.30)


def test_manifest_covers_all_nodes():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert manifest["schema"] == "fortney.hardware-viewer/v1"
    controls = {c["id"]: c for c in manifest["controls"]}
    assert set(controls) == {f"show_{n}" for n in VIEWER_NODES}
    for node in VIEWER_NODES:
        c = controls[f"show_{node}"]
        assert c["type"] == "checkbox" and c["default"] is True and c["label"] and c["section"]
    layers = manifest["layers"]
    assert len(layers) == len(VIEWER_NODES) == 8
    for layer in layers:
        node = layer["node"]
        assert node in VIEWER_NODES
        assert layer["glb"] == "models/sim-rig-sidecar.glb"
        assert layer["when"] == {f"show_{node}": True}
        assert 0.0 <= layer["explode"] <= 1.0
    assert {l["node"] for l in layers} == set(VIEWER_NODES)
    assert manifest["build"]["outputs"] == ["docs/index.html", "exports/sim-rig-sidecar-viewer.html"]
    lead = manifest["page"]["lead_html"]
    assert "RS ULTIMATE Gen 2" in lead and "14 cuts" in lead
    assert "swept envelope" in lead and "25 mm" in lead
    assert "22.0 in wide" in lead and "1.5 in upright + 19 in EIA rack + 1.5 in upright = 22 in" in lead
    assert "19.0 in / 482.6 mm" in lead and "450 mm / 17.72 in clear opening" in lead
    assert "two 1/4 in 6061-T6 tapped" in lead and "10-32 UNF" in lead and "8U" in lead
    assert "1/4 in clear plexiglass top panel set into the top T-slot" in lead
    assert "0.75 in below" in lead and "edges engage 6.35 mm" in lead
    assert "upright at the front-right, feet on" in lead and "No side or front panels yet" in lead
    assert "aluminium angle server shelf rails" in lead and "1/2 in plywood base shelf" in lead
    assert "v0.7" in manifest["page"]["stage_badge"]
    assert "22 in 1530" in manifest["page"]["stage_badge"]


def test_presets_are_valid_and_distinct():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    controls = {c["id"]: c for c in manifest["controls"]}
    presets = {p["id"]: p for p in manifest["presets"]}
    assert len(presets) >= 6
    signatures = set()
    for preset in presets.values():
        assert set(preset["controls"]) == set(controls)
        for value in preset["controls"].values():
            assert isinstance(value, bool)
        sig = (tuple(sorted(k for k, v in preset["controls"].items() if v)), preset["view"])
        assert sig not in signatures, f"duplicate preset {preset['id']}"
        signatures.add(sig)
    full = presets["sidecar-full"]["controls"]
    assert all(full.values())
    assert presets["sidecar-only"]["controls"]["show_sim_rig"] is False
    frame = presets["sidecar-frame"]["controls"]
    assert frame["show_sidecar_frame"] is True and frame["show_sim_rig"] is True
    assert not any(
        frame[f"show_{n}"]
        for n in ("rack_plate", "shelf_rails", "top_panel", "base_shelf", "torrent_body", "torrent_glass")
    )
    assert "14 x 1530" in presets["sidecar-frame"]["label"]
    top_off = presets["sidecar-top-off"]["controls"]
    assert top_off["show_top_panel"] is False and top_off["show_torrent_body"] is True
    assert top_off["show_base_shelf"] is True and top_off["show_rack_plate"] is True
    assert top_off["show_shelf_rails"] is True
    no_torrent = presets["sidecar-no-torrent"]["controls"]
    assert no_torrent["show_torrent_body"] is False and no_torrent["show_torrent_glass"] is False
    assert no_torrent["show_top_panel"] is True and no_torrent["show_base_shelf"] is True
    assert no_torrent["show_rack_plate"] is True and no_torrent["show_shelf_rails"] is True
    assert presets["sidecar-rear-rack"]["view"] == "front"
    assert presets["sidecar-rear-rack"]["controls"]["show_rack_plate"] is True
    assert presets["sidecar-rear-rack"]["controls"]["show_shelf_rails"] is True
    assert presets["sidecar-rear-rack"]["controls"]["show_top_panel"] is False
    assert presets["sidecar-top-deck"]["view"] == "top"
    assert presets["sidecar-top-deck"]["controls"]["show_top_panel"] is False
    assert presets["sidecar-top-deck"]["controls"]["show_torrent_body"] is True
    assert SIDECAR_NODES == (
        "sidecar_frame",
        "rack_plate",
        "shelf_rails",
        "top_panel",
        "base_shelf",
        "torrent_body",
        "torrent_glass",
    )


def test_built_viewer_pages_exist():
    for rel in ("docs/index.html", "exports/sim-rig-sidecar-viewer.html"):
        page = ROOT / rel
        assert page.is_file() and page.stat().st_size > 5_000_000
        text = page.read_text(encoding="utf-8", errors="ignore")
        assert "Sidecar" in text
        assert "top_panel" in text and "base_shelf" in text and "rack_plate" in text and "shelf_rails" in text


def test_exports_exist():
    exports = ROOT / "exports"
    for rel, minimum in (
        ("sim-rig-sidecar.step", 500_000),
        ("sidecar-frame.step", 150_000),
        ("bom.json", 100),
        ("metrics.json", 100),
        ("fit/sidecar-fit.json", 100),
    ):
        path = exports / rel
        assert path.is_file() and path.stat().st_size > minimum, f"missing export {rel}"
    fit = json.loads((exports / "fit" / "sidecar-fit.json").read_text(encoding="utf-8"))
    assert fit["ok"] is True
    names = [c["name"] for c in fit["checks"]]
    assert names[-3:] == ["rig_reference", "rig_no_overlap", "rig_motion_swept"]
    assert len(names) == 17

    parts = sorted(p.stem for p in (exports / "parts").glob("*.step"))
    assert len(parts) == 27
    assert {
        "extrusion-1530-1229.36",
        "extrusion-1530-558.8",
        "extrusion-1530-609.6",
        "extrusion-1530-533.4",
        "rack-plate-strip-54.4x685.8x6.35",
        "shelf-rail-angle-2x2x1-8-728.98",
        "plexi-top-495.3x1242.06x6.35",
        "pc-base-shelf-plywood-558.8x620.2x12.7",
        "foot",
        "glass-panel",
        "fan-180x38",
    } <= set(parts)
    assert not any(
        p.startswith(
            (
                "rack-plate-strip-60.75",
                "table-top-plywood",
                "plexi-panel-side",
                "plexi-panel-front",
                "pc-base-shelf-plywood-571.5",
            )
        )
        for p in parts
    )

    bom = {row["part_key"]: row for row in json.loads((exports / "bom.json").read_text(encoding="utf-8"))}
    assert bom["extrusion-1530-1229.36"]["qty"] == 4
    assert bom["extrusion-1530-558.8"]["qty"] == 4
    assert bom["extrusion-1530-609.6"]["qty"] == 4
    assert bom["extrusion-1530-533.4"]["qty"] == 2
    assert not any(k.startswith(("extrusion-1530-571.5", "extrusion-1530-660.4")) for k in bom)
    assert bom["foot"]["qty"] == 4  # upright PC stands on its feet
    assert bom["rack-plate-strip-54.4x685.8x6.35"]["qty"] == 2
    assert bom["rack-plate-strip-54.4x685.8x6.35"]["group"] == "rack_plate"
    assert bom["shelf-rail-angle-2x2x1-8-728.98"]["qty"] == 2
    assert bom["shelf-rail-angle-2x2x1-8-728.98"]["group"] == "shelf_rails"
    assert bom["plexi-top-495.3x1242.06x6.35"]["qty"] == 1
    assert bom["plexi-top-495.3x1242.06x6.35"]["group"] == "top_panel"
    assert bom["pc-base-shelf-plywood-558.8x620.2x12.7"]["qty"] == 1
    assert bom["pc-base-shelf-plywood-558.8x620.2x12.7"]["group"] == "base_shelf"
    assert bom["glass-panel"]["qty"] == 2
    assert bom["extrusion-1530-1229.36"]["name"].startswith("15-series 1530 T-slot extrusion, 1229.36 mm")
    assert bom["shelf-rail-angle-2x2x1-8-728.98"]["name"].startswith("Aluminium angle server shelf rail")
    assert bom["rack-plate-strip-54.4x685.8x6.35"]["name"] == (
        "Tapped rear rack plate strip, 1/4 in 6061-T6 aluminium, 54.4 x 685.8 x 6.35 mm, "
        "24 x 10-32 UNF tapped holes"
    )
    assert bom["plexi-top-495.3x1242.06x6.35"]["name"] == (
        "Plexiglass top panel, 1/4 in clear, set into the top T-slot (495.3 x 1242.06 x 6.35 mm)"
    )
    assert bom["pc-base-shelf-plywood-558.8x620.2x12.7"]["name"].startswith("PC base shelf, 1/2 in plywood")

    metrics = json.loads((exports / "metrics.json").read_text(encoding="utf-8"))
    assert metrics["cut_list_mm"] == {"1229.36": 4, "533.4": 2, "558.8": 4, "609.6": 4}
    assert metrics["total_extrusion_length_mm"] == pytest.approx(10657.84, abs=0.01)
    assert metrics["sidecar"]["solid_count"] == 142  # 14 frame + 2 strips + 2 shelf + 1 top + 1 base + 122 Torrent
    assert metrics["frame"]["solid_count"] == 14
    # frame + strips only (no side/front panels; top panel sits inside the frame): 1388.11 mm long
    assert metrics["sidecar"]["size_mm"] == pytest.approx([558.8, 1388.11, 685.8])
    assert metrics["mass_estimate_kg"]["torrent_kg"] == pytest.approx(11.1)
    assert metrics["mass_estimate_kg"]["total_kg"] == pytest.approx(75.83, abs=0.5)
    assert metrics["torrent_origin_world_mm"] == pytest.approx([-401.1, 1373.8, -211.1], abs=0.01)
