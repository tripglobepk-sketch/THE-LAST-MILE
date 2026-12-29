#!/usr/bin/env python3
"""THE LAST MILE — BLACKPINE CORRIDOR world helper (Task T-004).

Pure Python (no Blender import at module level) so it can be tested in CI and
used by Blender scripts alike.

The world is one road centreline, described in **road stations**: the distance
in metres along the road from the start of S01. Station 0 is the world origin,
on the asphalt centreline (Z = 0). All shots place objects with

    world(station, lateral_offset, height)

where ``lateral_offset`` is positive to the **right** of the direction of travel
(+Y at rest, see TECHNICAL_SPECIFICATION.md §3).

Geometry model
--------------
The centreline is defined by a curvature profile (radius and turn direction per
station range) and a gentle climb near the tunnel. Curvature is integrated at
0.5 m steps, so station really is arc length along the road.

CLI
---
    python3 scripts/scene_generation/world_helper.py --self-test
    python3 scripts/scene_generation/world_helper.py --now
    python3 scripts/scene_generation/world_helper.py --stations 0 120 720 1200
    python3 scripts/scene_generation/world_helper.py --json --stations 0 1200
    python3 scripts/scene_generation/world_helper.py --check-shot-list SHOT_LIST.md
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys

# ----------------------------------------------------------------------------
# Constants (metres). Keep in sync with TECHNICAL_SPECIFICATION.md §3 and
# SHOT_LIST.md.
# ----------------------------------------------------------------------------
CORRIDOR_START = 0.0
CORRIDOR_END = 1300.0        # road model ends 100 m past the tunnel portal
PORTAL_STATION = 1200.0      # tunnel portal (S11, S12)
SAMPLE_STEP = 0.5            # centreline sampling step, metres
LANE_WIDTH = 3.5             # one lane
ASPHALT_WIDTH = 2 * LANE_WIDTH + 1.5   # two lanes + edge strip, metres
SHOULDER_WIDTH = 1.5
FPS = 24

# Curvature profile: (station_start, station_end, radius_m).
# radius_m > 0 turns left (heading increases), < 0 turns right, None = straight.
# Fictional layout, documented in docs/architecture/WORLD_LAYOUT.md.
CURVATURE_PROFILE = [
    (0.0, 150.0, None),        # S01 start: straight
    (150.0, 330.0, -1200.0),   # gentle right curve (S02, S03)
    (330.0, 600.0, None),      # straight (S04, S05)
    (600.0, 780.0, 1500.0),    # gentle left (S06)
    (780.0, 1000.0, -1800.0),  # very gentle right (S09, S10)
    (1000.0, 1180.0, 1400.0),  # gentle left into the portal (S11)
    (1180.0, 1300.0, None),    # straight through the portal
]

# Height profile: (station_start, station_end, grade) — grade is rise/run.
# The road climbs slightly toward the tunnel, as described in SHOT_LIST.md S11.
GRADE_PROFILE = [
    (0.0, 900.0, 0.0),
    (900.0, 1200.0, 0.007),    # 0.7 % climb: +2.1 m at the portal
    (1200.0, 1300.0, 0.0),
]


def _curvature_at(station: float) -> float:
    for start, end, radius in CURVATURE_PROFILE:
        if start <= station < end:
            return 0.0 if radius is None else 1.0 / radius
    return 0.0


def _grade_at(station: float) -> float:
    for start, end, grade in GRADE_PROFILE:
        if start <= station < end:
            return grade
    return 0.0


class RoadCorridor:
    """Road centreline with station -> world conversion."""

    def __init__(self, start: float = CORRIDOR_START, end: float = CORRIDOR_END,
                 step: float = SAMPLE_STEP) -> None:
        self.start = float(start)
        self.end = float(end)
        self.step = float(step)
        self._build()

    # -- construction ---------------------------------------------------
    def _build(self) -> None:
        n = int(round((self.end - self.start) / self.step)) + 1
        self._s = []
        self._x = []
        self._y = []
        self._z = []
        self._theta = []   # heading, radians, measured from +Y toward +X

        s = self.start
        x = 0.0
        y = 0.0
        z = 0.0
        theta = 0.0
        for i in range(n):
            self._s.append(s)
            self._x.append(x)
            self._y.append(y)
            self._z.append(z)
            self._theta.append(theta)
            if i == n - 1:
                break
            # midpoint integration for a second-order accurate curve
            k_mid = _curvature_at(s + 0.5 * self.step)
            g_mid = _grade_at(s + 0.5 * self.step)
            theta_mid = theta + 0.5 * k_mid * self.step
            x += math.sin(theta_mid) * self.step
            y += math.cos(theta_mid) * self.step
            z += g_mid * self.step
            theta += k_mid * self.step
            s += self.step

    # -- lookup ---------------------------------------------------------
    def _index(self, station: float) -> tuple[int, float]:
        if station < self.start - 1e-9 or station > self.end + 1e-9:
            raise ValueError(
                "station %.3f is outside the corridor [%.1f, %.1f]" % (station, self.start, self.end)
            )
        t = (station - self.start) / self.step
        i = int(math.floor(t))
        if i >= len(self._s) - 1:
            i = len(self._s) - 2
        return i, t - i

    def frame(self, station: float) -> dict:
        """Return origin, tangent, right and up vectors at a station."""
        i, f = self._index(station)
        x = self._x[i] + (self._x[i + 1] - self._x[i]) * f
        y = self._y[i] + (self._y[i + 1] - self._y[i]) * f
        z = self._z[i] + (self._z[i + 1] - self._z[i]) * f
        theta = self._theta[i] + (self._theta[i + 1] - self._theta[i]) * f
        tangent = (math.sin(theta), math.cos(theta), 0.0)
        right = (math.cos(theta), -math.sin(theta), 0.0)
        return {
            "station": float(station),
            "origin": (x, y, z),
            "tangent": tangent,
            "right": right,
            "up": (0.0, 0.0, 1.0),
            "heading_rad": theta,
            "heading_deg": math.degrees(theta),
        }

    def world(self, station: float, lateral_offset: float = 0.0, height: float = 0.0) -> dict:
        """Station + lateral offset (metres, + = right) + height -> world point."""
        fr = self.frame(station)
        ox, oy, oz = fr["origin"]
        rx, ry, _ = fr["right"]
        return {
            "x": ox + rx * lateral_offset,
            "y": oy + ry * lateral_offset,
            "z": oz + height,
            "heading_rad": fr["heading_rad"],
            "heading_deg": fr["heading_deg"],
        }

    def point(self, station: float, lateral_offset: float = 0.0, height: float = 0.0) -> tuple:
        w = self.world(station, lateral_offset, height)
        return (w["x"], w["y"], w["z"])

    def world_to_station(self, x: float, y: float) -> tuple:
        """Nearest centreline station for an approximate world point.

        Returns (station, signed_lateral_offset, distance).
        """
        best = None
        for i in range(len(self._s)):
            d2 = (self._x[i] - x) ** 2 + (self._y[i] - y) ** 2
            if best is None or d2 < best[0]:
                best = (d2, i)
        _, i = best
        s = self._s[i]
        fr = self.frame(s)
        dx, dy = x - fr["origin"][0], y - fr["origin"][1]
        lateral = dx * fr["right"][0] + dy * fr["right"][1]
        return (s, lateral, math.sqrt(best[0]))

    # -- convenience -----------------------------------------------------
    def lane_centre(self, station: float, lane: str = "right") -> tuple:
        """Centre of a travel lane. lane='right' is +LANE_WIDTH/2."""
        sign = 1.0 if lane == "right" else -1.0
        return self.point(station, sign * LANE_WIDTH / 2.0)

    def camera_station(self, station: float, lateral: float, height: float,
                       lens_mm: float, aim_station: float | None = None) -> dict:
        """Helper for shot layout: camera position plus a look-at point."""
        cam = self.world(station, lateral, height)
        aim = self.world(aim_station if aim_station is not None else station + 20.0, 0.0, 1.0)
        return {"location": (cam["x"], cam["y"], cam["z"]), "aim": (aim["x"], aim["y"], aim["z"]),
                "lens_mm": lens_mm}

    def length(self) -> float:
        return self._s[-1] - self._s[0]

    def sample_stations(self, every: float = 50.0) -> list:
        out = []
        s = self.start
        while s <= self.end + 1e-9:
            out.append(round(s, 3))
            s += every
        return out


# Module-level default corridor, used by Blender shot builds.
CORRIDOR = RoadCorridor()


def world(station: float, lateral_offset: float = 0.0, height: float = 0.0) -> dict:
    """Module-level shortcut: station -> world point."""
    return CORRIDOR.world(station, lateral_offset, height)


# ----------------------------------------------------------------------------
# Self-test and shot-list validation
# ----------------------------------------------------------------------------
def self_test() -> int:
    c = RoadCorridor()
    failures = []

    def check(name, cond, detail=""):
        if not cond:
            failures.append("%s %s" % (name, detail))
        print("%-42s %s %s" % (name, "PASS" if cond else "FAIL", detail))

    check("corridor length >= 1300 m", c.length() >= 1300.0, "%.2f m" % c.length())

    p0 = c.point(0.0)
    check("station 0 is the world origin", abs(p0[0]) < 1e-9 and abs(p0[1]) < 1e-9 and abs(p0[2]) < 1e-9,
          str(tuple(round(v, 6) for v in p0)))

    fr = c.frame(0.0)
    check("station 0 faces +Y", fr["tangent"][1] > 0.999, str(tuple(round(v, 4) for v in fr["tangent"])))

    # arc-length check: the polyline distance must match station differences
    total = 0.0
    prev = c.point(0.0)
    for s in range(1, int(c.end) + 1):
        cur = c.point(float(s))
        total += math.dist(prev, cur)
        prev = cur
    check("station is arc length (1 m steps)", abs(total - c.end) / c.end < 0.01,
          "walked %.2f m for %.0f m of station" % (total, c.end))

    # lateral offset direction: right of travel at a straight section is +X
    right_point = c.point(400.0, 9.0)
    check("lateral +9 m is to the right (X + 9)", abs(right_point[0] - c.point(400.0)[0] - 9.0) < 0.15,
          "dx=%.3f" % (right_point[0] - c.point(400.0)[0]))

    check("height raises Z", abs(c.point(400.0, 0.0, 1.6)[2] - c.point(400.0)[2] - 1.6) < 1e-6)

    portal = c.frame(PORTAL_STATION)
    check("portal station is in range", c.start < PORTAL_STATION <= c.end, "%.1f m" % PORTAL_STATION)
    check("road climbs to the portal", portal["origin"][2] > 1.5, "z=%.2f m" % portal["origin"][2])

    # shot stations from SHOT_LIST.md summary table
    shot_stations = {
        "S01": (0, 180), "S02": (180, 260), "S03": (260, 420), "S04": (380, 480),
        "S05": (470, 560), "S06": (560, 640), "S07": (640, 700), "S08": (700, 720),
        "S09": (720, 830), "S10": (830, 930), "S11": (930, 1200), "S12": (1165, 1200),
    }
    bad = []
    for shot, (a, b) in shot_stations.items():
        try:
            c.point(float(a))
            c.point(float(b))
        except ValueError as exc:
            bad.append("%s: %s" % (shot, exc))
    check("all 12 shot station ranges resolve", not bad, "; ".join(bad))

    # world -> station round trip
    s_ref = 812.5
    p = c.point(s_ref, 2.4, 0.0)
    s_back, lat_back, dist = c.world_to_station(p[0], p[1])
    check("world -> station round trip", abs(s_back - s_ref) <= 1.0 and abs(lat_back - 2.4) < 0.2,
          "station %.2f (err %.2f), lateral %.2f, dist %.3f" % (s_back, s_back - s_ref, lat_back, dist))

    print()
    if failures:
        print("SELF-TEST FAILED (%d)" % len(failures))
        for f in failures:
            print("  - " + f)
        return 1
    print("SELF-TEST PASSED")
    return 0


def check_shot_list(path: str) -> int:
    """Read SHOT_LIST.md and confirm every 'st. A–B' range is inside the corridor."""
    if not os.path.isfile(path):
        print("ERROR: %s not found" % path, file=sys.stderr)
        return 2
    text = open(path, encoding="utf-8").read()
    ranges = []
    for m in re.finditer(r"st\.\s*([0-9]+)\s*[–\-]\s*([0-9]+)", text):
        ranges.append((m.group(1), m.group(2)))
    if not ranges:
        print("ERROR: no station ranges found in %s" % path, file=sys.stderr)
        return 2
    c = RoadCorridor()
    bad = []
    for a, b in ranges:
        a_i, b_i = int(a), int(b)
        if b_i > c.end:
            bad.append("%d-%d beyond corridor end %.0f" % (a_i, b_i, c.end))
        if a_i > b_i:
            bad.append("%d-%d reversed" % (a_i, b_i))
    print("station ranges found in SHOT_LIST.md: %d" % len(ranges))
    for a, b in ranges:
        print("  st. %s-%s" % (a, b))
    if bad:
        print("SHOT-LIST CHECK FAILED")
        for x in bad:
            print("  - " + x)
        return 1
    print("SHOT-LIST CHECK PASSED (all ranges inside the %.0f m corridor)" % c.end)
    return 0


def main(argv: list | None = None) -> int:
    p = argparse.ArgumentParser(description="BLACKPINE CORRIDOR world helper")
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--check-shot-list", metavar="PATH")
    p.add_argument("--stations", nargs="*", type=float)
    p.add_argument("--json", action="store_true")
    p.add_argument("--now", action="store_true", help="print the geometry summary")
    args = p.parse_args(argv)

    if args.self_test:
        return self_test()
    if args.check_shot_list:
        return check_shot_list(args.check_shot_list)

    c = RoadCorridor()
    if args.now or not args.stations:
        print("corridor: %.0f m, portal at %.0f m, sample step %.2f m, %d samples"
              % (c.length(), PORTAL_STATION, c.step, len(c._s)))
        print("curvature profile:")
        for start, end, radius in CURVATURE_PROFILE:
            kind = "straight" if radius is None else ("left" if radius > 0 else "right")
            print("  %6.0f-%6.0f  %-8s %s" % (start, end, kind, "" if radius is None else "R=%.0f m" % abs(radius)))
    if args.stations:
        rows = []
        for s in args.stations:
            fr = c.frame(s)
            rows.append({"station": s, "origin": [round(v, 3) for v in fr["origin"]],
                         "heading_deg": round(fr["heading_deg"], 2)})
        if args.json:
            print(json.dumps(rows, indent=2))
        else:
            for r in rows:
                print("station %7.1f -> world (%8.3f, %8.3f, %6.3f) heading %6.2f deg"
                      % (r["station"], r["origin"][0], r["origin"][1], r["origin"][2], r["heading_deg"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
