#!/usr/bin/env python3
"""THE LAST MILE — validate a range of rendered frames (pure Python + FFmpeg).

    python3 scripts/quality_control/check_frames.py --shot S12_TITLE_CARD \
        --frames-dir renders/frames --start 1897 --end 1908 \
        --width 480 --height 270 --out renders/frames/check.json

Checks every frame number in [start, end]:
  * the file exists: renders/frames/<Shot ID>/<Shot ID>_<frame:04d>.png
  * it is a real PNG with the expected width and height (read from IHDR)
  * its byte size is at least --min-bytes (a cut or empty file fails)
  * it is not black (mean luminance from a 32x18 FFmpeg downscale)
    Frames in --allow-black ranges (for example the fade to black) skip only
    the black check.
  * the frame-to-frame mean luminance does not jump above --max-jump, which
    catches a corrupt or mismatched frame in a fade or hold.

A failure exits non-zero (the CI job fails). The JSON report lists every frame.
"""

import argparse
import json
import os
import struct
import subprocess
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def parse_args():
    p = argparse.ArgumentParser(description="Validate rendered frames")
    p.add_argument("--shot", required=True)
    p.add_argument("--frames-dir", default="renders/frames")
    p.add_argument("--start", type=int, required=True)
    p.add_argument("--end", type=int, required=True)
    p.add_argument("--width", type=int, required=True)
    p.add_argument("--height", type=int, required=True)
    p.add_argument("--min-bytes", type=int, default=1000)
    p.add_argument("--black-threshold", type=float, default=0.004,
                   help="mean luminance below this counts as a black frame (0..1)")
    p.add_argument("--allow-black", default="",
                   help="comma list of frame ranges where black is allowed, e.g. 2003:2016")
    p.add_argument("--max-jump", type=float, default=0.25,
                   help="max allowed change of mean luminance between neighbours (0..1), 0 = off")
    p.add_argument("--ffmpeg", default="ffmpeg")
    p.add_argument("--out", default=None, help="write the JSON report here")
    return p.parse_args()


def parse_ranges(text):
    out = []
    for part in text.replace(" ", "").split(","):
        if not part:
            continue
        if ":" in part:
            a, b = part.split(":", 1)
            out.append((int(a), int(b)))
        else:
            out.append((int(part), int(part)))
    return out


def png_info(path):
    """Return (width, height, bit_depth, color_type) or None if not a valid PNG start."""
    try:
        with open(path, "rb") as fh:
            head = fh.read(33)
    except OSError:
        return None
    if len(head) < 33 or head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
        return None
    w, h = struct.unpack(">II", head[16:24])
    return int(w), int(h), int(head[24]), int(head[25])


def mean_luminance(path, ffmpeg):
    """Mean luminance in 0..1 from a 32x18 gray downscale (fast, dependency-light)."""
    cmd = [ffmpeg, "-v", "error", "-nostdin", "-i", path, "-vf", "scale=32:18,format=gray",
           "-f", "rawvideo", "-"]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if res.returncode != 0 or not res.stdout:
        return None, (res.stderr.decode("utf-8", "replace").strip()[:200] or "ffmpeg produced no pixels")
    data = res.stdout
    return sum(data) / (len(data) * 255.0), ""


def main():
    args = parse_args()
    allow_black = parse_ranges(args.allow_black)
    shot_dir = os.path.join(args.frames_dir, args.shot)
    report = {
        "schema": "tlm-frame-check/1",
        "shot_id": args.shot,
        "frames_dir": os.path.abspath(shot_dir),
        "frame_start": args.start,
        "frame_end": args.end,
        "expected_count": args.end - args.start + 1,
        "expected_resolution": [args.width, args.height],
        "frames": [],
        "missing": [],
        "bad": [],
        "black": [],
        "ok": False,
    }

    prev_luma = None
    prev_frame = None
    for frame in range(args.start, args.end + 1):
        path = os.path.join(shot_dir, "%s_%04d.png" % (args.shot, frame))
        entry = {"frame": frame, "file": path}
        if not os.path.isfile(path):
            entry["status"] = "missing"
            report["missing"].append(frame)
            report["frames"].append(entry)
            prev_luma, prev_frame = None, None
            continue

        size = os.path.getsize(path)
        entry["bytes"] = size
        info = png_info(path)
        if size < args.min_bytes:
            entry["status"] = "bad"
            entry["error"] = "file too small (%d bytes)" % size
            report["bad"].append(frame)
            report["frames"].append(entry)
            prev_luma, prev_frame = None, None
            continue
        if info is None:
            entry["status"] = "bad"
            entry["error"] = "not a PNG (bad signature or header)"
            report["bad"].append(frame)
            report["frames"].append(entry)
            prev_luma, prev_frame = None, None
            continue
        w, h, depth, ctype = info
        entry.update({"width": w, "height": h, "bit_depth": depth, "color_type": ctype})
        if (w, h) != (args.width, args.height):
            entry["status"] = "bad"
            entry["error"] = "wrong resolution %dx%d (expected %dx%d)" % (w, h, args.width, args.height)
            report["bad"].append(frame)
            report["frames"].append(entry)
            prev_luma, prev_frame = None, None
            continue

        luma, err = mean_luminance(path, args.ffmpeg)
        if luma is None:
            entry["status"] = "bad"
            entry["error"] = "cannot decode: %s" % err
            report["bad"].append(frame)
            report["frames"].append(entry)
            prev_luma, prev_frame = None, None
            continue
        entry["mean_luminance"] = round(luma, 5)

        in_allow = any(a <= frame <= b for a, b in allow_black)
        if luma < args.black_threshold and not in_allow:
            entry["status"] = "black"
            entry["error"] = "mean luminance %.5f below %.5f" % (luma, args.black_threshold)
            report["black"].append(frame)
            report["frames"].append(entry)
            prev_luma, prev_frame = luma, frame
            continue

        if (args.max_jump > 0 and prev_luma is not None
                and abs(luma - prev_luma) > args.max_jump):
            entry["status"] = "bad"
            entry["error"] = "luminance jump %.4f from frame %d exceeds %.2f" % (
                abs(luma - prev_luma), prev_frame, args.max_jump)
            report["bad"].append(frame)
            report["frames"].append(entry)
            prev_luma, prev_frame = luma, frame
            continue

        entry["status"] = "ok"
        report["frames"].append(entry)
        prev_luma, prev_frame = luma, frame

    report["count"] = len(report["frames"])
    report["ok"] = not report["missing"] and not report["bad"] and not report["black"]
    report["summary"] = {
        "expected": report["expected_count"],
        "present": report["count"],
        "ok": sum(1 for f in report["frames"] if f.get("status") == "ok"),
        "missing": len(report["missing"]),
        "bad": len(report["bad"]),
        "black": len(report["black"]),
    }

    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)

    if report["missing"]:
        print("CHECK_FRAMES missing frames: %s" % report["missing"], file=sys.stderr)
    if report["bad"]:
        print("CHECK_FRAMES bad frames: %s" % report["bad"], file=sys.stderr)
    if report["black"]:
        print("CHECK_FRAMES black frames: %s" % report["black"], file=sys.stderr)
    print("CHECK_FRAMES %s frames %04d-%04d: %d/%d ok, %d missing, %d bad, %d black" % (
        args.shot, args.start, args.end, report["summary"]["ok"], report["expected_count"],
        report["summary"]["missing"], report["summary"]["bad"], report["summary"]["black"]))
    if not report["ok"]:
        print("CHECK_FRAMES_FAILED", file=sys.stderr)
        return 1
    print("CHECK_FRAMES_OK %s" % args.shot)
    return 0


if __name__ == "__main__":
    sys.exit(main())
