"""THE LAST MILE — S02_THE_BLACK_WAGON look-dev scene (Agent 1).

Builds the S02 hero-shot look-dev scene on the canonical BLACKPINE CORRIDOR
corridor and renders ONE still frame. It is a look test, not a finished shot:
no animation, no tire spray, no wiper, no lens dirt yet.

    blender -b --factory-startup --python blender/shots/S02_THE_BLACK_WAGON/lookdev_s02.py -- \
        --out build/shots/SHOT_S02_THE_BLACK_WAGON_lookdev.blend \
        --render build/shots/previews/S02_lookdev.png \
        --res 1920x1080 --samples 64

Camera: low front three-quarter at 0.55 m, 30 mm, f/2.8, 2.6 m right of the car
centre and 4.9 m ahead of it (SHOT_LIST.md S02; car placed at station 220 in the
right-hand lane, 220 m along the corridor).

Inputs: VEH_GWAGON_01 blockout (blender/vehicle/gwagon), corridor kit
(blender/environment/corridor_kit), Agent 2 world helper, CC0 asphalt maps.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
for p in (os.path.join(REPO, "blender", "environment", "corridor_kit"),
          os.path.join(REPO, "blender", "vehicle", "gwagon")):
    if p not in sys.path:
        sys.path.insert(0, p)
import corridor_kit as kit  # noqa: E402
import gwagon_blockout as gw  # noqa: E402
import gwagon_real as gwr  # noqa: E402

SHOT = "SHOT_S02_THE_BLACK_WAGON"
FRAME_START, FRAME_END = 193, 312
CAR_STATION = 220.0
CAR_LATERAL = 1.75          # right-hand lane centre
ROAD_S0, ROAD_S1 = 150.0, 290.0


def build_scene(args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = SHOT
    scene.frame_start = FRAME_START
    scene.frame_end = FRAME_END
    scene.frame_current = 254

    coll = bpy.data.collections.new(SHOT)
    scene.collection.children.link(coll)

    # ---------------- road, verges, forest floor ----------------
    asphalt = kit.wet_asphalt_material(wetness=1.0, puddle_bias=0.04)
    kit.road_ribbon("ENV_HWY_ROAD_S02", ROAD_S0, ROAD_S1, 2.0, 0.0, 4.25, 0.0,
                    asphalt, coll)
    gravel = kit.gravel_material()
    kit.road_ribbon("ENV_HWY_VERGE_L_S02", ROAD_S0, ROAD_S1, 2.0, -5.0, 0.75, -0.012,
                    gravel, coll)
    kit.road_ribbon("ENV_HWY_VERGE_R_S02", ROAD_S0, ROAD_S1, 2.0, 5.0, 0.75, -0.012,
                    gravel, coll)
    floor = kit.forest_floor_material()
    kit.road_ribbon("ENV_FOREST_FLOOR_L_S02", ROAD_S0, ROAD_S1, 4.0, -30.0, 25.0,
                    -0.04, floor, coll)
    kit.road_ribbon("ENV_FOREST_FLOOR_R_S02", ROAD_S0, ROAD_S1, 4.0, 30.0, 25.0,
                    -0.04, floor, coll)
    kit.road_markings(coll, ROAD_S0, ROAD_S1)

    # reflector posts along both verges
    for i, st in enumerate((200.0, 250.0)):
        for sign, side in ((-1.0, "L"), (1.0, "R")):
            kit.reflector_post("ENV_PROP_Reflector_%s_%d" % (side, i), st,
                               sign * 4.65, coll)

    # ---------------- forest ----------------
    kit.forest_strip(ROAD_S0, ROAD_S1, coll, "L", spacing=3.3, seed=11)
    kit.forest_strip(ROAD_S0, ROAD_S1, coll, "R", spacing=3.4, seed=23)

    # ---------------- car + lights ----------------
    rig = bpy.data.objects.new("VEH_GWAGON_01_Rig", None)
    rig.empty_display_type = "ARROWS"
    rig.empty_display_size = 1.0
    rig["road_station"] = CAR_STATION
    rig["lateral_offset"] = CAR_LATERAL
    rig["speed_mps"] = 30.0
    coll.objects.link(rig)
    kit.place_object(rig, CAR_STATION, CAR_LATERAL, 0.0)
    if args.car_model == "real" and gwr.source_available():
        root, _align, _faces = gwr.build_gwagon_real()
    else:
        if args.car_model == "real":
            print("S02 WARN: real G-Wagon STL missing; using the Agent 1 blockout")
        root = gw.build_gwagon()
    root.parent = rig

    # headlight beams: cool white 5500 K spots from the two lens anchors
    for sx, side in ((-1.0, "L"), (1.0, "R")):
        kit.add_spot(scene, "LIGHT_S02_Headlight_" + side,
                     (sx * 0.45, 2.30, 1.00),
                     (sx * 0.050, 1.0, -0.085), energy=args.headlight_w,
                     color=(0.86, 0.92, 1.0), size_deg=55.0, blend=0.45,
                     radius=0.06, collection=coll, parent=root)
        kit.add_point(scene, "LIGHT_S02_Tail_" + side,
                      (sx * 0.79, -2.34, 1.02), energy=30.0,
                      color=(1.0, 0.045, 0.02), radius=0.06, collection=coll,
                      parent=root)

    # ---------------- atmosphere ----------------
    kit.set_world_fog(scene, density=args.fog, color=(0.80, 0.86, 0.96),
                      sky_color=(0.010, 0.016, 0.032), sky_strength=1.6,
                      anisotropy=0.55)
    kit.add_sun(scene, "LIGHT_S02_NightSky", strength=1.1, color=(0.50, 0.64, 1.0),
                rotation_deg=(55.0, 0.0, -18.0), angle_deg=14.0)
    # soft cool "cloud glow" over the road: reveals the wet body and asphalt, no
    # visible source in frame (motivated by the overcast night sky, S02 lighting)
    glow_loc = kit.local_to_world(CAR_STATION, CAR_LATERAL, 0.0, 1.5, 4.0, 14.0)
    glow_tgt = kit.local_to_world(CAR_STATION, CAR_LATERAL, 0.0, 0.0, 0.0, 0.9)
    gdata = bpy.data.lights.new("LIGHT_S02_CloudGlow", "AREA")
    gdata.energy = args.glow_w
    gdata.size = 12.0
    gdata.color = (0.50, 0.64, 1.0)
    gob = bpy.data.objects.new("LIGHT_S02_CloudGlow", gdata)
    gob.location = glow_loc
    gob.rotation_euler = (glow_tgt - glow_loc).to_track_quat("-Z", "Y").to_euler()
    coll.objects.link(gob)

    # rain: streaks around the car front and the camera
    car_front = kit.local_to_world(CAR_STATION, CAR_LATERAL, 0.0, 0.0, 6.0, 0.0)
    kit.rain_streaks(coll, car_front, extent=(8.5, 11.0, 10.0), count=args.rain,
                     seed=5, length=0.42, width=0.006, slant=(0.055, 0.02))

    # ---------------- camera: CAM_S02_A ----------------
    cam_loc = kit.local_to_world(CAR_STATION, CAR_LATERAL, 0.0, 2.60, 4.90, 0.55)
    cam_tgt = kit.local_to_world(CAR_STATION, CAR_LATERAL, 0.0, -0.40, 0.50, 0.95)
    focus = kit.local_to_world(CAR_STATION, CAR_LATERAL, 0.0, 0.90, 2.30, 0.95)
    cam = kit.make_camera(scene, "CAM_S02_A", cam_loc, cam_tgt, lens=30.0, fstop=2.8,
                          focus_point=focus, collection=coll)

    kit.configure_render(scene, res=args.res, samples=args.samples,
                         exposure=args.exposure)
    if not args.no_bloom:
        kit.add_bloom(scene, threshold=1.0, size=6, mix=-0.60)
    return scene, cam, rig, root


def parse_args(argv):
    p = argparse.ArgumentParser(description="S02 look-dev scene")
    p.add_argument("--out", default="build/shots/SHOT_S02_THE_BLACK_WAGON_lookdev.blend")
    p.add_argument("--render", default="")
    p.add_argument("--res", default="960x540")
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--exposure", type=float, default=1.05)
    p.add_argument("--fog", type=float, default=0.0055)
    p.add_argument("--rain", type=int, default=1800)
    p.add_argument("--headlight-w", type=float, default=420.0)
    p.add_argument("--glow-w", type=float, default=3400.0)
    p.add_argument("--no-bloom", action="store_true")
    p.add_argument("--car-model", choices=("real", "blockout"), default="real")
    p.add_argument("--no-save", action="store_true")
    return p.parse_args(argv)


def main(argv=None):
    argv = list(sys.argv[1:]) if argv is None else argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    args = parse_args(argv)
    args.res = tuple(int(v) for v in args.res.lower().split("x"))

    t0 = time.time()
    scene, cam, rig, root = build_scene(args)
    build_seconds = round(time.time() - t0, 2)
    print("S02_BUILD_OK", json.dumps({"seconds": build_seconds,
                                      "objects": len(scene.objects)}))

    result = {"shot": SHOT, "lookdev": True, "frame": scene.frame_current,
              "car_model": args.car_model,
              "resolution": list(args.res), "samples": args.samples,
              "build_seconds": build_seconds, "object_count": len(scene.objects),
              "camera": cam.name, "car_station": CAR_STATION}

    if args.render:
        out_png = os.path.abspath(args.render)
        os.makedirs(os.path.dirname(out_png), exist_ok=True)
        scene.render.filepath = out_png
        t = time.time()
        bpy.ops.render.render(write_still=True)
        secs = round(time.time() - t, 2)
        result["render_seconds"] = secs
        result["render_file"] = out_png
        result["render_bytes"] = os.path.getsize(out_png) if os.path.exists(out_png) else 0
        print("S02_RENDER_OK", json.dumps({"seconds": secs,
                                           "bytes": result["render_bytes"]}))

    if not args.no_save:
        out = os.path.abspath(args.out)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=out)
        with open(os.path.splitext(out)[0] + ".json", "w") as fh:
            json.dump(result, fh, indent=2)
        print("S02_SAVED", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
