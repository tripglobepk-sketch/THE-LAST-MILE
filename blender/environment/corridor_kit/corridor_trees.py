"""THE LAST MILE — real conifer forest (Agent 1).

Photoreal forest for the Blackpine Corridor look-dev: instanced Poly Haven
fir trees (CC0, `ENV_TREE_FIR_01` = fir_tree_01, 1K). Each of the three model
variants ships three LODs; the look-dev scene uses LOD1 near the camera and
LOD2 further back. One mesh per variant is loaded; all trees share that mesh
(linked duplicates), so render memory and BVH stay small.

The asset files are not in git (assets/ is git-ignored; see ASSET_MANIFEST.md
and `scripts/asset_validation/fetch_free_assets.sh`). If the files are missing,
`fir_library_available()` returns False and the caller falls back to the
procedural conifers in corridor_geom.py.
"""
from __future__ import annotations

import math
import os
import random

import bpy

KIT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(KIT_DIR, "..", "..", ".."))
FIR_BLEND = os.path.join(REPO_ROOT, "assets", "environment", "ENV_TREE_FIR_01",
                         "fir_tree_01_1k.blend")
# the texture PNGs sit next to the .blend in textures/
FIR_TEXTURES = os.path.join(os.path.dirname(FIR_BLEND), "textures")

TRUNK_VARIANTS = {"a": "fir_tree_01_a", "b": "fir_tree_01_b", "c": "fir_tree_01_c"}
# model heights from the source file (m): a = 18.9, b = 14.1, c = 14.5
BASE_HEIGHT = {"a": 18.93, "b": 14.06, "c": 14.52}


def fir_library_available():
    if not os.path.exists(FIR_BLEND):
        return False
    if not os.path.isdir(FIR_TEXTURES):
        return False
    need = ("fir_tree_01_twig_diff_1k.png", "fir_tree_01_twig_alpha_1k.png",
            "fir_tree_01_bark_diff_1k.png")
    return all(os.path.exists(os.path.join(FIR_TEXTURES, n)) for n in need)


def load_fir_meshes(lods=("LOD1", "LOD2"), variants=("a", "b", "c")):
    """Append the fir meshes (one object per variant and LOD) into this file.

    Returns a dict {(variant, lod): mesh}. The temporary objects are removed;
    the caller instances the mesh data-blocks. Materials, textures and the
    alpha-cut twig cards come with the objects.
    """
    names = []
    keys = []
    for lod in lods:
        for v in variants:
            names.append("%s_%s" % (TRUNK_VARIANTS[v], lod))
            keys.append((v, lod))
    before = set(o.name for o in bpy.data.objects)
    todo = [n for n in names if n not in before]
    if todo:
        with bpy.data.libraries.load(FIR_BLEND, link=False) as (src, dst):
            dst.objects = todo
    # Collect by name: in an empty factory-startup scene the appended objects
    # have no collection yet, so dst.objects cannot be relied on after the load.
    by_name = {o.name: o for o in bpy.data.objects}
    info = {}
    temp = []
    for name, key in zip(names, keys):
        ob = by_name.get(name)
        if ob is not None and ob.type == "MESH" and key not in info:
            mesh = ob.data
            mesh["fir_base_height"] = BASE_HEIGHT[key[0]]
            info[key] = mesh
            if name not in before:
                temp.append(ob)
    # drop the temporary objects; the caller builds its own instances
    for ob in temp:
        bpy.data.objects.remove(ob, do_unlink=True)
    return info


def _instance(name, mesh, collection, base, rot_z, scale, tilt=0.0):
    ob = bpy.data.objects.new(name, mesh)
    ob.location = base
    ob.rotation_euler = (tilt, 0.0, rot_z)
    ob.scale = (scale, scale, scale)
    collection.objects.link(ob)
    return ob


def real_forest_strip(corridor_station0, corridor_station1, collection, side,
                      world_pos, fir_meshes, spacing=3.2, lateral_near=7.5,
                      lateral_far=52.0, seed=7, height_range=(15.0, 24.0),
                      skip_prob=0.10, lod_near="LOD1", lod_far="LOD2",
                      lod_far_from=34.0, camera_station=225.0):
    """Scatter real fir trees along one side of the road.

    side: 'L' (negative lateral) or 'R' (positive lateral).
    Two belts: a tall near belt (LOD1) and a darker far belt (LOD2).
    Trees further than `lod_far_from` * 1.6 metres from `camera_station` use
    the lighter LOD. Returns the list of tree objects.
    """
    rng = random.Random(seed)
    sign = -1.0 if side == "L" else 1.0
    cam_station = float(camera_station)
    variants = sorted({k[0] for k in fir_meshes})
    trees = []
    k = 0

    def add(station, lat, h, lod):
        nonlocal k
        v = rng.choice(variants)
        mesh = fir_meshes.get((v, lod)) or fir_meshes.get((v, "LOD2")) \
            or fir_meshes.get((v, "LOD1"))
        if mesh is None:
            return
        base_h = mesh.get("fir_base_height", 15.0)
        scale = h / base_h
        base = world_pos(station, lat, 0.0)
        base.z -= 0.06
        trees.append(_instance("ENV_FIR_%s_%04d" % (side, k), mesh, collection,
                               base, rng.uniform(0.0, math.tau), scale,
                               tilt=rng.uniform(-0.025, 0.025)))
        k += 1

    # near belt: tall, close to the verge
    s = float(corridor_station0)
    while s < corridor_station1:
        if rng.random() >= skip_prob:
            lat = sign * (lateral_near + (26.0 - lateral_near) * (rng.random() ** 1.25))
            h = rng.uniform(*height_range)
            lod = lod_near if abs(s - cam_station) <= lod_far_from * 1.6 else lod_far
            add(s, lat, h, lod)
        s += spacing * rng.uniform(0.55, 1.6)

    # far belt: lighter LOD, deeper in the forest
    s = float(corridor_station0)
    while s < corridor_station1:
        if rng.random() >= skip_prob + 0.05:
            lat = sign * (26.0 + (lateral_far - 26.0) * rng.random())
            h = rng.uniform(height_range[0] * 0.9, height_range[1] * 1.1)
            add(s, lat, h, lod_far)
        s += spacing * rng.uniform(0.9, 2.2)
    return trees
