# SPDX-License-Identifier: GPL-3.0-only
"""Generate the GLB asset and viewer manifest for the Sim-Rig-Sidecar.

Run from the repository root::

    uv run python tools/generate_viewer.py
    python ../hardware-viewer/tools/build_viewer.py viewer.json

Writes ``models/sim-rig-sidecar.glb`` (8 nodes: the full ``sim_rig`` reference
- 85 rig CAD bodies + 42 RS ULTIMATE bottom-assembly solids + 4 RS vertical
actuators + 12 monitor solids - then ``sidecar_frame``, ``rack_plate``,
``shelf_rails``, ``sidecar_plexi``, ``wood_panels``, ``torrent_body``,
``torrent_glass``) and ``viewer.json``. The manifest's ``build.outputs`` point
the shared hardware-viewer builder at ``docs/index.html`` and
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
    "rack_plate": ("aluminium_plate_raw_silver", (0.700, 0.720, 0.750), 0.88, 0.34, None),
    "shelf_rails": ("shelf_angle_raw_silver", (0.640, 0.660, 0.690), 0.88, 0.36, None),
    "sidecar_plexi": ("plexiglass_clear_3mm", (0.540, 0.780, 0.860), 0.0, 0.08, 0.32),
    "wood_panels": ("plywood_birch", (0.560, 0.400, 0.230), 0.0, 0.68, None),
    "torrent_body": ("torrent_charcoal", (0.050, 0.055, 0.065), 0.45, 0.50, None),
    "torrent_glass": ("torrent_tempered_glass", (0.030, 0.045, 0.065), 0.0, 0.06, 0.38),
}

EXPLODE: dict[str, float] = {
    "sim_rig": 0.0,
    "sidecar_frame": 0.0,
    "rack_plate": 0.25,
    "shelf_rails": 0.2,
    "sidecar_plexi": 0.35,
    "wood_panels": 0.2,
    "torrent_body": 0.45,
    "torrent_glass": 0.6,
}

NODE_CONTROLS: dict[str, tuple[str, str]] = {
    "sim_rig": (
        "Reference",
        "Fortney sim rig + RS ULTIMATE Gen 2 motion platform + 3 monitors (sim-rig @ b6874ac, 143 solids)",
    ),
    "sidecar_frame": (
        "Sidecar",
        "1530 frame, raw silver - 22.5 in wide, 27 in tall: 4 x 48.4 in beams + 4 x 22.5 in + 4 x 24.0 in + 2 x 21.0 in mid uprights (14 cuts)",
    ),
    "rack_plate": (
        "Sidecar",
        "2 tapped rear rack plate strips, 1/4 in 6061-T6, 10-32 UNF holes, 8U (24 tapped holes each)",
    ),
    "shelf_rails": (
        "Sidecar",
        "Provisional 2 x 2 x 1/8 in angle server shelf rails, 28.7 in long, bolted to the rear verticals + mid uprights",
    ),
    "sidecar_plexi": (
        "Sidecar",
        "3 mm clear plexiglass - side panels (right = PC window) + the removable lower front clear door",
    ),
    "wood_panels": (
        "Sidecar",
        "Plywood deck: recessed 3/4 in table top (0.75 in below the top) + 1/2 in PC base shelf",
    ),
    "torrent_body": (
        "Torrent (TG)",
        "Torrent TG upright at the front-right, feet on: front grille forward, cables/exhaust back to the rack (242 x 544 x 530 mm)",
    ),
    "torrent_glass": (
        "Torrent (TG)",
        "Torrent TG tempered glass side panels (right glass side faces the clear right panel)",
    ),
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
        tol = 1.4 if node_name == "sim_rig" else linear_mm
        ang = 0.9 if node_name == "sim_rig" else angular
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
    rack = {"rack_plate"}
    shelves = {"shelf_rails"}
    plexi = {"sidecar_plexi"}
    wood = {"wood_panels"}
    rig = {"sim_rig"}
    presets = [
        preset(
            "sidecar-full",
            "Sidecar + rig + Torrent",
            "The whole scene: the full sim rig with its RS ULTIMATE motion platform and monitors, the 22.5 in 1530 "
            "sidecar with its tapped rack strips, angle shelf rails, plexi and recessed plywood deck, and the upright "
            "Torrent at the front-right.",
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
            "Frame only - 14 x 1530",
            "Just the raw-silver 1530 frame (4 long rails + 2 bezel end frames + 2 mid uprights) beside the rig.",
            frame | rig,
        ),
        preset(
            "sidecar-plexi-off",
            "Plexi panels off",
            "Rig, frame, rack strips, shelf rails, wood deck and upright Torrent with the three plexiglass panels hidden "
            "- the right side is wide open to the PC's glass panel.",
            everything - plexi,
        ),
        preset(
            "sidecar-no-torrent",
            "No Torrent - see rack + shelves",
            "Rig, sidecar frame, tapped rack strips, angle shelf rails, plexi and wood deck with the upright PC bay empty.",
            rig | frame | rack | shelves | plexi | wood,
        ),
        preset(
            "sidecar-rear-rack",
            "Rear rack view - strips + shelves",
            "Looking at the rear of the rig and the two 1/4 in tapped rack plate strips either side of the 450 mm opening, "
            "plus the angle shelf rails (plexi, wood deck and Torrent hidden).",
            frame | rack | shelves | rig,
            view="front",
        ),
        preset(
            "sidecar-top-deck",
            "Top view - deck off, PC visible",
            "Plan view with the plywood deck and plexi hidden: the upright Torrent at the front-right, rack bay behind it, "
            "right glass side toward the clear right panel.",
            everything - plexi - wood,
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
                "Working concept (v0.6) for a <strong>22.5 in wide 15-series 1530 sidecar</strong> that parks to "
                "the left of the Fortney sim rig: raw-silver aluminium extrusion, 3 mm clear plexiglass side panels, "
                "a <strong>recessed 3/4 in plywood table top</strong> whose top face sits 0.75 in below the frame top "
                "inside the T-slot line, <strong>two 1/4 in 6061-T6 tapped rack plate strips</strong> (10-32 UNF, no "
                "cage nuts) either side of a 450 mm opening for an <strong>8U</strong> rack, cheap <strong>2 x 2 x 1/8 in "
                "aluminium angle server shelf rails</strong> bolted to the rear verticals and the mid uprights, and the "
                "<strong>Fractal Design Torrent TG standing upright at the front-right, feet on</strong>: front grille "
                "forward at the open front, rear exhaust and cables pointing straight back into the rack bay, its right "
                "glass side showing through the clear right panel. It stands on a 1/2 in plywood base shelf and slides "
                "out the front through the 19.5 x 24 in opening once the bolted lower clear door is off. The 1530 frame "
                "is <strong>14 cuts: 4 x 48.4 in, 4 x 22.5 in, 4 x 24.0 in, 2 x 21.0 in mid uprights</strong>; height stays "
                "27 in for the upright PC. Sidecar stands on the same floor as the rig's <strong>RS ULTIMATE Gen 2 motion "
                "platform</strong> (220 mm below the rig base frame) and clears the rig's swept envelope over its full "
                "actuator-feasible 6-DOF range by <strong>25 mm</strong>. <strong>Concept only, not for "
                "fabrication.</strong>"
            ),
            "specs": [
                {"label": "Frame", "value": "22.5 &times; 54.4 &times; 27.0 in &middot; 572 &times; 1382 &times; 686 mm"},
                {"label": "1530 cuts", "value": "14 pcs &middot; 4 x 48.4 + 4 x 22.5 + 4 x 24.0 + 2 x 21.0 in &middot; 10.71 m"},
                {"label": "Clear opening", "value": "19.5 in &middot; 495.3 mm between the uprights"},
                {"label": "Rear rack", "value": "8U &middot; 1/4 in tapped 10-32 strips &middot; 450 mm opening &middot; 30.2 in deep"},
                {"label": "PC", "value": "upright front-right, feet on &middot; 242 &times; 544 &times; 530 mm &middot; 28.8 mm slide-out clearance"},
                {"label": "Deck", "value": "3/4 in top recessed 0.75 in + 1/2 in PC base shelf &middot; plywood"},
                {"label": "Rig motion", "value": "RS ULTIMATE Gen 2 6-DOF &middot; 25 mm swept clearance"},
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
                "full Fortney sim rig (reference: <code>sim-rig</code> @ b6874ac: 85 rig bodies + RS ULTIMATE "
                "Gen 2 bottom assembly and 4 vertical actuators + 3 LG 27GP83B-B monitors; motion kinematics "
                "mirroring <code>rs-ultimate</code> @ b7fad8a; Torrent TG: <code>fractal-torrent</code> @ 39f40fe, "
                "upright with its feet on). The 1530 profile is a simplified section; plexiglass panels are 3 mm "
                "clear acrylic; the 1/4 in tapped rack plate strips, the 2 x 2 x 1/8 in angle shelf rails and the "
                "plywood deck boards are simplified fabrications (one provisional shelf pair shown at U1; the table "
                "top is shown in place, its T-slot cleats are not modelled); no rack gear is modelled yet. The rig "
                "reference is viewer-only, not part of the sidecar BOM or STEP. See <code>docs/SIDECAR_DESIGN.md</code> "
                "for dimensions, cut list, motion clearance and open questions."
            ),
            "count_noun": "bodies visible",
            "stage_badge": "Sim-Rig-Sidecar / 22.5 in 1530 + upright Torrent + 8U tapped strips / concept v0.6",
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
