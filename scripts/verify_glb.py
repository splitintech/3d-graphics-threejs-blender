#!/usr/bin/env python3
"""Independent standard-library GLB checks against authored expected outputs.
Checks containers, decoded vertex bounds (including node transforms), primitives,
embedded PNG dimensions, material mapping, coordinate conversion and clip targets.
"""
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
MODELS = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "assets/threejs-minimal/models"
MANIFEST = json.loads((ROOT / "assets/threejs-minimal/models/manifest.json").read_text())
TOL = MANIFEST["authoring"]["tolerance"]


def close(actual, expected):
    assert len(actual) == len(expected) and all(abs(a-b) < TOL for a, b in zip(actual, expected)), (actual, expected)


def verify(kind):
    spec = MANIFEST[kind]
    blob = (MODELS / spec["file"]).read_bytes()
    assert struct.unpack_from("<4sII", blob) == (b"glTF", 2, len(blob)), "Invalid GLB header"
    offset, chunks = 12, []
    while offset < len(blob):
        length, typ = struct.unpack_from("<II", blob, offset)
        assert length % 4 == 0 and offset + 8 + length <= len(blob), "Invalid GLB chunk"
        chunks.append((typ, blob[offset+8:offset+8+length]))
        offset += 8 + length
    assert len(chunks) == 2 and [c[0] for c in chunks] == [0x4E4F534A, 0x004E4942]
    doc, binary = json.loads(chunks[0][1]), chunks[1][1]
    assert doc["asset"]["version"] == "2.0"
    assert len(doc["buffers"]) == 1 and "uri" not in doc["buffers"][0]
    assert doc["buffers"][0]["byteLength"] <= len(binary)
    for view in doc["bufferViews"]:
        assert view.get("byteOffset", 0) + view["byteLength"] <= len(binary)
    def accessor(index):
        item = doc["accessors"][index]
        assert item["componentType"] == 5126 and "sparse" not in item
        view = doc["bufferViews"][item["bufferView"]]
        width = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[item["type"]]
        stride = view.get("byteStride", width * 4)
        start = view.get("byteOffset", 0) + item.get("byteOffset", 0)
        assert start + (item["count"] - 1) * stride + width * 4 <= view.get("byteOffset", 0) + view["byteLength"]
        return [struct.unpack_from("<" + "f" * width, binary, start + i * stride) for i in range(item["count"])]
    def transform(point, node):
        assert "matrix" not in node, "Fixture should use TRS"
        v = [a*b for a, b in zip(point, node.get("scale", [1]*3))]
        x, y, z, w = node.get("rotation", [0, 0, 0, 1])
        # Quaternion vector rotation, then translation.
        t = [2 * (y*v[2]-z*v[1]), 2 * (z*v[0]-x*v[2]), 2 * (x*v[1]-y*v[0])]
        cross = [y*t[2]-z*t[1], z*t[0]-x*t[2], x*t[1]-y*t[0]]
        return [v[i] + w*t[i] + cross[i] + node.get("translation", [0]*3)[i] for i in range(3)]
    points, nodes = [], []
    def walk(index, ancestors):
        node = doc["nodes"][index]
        if "mesh" in node:
            nodes.append(node["name"])
            for primitive in doc["meshes"][node["mesh"]]["primitives"]:
                assert "material" in primitive and primitive["material"] < len(doc["materials"])
                for point in accessor(primitive["attributes"]["POSITION"]):
                    for part in [node] + ancestors:
                        point = transform(point, part)
                    points.append(point)
        for child in node.get("children", []):
            walk(child, [node] + ancestors)
    for index in doc["scenes"][doc.get("scene", 0)]["nodes"]:
        walk(index, [])
    assert sorted(nodes) == sorted(spec["meshes"]), nodes
    assert sorted(m["name"] for m in doc["materials"]) == sorted(spec["materials"])
    low, high = [min(p[i] for p in points) for i in range(3)], [max(p[i] for p in points) for i in range(3)]
    close(low, spec["min"]); close(high, spec["max"])
    assert len(doc.get("textures", [])) == len(doc.get("images", [])) == spec["texture_count"]
    for image in doc.get("images", []):
        assert "uri" not in image and image["mimeType"] == "image/png"
        view = doc["bufferViews"][image["bufferView"]]
        png = binary[view.get("byteOffset", 0):][:view["byteLength"]]
        assert png[:8] == b"\x89PNG\r\n\x1a\n"
        assert list(struct.unpack_from(">II", png, 16)) == spec["texture_size"]
    clips = doc.get("animations", [])
    assert len(clips) == len(spec["clips"])
    for clip, expected in zip(clips, spec["clips"]):
        assert clip["name"] == expected["name"]
        for channel in clip["channels"]:
            assert doc["nodes"][channel["target"]["node"]]["name"] == expected["target"]
            assert channel["target"]["path"] == expected["path"]
            times = accessor(clip["samplers"][channel["sampler"]]["input"])
            close([times[0][0], times[-1][0]], [0, expected["duration"]])
    if kind == "reference":
        front = next(n for n in doc["nodes"] if n["name"] == "Front")
        close(front["translation"], spec["front_translation"])
        mat = next(m for m in doc["materials"] if m["name"] == spec["alpha"]["material"])
        assert mat["alphaMode"] == spec["alpha"]["mode"]
        close([mat["pbrMetallicRoughness"]["baseColorFactor"][3]], [spec["alpha"]["opacity"]])
        textured = next(m for m in doc["materials"] if m["name"] == "FrontChecker")
        assert "baseColorTexture" in textured["pbrMetallicRoughness"]
    return {"file": spec["file"], "bytes": len(blob), "meshes": nodes, "min": low, "max": high, "materials": len(doc["materials"]), "textures": spec["texture_count"], "clips": [c["name"] for c in clips], "generator": doc["asset"].get("generator")}

if __name__ == "__main__":
    print(json.dumps({kind: verify(kind) for kind in ["reference", "smoke"]}, indent=2))
