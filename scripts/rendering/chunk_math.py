#!/usr/bin/env python3
"""THE LAST MILE — turn measured smoke-test numbers into chunk sizes.

Reads the JSON metrics written by scripts/rendering/blender_smoke_test.py and
prints a conservative chunk plan for the planned 1920x1080 Cycles render.

    python3 scripts/rendering/chunk_math.py --metrics-dir renders/smoke \
        --out renders/smoke/chunk_plan.json

Method (deliberately conservative):

1. Prefer the measured 1920x1080 corridor probe as the anchor.
2. If it is missing, scale the largest measured corridor frame to 1920x1080 by
   pixel count. This ignores scene-detail effects and is therefore only a
   fallback.
3. Scale the anchor to the tier sample count **linearly** in samples. Adaptive
   sampling usually makes this an over-estimate, which is the safe direction.
4. frames_per_chunk = floor(target_minutes * 60 / seconds_per_frame), never more
   than a hard cap, never less than 4.
5. Report the job time implied for a full chunk and flag it if it is close to
   the job timeout.

These are estimates from a stand-in scene, not measurements of a real shot.
Every real shot must be calibrated again once it exists.
"""

from __future__ import annotations

import argparse
import glob
import json
import math
import os
import sys

TARGET_PIXELS = 1920 * 1080
# Tier sample counts from TECHNICAL_SPECIFICATION.md §7.5 (to be re-confirmed).
TIERS = {
    "A": {"samples": 128, "target_minutes": 75},
    "B": {"samples": 96, "target_minutes": 75},
    "C": {"samples": 96, "target_minutes": 60},
}
JOB_TIMEOUT_MINUTES = 330
HARD_MAX_FRAMES = 48
MIN_FRAMES = 4


def load_metrics(metrics_dir):
    out = []
    for path in sorted(glob.glob(os.path.join(metrics_dir, "*.json"))):
        try:
            data = json.load(open(path, encoding="utf-8"))
        except Exception:
            continue
        if data.get("ok") and data.get("render_seconds") and data.get("scene") == "corridor":
            data["_path"] = path
            out.append(data)
    return out


def pick_anchor(metrics):
    """Return (seconds_per_frame, samples, width, height, method)."""
    hd = [m for m in metrics if m["width"] == 1920 and m["height"] == 1080]
    if hd:
        m = max(hd, key=lambda x: x["samples"])
        return m["render_seconds"], m["samples"], 1920, 1080, "measured 1920x1080 corridor probe"
    if metrics:
        m = max(metrics, key=lambda x: x["width"] * x["height"])
        return m["render_seconds"], m["samples"], m["width"], m["height"], (
            "scaled from %dx%d probe (pixel-count scaling)" % (m["width"], m["height"]))
    return None


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--metrics-dir", default="renders/smoke")
    p.add_argument("--out", default="")
    p.add_argument("--target-pixels", type=int, default=TARGET_PIXELS)
    args = p.parse_args(argv)

    metrics = load_metrics(args.metrics_dir)
    anchor = pick_anchor(metrics)
    if anchor is None:
        print("ERROR: no successful corridor metrics found in %s" % args.metrics_dir, file=sys.stderr)
        print("Run: blender -b --factory-startup --python scripts/rendering/blender_smoke_test.py "
              "-- --scene corridor ...", file=sys.stderr)
        return 2

    seconds, samples, w, h, method = anchor
    if (w, h) != (1920, 1080):
        seconds *= args.target_pixels / float(w * h)

    plan = {
        "schema": "tlm-chunk-plan/1",
        "method": method,
        "anchor": {"seconds": round(seconds, 3), "samples": samples,
                   "measured_resolution": [w, h], "target_resolution": [1920, 1080]},
        "assumptions": [
            "linear scaling in samples (adaptive sampling usually makes this an over-estimate)",
            "linear scaling in pixels when the anchor is not 1080p",
            "render time per frame is assumed constant inside a shot",
            "denoising cost is included in the measured anchor",
            "stand-in scene, not a built film shot: re-calibrate per shot",
        ],
        "policy": {
            "job_timeout_minutes": JOB_TIMEOUT_MINUTES,
            "hard_max_frames_per_chunk": HARD_MAX_FRAMES,
            "min_frames_per_chunk": MIN_FRAMES,
        },
        "tiers": {},
    }

    print("%-4s %-7s %-14s %-14s %-12s %-8s" % ("tier", "samples", "s/frame est", "frames/chunk",
                                                "chunk min", "job ok?"))
    for tier, cfg in TIERS.items():
        sec_per_frame = seconds * (cfg["samples"] / float(samples))
        frames = int(math.floor(cfg["target_minutes"] * 60.0 / sec_per_frame))
        frames = max(MIN_FRAMES, min(HARD_MAX_FRAMES, frames))
        chunk_minutes = sec_per_frame * frames / 60.0
        safe = chunk_minutes < JOB_TIMEOUT_MINUTES * 0.75
        plan["tiers"][tier] = {
            "samples": cfg["samples"],
            "target_minutes": cfg["target_minutes"],
            "seconds_per_frame": round(sec_per_frame, 1),
            "frames_per_chunk": frames,
            "chunk_minutes": round(chunk_minutes, 1),
            "within_job_budget": safe,
        }
        print("%-4s %-7d %-14.1f %-14d %-12.1f %-8s" % (
            tier, cfg["samples"], sec_per_frame, frames, chunk_minutes, "yes" if safe else "NO"))

    total_frames = 2016
    a_frames = int(plan["tiers"]["A"]["frames_per_chunk"])
    plan["film_estimate"] = {
        "total_frames": total_frames,
        "chunks_if_all_tier_A": int(math.ceil(total_frames / float(a_frames))),
        "wall_hours_if_all_tier_A_serial": round(
            total_frames * plan["tiers"]["A"]["seconds_per_frame"] / 3600.0, 1),
        "note": "Serial wall time. Parallel chunk jobs reduce it. This is an estimate, not a promise.",
    }
    print("\nfilm estimate (all tier A, serial): %.1f h for %d frames, %d chunks"
          % (plan["film_estimate"]["wall_hours_if_all_tier_A_serial"], total_frames,
             plan["film_estimate"]["chunks_if_all_tier_A"]))

    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(plan, fh, indent=2)
        print("wrote %s" % args.out)
    print("CHUNK_MATH_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
