#!/usr/bin/env python3
"""THE LAST MILE — render one chunk of frames of a shot .blend (Cycles CPU).

Run inside Blender on a built shot .blend:

    blender -b build/shots/S12_TITLE_CARD.blend --factory-startup \
        --python-exit-code 1 --python scripts/rendering/render_frames.py -- \
        --shot S12_TITLE_CARD --start 1897 --end 1908 --out-dir renders/frames \
        --width 480 --height 270 --samples 8 --chunk 0

Behaviour:
  * renders the frame range [start, end] with the scene's own camera and engine
  * writes renders/frames/<Shot ID>/<Shot ID>_<frame:04d>.png (global frame numbers)
  * resume: a frame that already exists with the right size is kept and re-timed as 0
  * per-frame timing and memory go to render_stats.json (schema tlm-render-stats/1)
  * one failed frame fails the run: the script exits non-zero and the job fails

The script never simulates, never edits the .blend on disk and never pushes.
"""

import argparse
import json
import os
import platform
import resource
import struct
import sys
import time

import bpy

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser(description="Render frames of one shot chunk")
    p.add_argument("--shot", required=True)
    p.add_argument("--start", type=int, required=True)
    p.add_argument("--end", type=int, required=True)
    p.add_argument("--out-dir", default="renders/frames")
    p.add_argument("--chunk", type=int, default=0, help="chunk index, for the stats file name")
    p.add_argument("--width", type=int, default=0, help="0 = keep the scene value")
    p.add_argument("--height", type=int, default=0, help="0 = keep the scene value")
    p.add_argument("--percent", type=int, default=100)
    p.add_argument("--samples", type=int, default=0, help="0 = keep the scene value")
    p.add_argument("--denoise", type=int, default=1)
    p.add_argument("--color-depth", choices=["8", "16"], default="0", help="0 = keep the scene value")
    p.add_argument("--resume", type=int, default=1)
    p.add_argument("--stats", default=None, help="stats JSON path; default is <out-dir>/<shot>/render_stats_chunk_<n>.json")
    p.add_argument("--min-bytes", type=int, default=100)
    return p.parse_args(argv)


def png_size(path):
    """Width and height from the PNG header, or (0, 0) if it is not a PNG."""
    try:
        with open(path, "rb") as fh:
            head = fh.read(24)
        if len(head) < 24 or head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
            return (0, 0)
        w, h = struct.unpack(">II", head[16:24])
        return (int(w), int(h))
    except OSError:
        return (0, 0)


def frame_path(out_dir, shot, frame):
    return os.path.join(out_dir, shot, "%s_%04d.png" % (shot, frame))


def frame_is_valid(path, width, height, min_bytes):
    if not os.path.isfile(path):
        return False, "missing"
    size = os.path.getsize(path)
    if size < min_bytes:
        return False, "too small (%d bytes)" % size
    w, h = png_size(path)
    if (w, h) != (width, height):
        return False, "wrong size %dx%d" % (w, h)
    return True, "ok"


def main():
    args = parse_args()
    if args.end < args.start:
        print("RENDER_FRAMES_FAILED end < start", file=sys.stderr)
        return 1
    if not bpy.data.filepath:
        print("RENDER_FRAMES_FAILED no .blend is open", file=sys.stderr)
        return 1

    scene = bpy.context.scene
    if args.width > 0:
        scene.render.resolution_x = args.width
    if args.height > 0:
        scene.render.resolution_y = args.height
    scene.render.resolution_percentage = args.percent
    if args.samples > 0 and scene.render.engine == "CYCLES":
        scene.cycles.samples = args.samples
    if scene.render.engine == "CYCLES":
        scene.cycles.use_denoising = bool(args.denoise)
    if args.color_depth != "0":
        scene.render.image_settings.color_depth = args.color_depth
    scene.render.image_settings.file_format = "PNG"
    scene.render.use_file_extension = True
    scene.render.use_overwrite = True
    scene.render.use_placeholder = False

    width = int(round(scene.render.resolution_x * scene.render.resolution_percentage / 100.0))
    height = int(round(scene.render.resolution_y * scene.render.resolution_percentage / 100.0))

    shot_dir = os.path.join(os.path.abspath(args.out_dir), args.shot)
    os.makedirs(shot_dir, exist_ok=True)
    stats_path = args.stats or os.path.join(
        shot_dir, "render_stats_chunk_%03d.json" % args.chunk)

    stats = {
        "schema": "tlm-render-stats/1",
        "shot_id": args.shot,
        "chunk": args.chunk,
        "scene": scene.name,
        "engine": scene.render.engine,
        "device": "CPU" if scene.render.engine == "CYCLES" else "scene-default",
        "samples": scene.cycles.samples if scene.render.engine == "CYCLES" else None,
        "denoise": bool(scene.cycles.use_denoising) if scene.render.engine == "CYCLES" else None,
        "width": width,
        "height": height,
        "color_depth": scene.render.image_settings.color_depth,
        "frame_start": args.start,
        "frame_end": args.end,
        "frame_count": args.end - args.start + 1,
        "resume": bool(args.resume),
        "blender_version": bpy.app.version_string,
        "python_version": platform.python_version(),
        "host": platform.node(),
        "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "frames": [],
        "failed_frames": [],
        "ok": False,
    }

    t_all = time.time()
    rendered_seconds = 0.0
    kept = 0

    for frame in range(args.start, args.end + 1):
        out_png = frame_path(args.out_dir, args.shot, frame)
        if args.resume:
            good, reason = frame_is_valid(out_png, width, height, args.min_bytes)
            if good:
                kept += 1
                stats["frames"].append({"frame": frame, "seconds": 0.0, "skipped": True,
                                        "bytes": os.path.getsize(out_png)})
                print("RENDER_SKIP frame %04d exists" % frame)
                continue
            if os.path.isfile(out_png):
                print("RENDER_REDO frame %04d: %s" % (frame, reason))

        scene.frame_set(frame)
        scene.render.filepath = out_png
        t0 = time.time()
        try:
            bpy.ops.render.render(write_still=True)
            seconds = time.time() - t0
        except Exception as exc:  # noqa: BLE001 - record and fail the chunk
            seconds = time.time() - t0
            stats["frames"].append({"frame": frame, "seconds": round(seconds, 3), "ok": False,
                                    "error": "%s: %s" % (type(exc).__name__, exc)})
            stats["failed_frames"].append(frame)
            print("RENDER_FRAME_FAILED frame %04d: %s: %s" % (frame, type(exc).__name__, exc),
                  file=sys.stderr)
            continue

        good, reason = frame_is_valid(out_png, width, height, args.min_bytes)
        rendered_seconds += seconds
        entry = {
            "frame": frame,
            "seconds": round(seconds, 3),
            "bytes": os.path.getsize(out_png) if os.path.isfile(out_png) else 0,
            "ok": good,
        }
        if not good:
            entry["error"] = reason
            stats["failed_frames"].append(frame)
            print("RENDER_FRAME_FAILED frame %04d: %s" % (frame, reason), file=sys.stderr)
        stats["frames"].append(entry)
        print("RENDER_FRAME frame %04d %.2fs %s" % (frame, seconds,
                                                    "ok" if good else "FAILED: " + reason))

    elapsed = time.time() - t_all
    rendered_frames = [f for f in stats["frames"] if not f.get("skipped") and f.get("ok", False)]
    stats.update({
        "ok": len(stats["failed_frames"]) == 0,
        "kept_frames": kept,
        "rendered_frames": len(rendered_frames),
        "render_seconds": round(rendered_seconds, 3),
        "wall_seconds": round(elapsed, 3),
        "seconds_per_frame": round(rendered_seconds / len(rendered_frames), 3) if rendered_frames else None,
        "peak_rss_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0, 1),
        "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "blend": bpy.data.filepath,
    })
    with open(stats_path, "w", encoding="utf-8") as fh:
        json.dump(stats, fh, indent=2)

    if not stats["ok"]:
        print("RENDER_FRAMES_FAILED %d frame(s) failed: %s" % (
            len(stats["failed_frames"]), stats["failed_frames"]), file=sys.stderr)
        return 1
    print("RENDER_FRAMES_OK %s frames %04d-%04d chunk %d: %d rendered, %d kept, %.1fs wall, %.2fs/frame" % (
        args.shot, args.start, args.end, args.chunk, len(rendered_frames), kept,
        elapsed, stats["seconds_per_frame"] or 0.0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
