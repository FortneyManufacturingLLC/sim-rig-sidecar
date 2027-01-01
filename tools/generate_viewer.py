# SPDX-License-Identifier: GPL-3.0-only
"""Generate the GLB asset and viewer manifest for the Sim-Rig-Sidecar.

Run from the repository root::

    uv run python tools/generate_viewer.py
    python ../hardware-viewer/tools/build_viewer.py viewer.json

Writes ``models/sim-rig-sidecar.glb`` (5 nodes: ``sim_rig`` reference,
``sidecar_frame``, ``sidecar_plexi``, ``torrent_body``, ``torrent_glass``) and
``viewer.json``. The manifest's ``build.outputs`` point the shared
hardware-viewer builder at ``docs/index.html`` and
``exports/sim-rig-sidecar-viewer.html``.
"""
from __future__ import annotations

import argparse
import json
import struct
import tempfile
from pathlib import Path

import numpy as np
from build123d import export_stl
from pygltflib import (
    GLTF2,
    Accessor,
    Asset,
    Attributes,
    Buffer,
    BufferView,
    Material,
    Mesh,
    Node,
    PbrMetallicRoughness,
    Primitive,
    Scene,
)

from sim_rig_sidecar.model import VIEWER_NODES, sidecar_instances_world
from sim_rig_sidecar.params import SIDECAR
from sim_rig_sidecar.rig_reference import SIM_RIG_COMMIT, rig_reference_bodies

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "models"
MANIFEST = ROOT / "viewer.json"
GLB_NAME = "models/sim-rig-sidecar.glb"

# node -> (material name, linear RGB, metallic, roughness, alpha or None)
MATERIALS: dict[str, tuple[str, tuple[float, float, float], float, float, float | None]] = {
    "sim_rig": ("sim_rig_reference_grey", (0.155, 0.165, 0.185), 0.40, 0.55, None),
    "sidecar_frame": ("aluminium_1530_raw_silver", (0.720, 0.740, 0.770), 0.88, 0.32, None),
    "sidecar_plexi": ("plexiglass_clear_3mm", (0.540, 0.780, 0.860), 0.0, 0.08, 0.32),
    "torrent_body": ("torrent_charcoal", (0.050, 0.055, 0.065), 0.45, 0.50, None),
    "torrent_glass": ("torrent_tempered_glass", (0.030, 0.045, 0.065), 0.0, 0.06, 0.38),
}

EXPLODE: dict[str, float] = {
    "sim_rig": 0.0,
    "sidecar_frame": 0.0,
    "sidecar_plexi": 0.35,
    "torrent_body": 0.45,
    "torrent_glass": 0.6,
}

NODE_CONTROLS: dict[str, tuple[str, str]] = {
    "sim_rig": ("Reference", "Fortney sim rig (sim-rig @ a689f7a) - the sidecar parks to its left"),
    "sidecar_frame": ("Sidecar", "1530 frame, raw silver - 4 long rails, 6 verticals, 7 flat crossbars (17 cuts)"),
    "sidecar_plexi": ("Sidecar", "3 mm clear plexiglass - left + right side panels and front panel"),
    "torrent_body": ("Torrent (TG)", "Torrent TG case, fans and internals on the deck (glass side up)"),
    "torrent_glass": ("Torrent (TG)", "Torrent TG tempered glass side panels"),
}


def _node_shapes() -> dict[str, list]:
    shapes: dict[str, list] = {name: [] for name in VIEWER_NODES}
    shapes["sim_rig"].extend(rig_reference_bodies())
    for inst in sidecar_instances_world(SIDECAR):
        shapes[inst.group].append(inst.body)
    return shapes


def _tessellate(shapes, linear_mm: float, angular: float):
    """Return (positions Nx3, normals Nx3) in the glTF Y-up metre frame."""
    positions = []
    normals = []
    solids: list = []
    for shape in shapes:
        solid_list = shape.solids()
        solids.extend(solid_list if solid_list else [shape])
    with tempfile.TemporaryDirectory(prefix="sidecar-viewer-") as tmp:
        for index, solid in enumerate(solids):
            stl_path = Path(tmp) / f"shape_{index}.stl"
            export_stl(solid, str(stl_path), tolerance=linear_mm, angular_tolerance=angular)
            blob = stl_path.read_bytes()
            count = struct.unpack_from("<I", blob, 80)[0]
            records = np.frombuffer(
                blob,
                dtype=np.dtype(
                    [("normal", "<f4", (3,)), ("verts", "<f4", (3, 3)), ("attr", "<u2")]
                ),
                count=count,
                offset=84,
            )
            pts = records["verts"].astype(np.float64).reshape(-1, 3)
            nrm = records["normal"].astype(np.float64)
            # model mm (X right, Y toward pedals, Z up) -> glTF metres (Y up, -Z = front)
            gpts = np.column_stack([pts[:, 0], pts[:, 2], -pts[:, 1]]) / 1000.0
            gn = np.column_stack([nrm[:, 0], nrm[:, 2], -nrm[:, 1]])
            positions.append(gpts)
            normals.append(np.repeat(gn, 3, axis=0))
    pos = np.vstack(positions).astype(np.float32)
    nrm = np.vstack(normals).astype(np.float32)
    nrm = nrm / np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-12)
    return pos, nrm.astype(np.float32)


def write_glb(path: Path, linear_mm: float, angular: float) -> None:
    g = GLTF2()
    blob = bytearray()

    def add_view(data: bytes, target: int) -> int:
        while len(blob) % 4:
            blob.append(0)
        offset = len(blob)
        blob.extend(data)
        g.bufferViews.append(
            BufferView(buffer=0, byteOffset=offset, byteLength=len(data), target=target)
        )
        return len(g.bufferViews) - 1

    node_shapes = _node_shapes()
    root_children = []
    tri_total = 0
    for node_name in VIEWER_NODES:
        mat_name, rgb, metallic, roughness, alpha = MATERIALS[node_name]
        tol = 1.0 if node_name == "sim_rig" else linear_mm
        ang = 0.7 if node_name == "sim_rig" else angular
        pos, nrm = _tessellate(node_shapes[node_name], tol, ang)
        tri_total += len(pos) // 3
        pv = add_view(pos.tobytes(), 34962)
        nv = add_view(nrm.tobytes(), 34962)
        g.accessors.append(
            Accessor(
                bufferView=pv,
                componentType=5126,
                count=len(pos),
                type="VEC3",
                min=[float(v) for v in pos.min(axis=0)],
                max=[float(v) for v in pos.max(axis=0)],
            )
        )
        g.accessors.append(
            Accessor(bufferView=nv, componentType=5126, count=len(nrm), type="VEC3")
        )
        material = Material(
            name=mat_name,
            pbrMetallicRoughness=PbrMetallicRoughness(
                baseColorFactor=[rgb[0], rgb[1], rgb[2], 1.0 if alpha is None else alpha],
                metallicFactor=metallic,
                roughnessFactor=roughness,
            ),
            doubleSided=True,
        )
        if alpha is not None:
            material.alphaMode = "BLEND"
        g.materials.append(material)
        g.meshes.append(
            Mesh(
                name=f"{node_name}_mesh",
                primitives=[
                    Primitive(
                        attributes=Attributes(
                            POSITION=len(g.accessors) - 2, NORMAL=len(g.accessors) - 1
                        ),
                        material=len(g.materials) - 1,
                        mode=4,
                    )
                ],
            )
        )
        g.nodes.append(Node(name=node_name, mesh=len(g.meshes) - 1))
        root_children.append(len(g.nodes) - 1)

    root_index = len(g.nodes)
    g.nodes.append(
        Node(
            name="sim_rig_sidecar",
            children=root_children,
            extras={"product": "Sim-Rig-Sidecar", "sim_rig_commit": SIM_RIG_COMMIT},
        )
    )
    g.scenes.append(Scene(name="sim_rig_sidecar", nodes=[root_index]))
    g.scene = 0
    g.assets = [Asset(version="2.0", generator="sim-rig-sidecar tools/generate_viewer.py")]
    g.buffers = [Buffer(byteLength=len(blob))]
    g.set_binary_blob(bytes(blob))
    path.parent.mkdir(parents=True, exist_ok=True)
    g.save_binary(str(path))
    print(
        f"wrote {path.relative_to(ROOT)} ({len(blob) / 1e6:.2f} MB, "
        f"{tri_total} triangles, {len(root_children)} nodes)"
    )


def _manifest() -> dict:
    controls: list[dict] = []
    for node in VIEWER_NODES:
        section, label = NODE_CONTROLS[node]
        controls.append(
            {
                "id": f"show_{node}",
                "type": "checkbox",
                "label": label,
                "section": section,
                "default": True,
            }
        )

    layers = [
        {
            "id": f"{node}_sidecar",
            "glb": GLB_NAME,
            "node": node,
            "when": {f"show_{node}": True},
            "explode": EXPLODE[node],
        }
        for node in VIEWER_NODES
    ]

    def preset(pid: str, label: str, description: str, visible: set[str], view: str = "iso") -> dict:
        values = {f"show_{node}": node in visible for node in VIEWER_NODES}
        return {
            "id": pid,
            "label": label,
            "description": description,
            "view": view,
            "controls": values,
        }

    everything = set(VIEWER_NODES)
    frame = {"sidecar_frame"}
    plexi = {"sidecar_plexi"}
    rig = {"sim_rig"}
    presets = [
        preset(
            "sidecar-full",
            "Sidecar + rig + Torrent",
            "The whole scene: sim rig, 1530 sidecar with plexi, Torrent TG on top at the front.",
            everything,
        ),
        preset(
            "sidecar-only",
            "Sidecar + Torrent only",
            "Sidecar and Torrent without the sim-rig reference.",
            everything - rig,
        ),
        preset(
            "sidecar-frame",
            "Frame only - 17 x 1530",
            "Just the raw-silver 1530 frame (4 long rails, 6 verticals, 7 flat crossbars) beside the rig.",
            frame | rig,
        ),
        preset(
            "sidecar-plexi-off",
            "Plexi panels off",
            "Rig, frame and Torrent with the three plexiglass panels hidden.",
            everything - plexi,
        ),
        preset(
            "sidecar-no-torrent",
            "No Torrent - see deck + rack",
            "Rig, sidecar frame and plexi only: empty deck, slide path and rear rack bay.",
            rig | frame | plexi,
        ),
        preset(
            "sidecar-rear-rack",
            "Rear rack view - frame only",
            "Looking at the rear of the rig and the 12U rear rack bay of the sidecar (plexi and Torrent hidden).",
            frame | rig,
            view="front",
        ),
        preset(
            "sidecar-top-deck",
            "Top view - Torrent on deck",
            "Plan view of the Torrent sitting on the front deck, clear of the rear rack bay.",
            everything - plexi,
            view="top",
        ),
    ]

    return {
        "schema": "fortney.hardware-viewer/v1",
        "page": {
            "title": "Sim-Rig-Sidecar - 1530 rack sidecar for the Fortney Sim Rig | FortneyMFG",
            "eyebrow": ["Working concept", "build123d", "CERN-OHL-S-2.0"],
            "kicker": "FORTNEYMFG / SIM-RIG SIDECAR",
            "heading_html": "Sim-Rig <span>Sidecar</span>",
            "lead_html": (
                "Working concept for a <strong>15-series 1530 sidecar</strong> that parks to the left of the "
                "Fortney sim rig: raw-silver aluminium extrusion, 3 mm clear plexiglass panels, a "
                "<strong>12U 19-inch rear server rack</strong> and the <strong>Fractal Design Torrent TG</strong> "
                "lying on its side on the top deck at the front &mdash; glass panel up, top-panel controls facing "
                "the rig, PC rear at the sidecar rear so it slides out the back. The grey ghost is the live "
                "sim-rig model (sim-rig @ a689f7a). Corner overlaps, U layout and the slide rails are first-pass "
                "decisions &mdash; <strong>concept only, not for fabrication</strong>."
            ),
            "specs": [
                {"label": "Sidecar", "value": "23.0 &times; 48.4 &times; 27.0 in &middot; 584 &times; 1229 &times; 686 mm"},
                {"label": "1530 frame", "value": "17 cuts &middot; 11.83 m &middot; raw silver"},
                {"label": "Rear rack", "value": "12U &middot; 19 in EIA &middot; 24 in deep"},
                {"label": "Loaded", "value": "&asymp; 78.4 kg incl. Torrent TG (11.1 kg)"},
            ],
            "hints": [
                "Drag to orbit",
                "Scroll to zoom",
                "Toggle layers in the sidebar",
                "Try the view presets",
            ],
            "mark_html": "FortneyMFG <span class=\"sep\">/</span> Sim-Rig Sidecar",
            "note_html": (
                "<strong>Working concept &mdash; not for fabrication.</strong> Sidecar parks to the left of the "
                "Fortney sim rig (reference: <code>sim-rig</code> @ a689f7a; Torrent TG: <code>fractal-torrent</code> "
                "@ 39f40fe). 1530 profile is a simplified section; plexiglass panels are 3 mm clear acrylic; "
                "the rear rack holds 12U of 19-inch equipment on 465.12 mm hole columns but no rack gear is "
                "modelled yet. Slide rails (angle aluminium) are a future addition on the top long rails. "
                "See <code>docs/SIDECAR_DESIGN.md</code> for dimensions, cut list and open questions."
            ),
            "count_noun": "bodies visible",
            "stage_badge": "Sim-Rig-Sidecar / 1530 + plexi + Torrent TG / concept",
        },
        "controls": controls,
        "layers": layers,
        "presets": presets,
        "explode": {"enabled": True, "max_mm": 500, "label": "Explode"},
        "camera": {
            "fov": 32,
            "default_view": "iso",
            "view_order": ["iso", "front", "top", "side"],
            "auto_fit_controls": True,
            "zoom_min_m": 0.05,
            "zoom_max_m": 10.0,
        },
        "build": {
            "outputs": ["docs/index.html", "exports/sim-rig-sidecar-viewer.html"],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--linear", type=float, default=0.8, help="linear tessellation tolerance (mm)")
    parser.add_argument("--angular", type=float, default=0.6, help="angular tolerance (rad)")
    args = parser.parse_args()
    write_glb(MODELS / "sim-rig-sidecar.glb", args.linear, args.angular)
    MANIFEST.write_text(json.dumps(_manifest(), indent=2) + "\n", encoding="utf-8")
    print(f"wrote {MANIFEST.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
