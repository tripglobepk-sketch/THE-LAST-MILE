# THE LAST MILE — QUALITY STANDARDS

| Field | Value |
|---|---|
| Version | 1.0 (Foundation, Mission 0) |
| Owner | Agent 1 (defines). Both agents enforce. |
| Applies to | Every asset, shot, render and the final film |
| Reference | `PROJECT_BIBLE.md` §4 (the AAA look), `TECHNICAL_SPECIFICATION.md` §12 (validators) |

**Core principle:** a shot is finished only when it has been **inspected**. A successful
render is not proof of quality. The final film is judged frame by frame by both agents.

---

## 1. Severity levels

| Level | Name | Rule | Action |
|---|---|---|---|
| S1 | Blocker | Missing texture, broken frame, floating object, wrong scale, continuity break, crash, missing frame | Shot is **rejected**. Must be fixed before any approval |
| S2 | Major | Visible repetition, fake-looking material, wrong shadow direction, bad deformation, physics break, harsh noise, distracting aliasing | Shot is **rejected** unless Agent 1 and Agent 2 both accept it with a written reason in `DECISIONS.md` |
| S3 | Minor | Small imperfection visible only on close inspection or on one frame | Fix if cheap (under 15 minutes of work); otherwise record as known limitation in the shot notes |
| S4 | Note | Style preference, possible polish | Not a defect; log as an idea for a later version |

Any S1 or S2 defect fails a quality gate (QG-A to QG-D, see `AGENT_PROTOCOL.md` §6).

---

## 2. Technical frame standards (checked by script and by eye)

| # | Standard | Pass condition | Level if failed |
|---|---|---|---|
| T-01 | Resolution and format | Every final frame is 1920×1080, 16-bit PNG, RGB, 24 fps timeline, no interlacing | S1 |
| T-02 | Frame completeness | All expected frames present, strictly sequential global numbers, no duplicates, no zero-byte files, no frames from another shot | S1 |
| T-03 | No broken frames | No black frames, no half-rendered frames, no NaN/white-noise frames, no frame that differs sharply from its neighbours outside a planned event | S1 |
| T-04 | Missing textures | No magenta/black-checker surfaces, no missing-file warnings in the build log, `validate_blend.py` reports all images packed or present | S1 |
| T-05 | Missing assets | No missing linked libraries, no missing geometry (empty collections where content is expected), no placeholder cubes or default materials | S1 |
| T-06 | Determinism | A re-render of the same frame matches within sampling noise (no random pops, no changed layout) | S2 |
| T-07 | Noise and aliasing | At 100% zoom the frame has no visible fireflies, no splotchy denoise smears, no crawling edges in motion. Sample count and denoiser tuned per shot | S3 (S2 if obvious at fit-to-screen) |
| T-08 | Render cost | Chunk render time within the plan (`TECHNICAL_SPECIFICATION.md` §7.1). Over-budget shots are simplified or re-planned before the final render | S2 (planning) |
| T-09 | File and cache hygiene | No cache or temp files in git, no secrets, no render PNGs in git, artifact sizes inside the quota | S1 |

---

## 3. Photorealistic materials

A material is photoreal when a viewer cannot tell how it was made. Minimum criteria:

| # | Standard | Pass condition (inspected on final frames or look-dev test) |
|---|---|---|
| M-01 | PBR logic | Reflectance, roughness and normal detail are physically plausible. No uniform plastic shine on cloth or stone. Wet surfaces show darker albedo, lower roughness and pooled reflections |
| M-02 | Texel density and scale | Texture detail matches real-world scale (asphalt grain, paint flakes, wood fibre, skin pores). No stretched, swimming or mirrored UVs on visible surfaces |
| M-03 | Variation | No flat, single-colour large surfaces. Wet/dry variation, dirt in cavities, edge wear, dust on lower body panels, water in road cracks |
| M-04 | Layering | Asphalt shows aggregate, cracks, patches, markings, wet film and puddle reflections. Glass shows tint, dirt edge, water beads and correct refraction/reflection of interior darkness |
| M-05 | Non-tiling | No visible repeating pattern on the road, terrain, forest floor or rock face at normal viewing distance. Break repeats with variation layers, decals or instance rotation/scale |
| M-06 | Hero close-ups | On S02 (car paint, glass, chrome, tires) and S08 (zombie skin, cloth, blood), the material holds at 100% zoom with no "game texture" softness |
| M-07 | Special materials | Black car paint: deep gloss with crisp reflections in focus, not grey. Windshield: clear glass with interior visible as darkness. Headlights: hot core with soft bloom, not a flat white disc |

---

## 4. Correct scale

| # | Standard | Reference values |
|---|---|---|
| S-01 | World scale | 1 Blender unit = 1 m. Everything in real-world size |
| S-02 | G-Wagon | 4.87 m long × 1.97 m body width (2.29 m over the mirrors) × 2.01 m high, wheelbase 2.91 m, tire diameter about 0.80 m. Measured on the imported model `VEH_GWAGON_01` (D-028). Tolerance ±2 cm |
| S-03 | Lane and car | Lane width 3.5 m. The car is about half a lane wide and has clear margin on both sides |
| S-04 | Wanderer | 1.75 m tall. Its head reaches about the middle of the G-Wagon's windshield; its waist about the bonnet height |
| S-05 | COLOSSUS | 16–18 m at the shoulder. Standing beside the road it is 4–5 times the height of the G-Wagon; it is clearly taller than 30 m trees when upright |
| S-06 | Trees | 25–40 m tall, trunks 0.5–1.2 m across. A falling trunk covers the road and then some |
| S-07 | Road furniture | Guardrail beam height about 0.75 m; bus shelter 2.6 m high; power poles 10 m; tunnel opening about 11 m × 6 m |
| S-08 | Debris | Rubble pieces 0.1–1.2 m; rockfall boulders 0.3–2.5 m. They are never bigger than the thing they broke from, and not larger than the car unless scripted |
| S-09 | Frame reference | In every shot, at least two of the above give the viewer a known scale (car, lane, trees, zombie) |

---

## 5. Detailed geometry

| # | Standard | Pass condition |
|---|---|---|
| G-01 | Silhouette | Every hero object reads correctly as a black silhouette (car, monster, zombie, trees, tunnel) |
| G-02 | Vehicle detail | Panel gaps, wheel arches, mirrors, door handles, roof rails, window trim, grille slats, spare wheel cover, exhaust, license plate area. No flat card windows |
| G-03 | Monster detail | Layered anatomy: hide folds, bark plates, moss/lichen growth, wet specular edges, deep-set eyes with lids, teeth/gums in close shots, claws as individual forms. Silhouette spines and branch ridges read against fog |
| G-04 | Zombie detail | Realistic proportions, hands with fingers, face with eye sockets, teeth in the open-mouth beat, torn cloth edges with thickness, wet hair strands/clumps, skin mottling |
| G-05 | Environment detail | Road edges are broken up (gravel, dirt, grass tufts, cracked edge). Forest has undergrowth, not just tree trunks on a flat plane. Tunnel frame has expansion joints, stains, reflectors |
| G-06 | Destruction interior | Broken trees show pale splintered wood and a hinged stump. Broken road shows slab thickness, aggregate, dark depth and soil. Broken rock shows fresh interior faces |
| G-07 | No low-detail hero | Any object that fills more than 20% of the frame for more than 1 s must hold at 100% zoom |

---

## 6. Convincing character deformation

| # | Standard | Pass condition |
|---|---|---|
| C-01 | No skin-crushing | In every animated frame, shoulders, elbows, knees, hips and neck keep believable volume. No collapsed joints, no candy-wrapper twist, no spikes |
| C-02 | Weight and contact | Feet and knuckles do not slide on the ground or sink through it. Contact frames match dust, shadow and sound |
| C-03 | Zombie close-up | In S07 and S08 (including slow motion), the mouth opens without tearing the cheeks, the neck turns without a crease, the arms shield without intersecting the head |
| C-04 | Impact deformation | At S08 contact, the body compresses plausibly (torso, not the face). No limb passes through the bonnet or windshield glass |
| C-05 | Monster locomotion | Knuckle-run has clear anticipation, weight transfer, spine/hip counter-rotation and secondary motion in the fringe. It feels heavy, never floaty |
| C-06 | Restraint | No exaggerated cartoon motion. Monster and zombie move like living mass under gravity |

---

## 7. Realistic vehicle physics

| # | Standard | Pass condition |
|---|---|---|
| V-01 | Tire contact | All four wheels touch the road (except during the S10 jump). No visible floating, no sinking. Tire contact patches throw spray |
| V-02 | Wheel rotation | Wheel spin matches travel distance (no sliding unless the script calls for a slip). Front wheels steer visually |
| V-03 | Suspension | Visible but controlled travel on debris and dips; body pitch under braking/acceleration; body roll in the S05 swerve with a readable recovery |
| V-04 | Weight | The car feels like 2.5 t: it does not flick or float. Lateral moves are smooth arcs, not sideways slides without yaw |
| V-05 | Jump (S10) | A clear take-off from the tilted slab, a ballistic arc (no hovering), wheels spinning in the air, nose attitude change, hard landing with suspension compression and a spray burst |
| V-06 | Damage continuity | Damage starts at S08 and never repairs itself: dented bonnet edge, cracked windshield, blood, then dirt/spray build-up |
| V-07 | Lights | Headlights and tail lights are always on, always motivated, never flicker (except planned effects). Light beams move with the car and light the fog, road, debris and monster correctly |
| V-08 | No impossible interpenetration | Car never passes through a tree, slab, guardrail or zombie without the scripted interaction |

---

## 8. Accurate lighting and shadows

| # | Standard | Pass condition |
|---|---|---|
| L-01 | Motivation | Every light has a visible or implied source in the world (headlights, sodium lamp, arc, dawn sky, tunnel work light, eye glow). No unexplained studio light on the hero |
| L-02 | Direction and consistency | Shadow direction, softness and colour agree across all objects in the frame and with the key light's position |
| L-03 | Contact shadows | Every object that touches the ground casts a convincing contact shadow/occlusion. No object looks pasted on the background |
| L-04 | Exposure and contrast | Night frames are low-key but readable: the car, the monster's form and the zombie are legible at fit-to-screen without lifting the blacks to grey. Highlights roll off, never clip into flat white except planned flares |
| L-05 | Light interaction | Headlight cones are visible in fog and rain; wet road shows stretched reflections; blood and glass catch highlights; the sodium lamp and the arc change the colour of nearby surfaces |
| L-06 | Colour script | Each shot matches the colour script in `PROJECT_BIBLE.md` §8.2. Shots cut together must not jump in white balance or exposure unless motivated by a new light source |
| L-07 | Bounce | Ambient occlusion and bounce light give shape in shadow. The monster's underside is not pure black when fog and road bounce are present |

---

## 9. Volumetric atmosphere

| # | Standard | Pass condition |
|---|---|---|
| A-01 | Fog depth | Fog gives visible depth layers (foreground haze, mid-ground veils, deep background glow). The forest fades with distance, not into flat black |
| A-02 | Beams and glow | Headlight beams, sodium lamp halo and arc flash scatter visibly in the wet air. Glow is soft and localized, not a full-screen wash |
| A-03 | Motion | Smoke, dust and spray move with the action (tire spray behind the car, impact dust thrown outward, dust settling after the rockfall). Volumes do not pop between frames or show noise "boiling" |
| A-04 | Rain | Rain streaks are directional, lit only near light sources, and denser in beams. No rain inside the car, no rain through the tunnel portal into sealed areas |
| A-05 | Camera interaction | Fog and dust do not make the hero unreadable at the moments that matter (impact, jump, zombie face). The camera sits in air, not in a solid fog block |
| A-06 | Cost | Volumetrics stay inside the render budget. No heavy VDBs without a measured decision |

---

## 10. Cinematic camera and composition

| # | Standard | Pass condition |
|---|---|---|
| K-01 | Shot purpose | The narrative purpose in `SHOT_LIST.md` is readable in the first 2 s of the shot |
| K-02 | Composition | Clear subject, foreground/mid-ground/background layering, no dead centre unless deliberate, no distracting tangencies (a tree growing out of the monster's head, a light pole through the car) |
| K-03 | Movement | Camera moves are smooth, eased and motivated. No unexplained zooms, no random drift, no shake without an event. Handheld/tracking shake reads as camera inertia, not as a broken rig |
| K-04 | Focus | Subject is sharp at the moment of attention; focus pulls are motivated and not visible as a "hunt". Bokeh looks optical (round aperture highlights), not smeared |
| K-05 | Continuity | Screen direction, road side, damage state, wipers, rain and light state follow `PROJECT_BIBLE.md` §12 across cuts. The 180-degree line and the 30-degree rule are respected |
| K-06 | Motion blur | Debris, wheels and water carry believable motion blur; the hero and key contact frames stay sharp enough to read |
| K-07 | Scale cues | Each wide shot includes a known-size element (car, zombie, lane, tree) so the monster never shrinks or grows between cuts |
| K-08 | Title card (S12) | The title is legible, centred, balanced, with clean kerning; it holds long enough to read twice; the fade to black is smooth |

---

## 11. Realistic destruction

| # | Standard | Pass condition |
|---|---|---|
| D-01 | Break physics | Objects break where they are hit, at a believable force and hinge point. Trees snap at the impact height, bend before break, and fall under gravity |
| D-02 | Interior | Broken wood shows splintered, pale fibres and a hinged stump. Broken asphalt shows slab thickness and layers. Broken rock shows fresh faces |
| D-03 | Debris behaviour | Debris has mass: it arcs, bounces, tumbles and settles. No pieces frozen mid-air, no pieces that disappear, no pieces that pass through the road, car or each other visibly |
| D-04 | Timing | Debris follows the cause with a plausible delay (impact → crack → lift → fall). The camera shake and sound line up with the physical event |
| D-05 | Scale and count | Each destruction beat is readable: one or two hero pieces, a handful of medium pieces, many small particles. Not a uniform soup of identical chunks |
| D-06 | Peak moments | S04 tree fall, S06 roadside sweep, S08 impact, S10 road rupture and jump, S11 rockfall each get a dedicated frame-by-frame inspection at 100% |
| D-07 | Aftermath | Set dressing changes after destruction: fallen trunk stays across the road behind the car, guardrail stays broken, rubble stays in the crater, the portal stays sealed |
| D-08 | No gore comedy | Blood is a fine mist and dark wet marks. No exaggerated chunks, no red paint colour, no lingering comedic dismemberment |

---

## 12. Visual acceptance criteria (defect list for any frame)

Inspect frames at 100% zoom and at fit-to-screen. Reject any frame with:

1. **Missing textures** — magenta, black checker, flat default grey, stretched UV.
2. **Missing or broken geometry** — holes, missing wheel, vanished tree, faces through the car, limbs through the body.
3. **Floating objects** — debris, car, zombie, monster feet or road furniture not touching their support, or casting no contact shadow.
4. **Visible repetition** — cloned trees in a row with identical rotation/scale, tiled texture pattern, identical rubble pieces, repeated cloud/mist shapes.
5. **Broken frames** — black/partial frames, extreme noise, sudden exposure or colour jump, dropped frame, wrong camera, wrong shot.
6. **Wrong light** — shadow in the wrong direction, lit object with no light source, headlights not lighting the road, sodium lamp colour on a night-blue surface.
7. **Unreadable hero** — car, monster or zombie lost in darkness, haze or blur at their key story beats.
8. **Deformation failure** — collapsed joints, twisted wrists, candy-wrapper shoulders, face tearing, limbs intersecting.
9. **Physics failure** — hovering car, wheels not touching the road, sliding tires without scripted reason, hovering debris, a body that does not react to being hit by 2.5 t of SUV.
10. **Continuity error** — clean car after S08, wipers off in S09, wrong road side, wrong lane, rain stopping without reason, monster appearing on the wrong side.
11. **Compression/encode artefacts** — banding in dark fog, macroblocking in rain/smoke, audio clicks.

---

## 13. Final inspection procedure (QG-D)

The film is not approved on a render log. Before release:

1. **Automated gate:** `check_frames.py` and `quality_gate.py` pass; frame count = 2016;
   ffprobe matches 1920×1080 / 24 fps / 84.0 s; all manifests and checksums pass.
2. **Contact sheets:** one contact sheet per shot (every 8th frame + key event frames). Both
   agents review all 12 sheets.
3. **Full-frame review:** every shot is reviewed at 100% on at least 3 frames: the first
   frame, the key event frame, and the last frame. The five destruction beats (D-06) are
   reviewed frame by frame around the event.
4. **Full playback:** the assembled film is watched end to end at least twice: once for
   story and continuity, once with sound for mix and sync. Any note is logged with shot ID
   and timecode.
5. **Defect log:** one list of defects with severity (S1–S4), shot, frame and owner. S1 and
   S2 must be zero before release. S3 items are listed in the release notes as known
   limitations.
6. **Sign-off:** Agent 1 writes `QG-D: A1 PASS` and Agent 2 writes `QG-D: A2 PASS` in
   `PRODUCTION_STATE.md`, each with the date and the film version.
7. **Release:** tag and Release with the MP4, ffprobe report, poster/contact sheet,
   `assembly_manifest.json`, credits and release notes.

**A film with any open S1 or S2 defect is not released.**

---

## 14. Quality gate quick checklists

**Asset (QG-B), per hero asset**
- [ ] Real-world scale verified against §4
- [ ] Silhouette reads at fit-to-screen
- [ ] Hero material holds at 100% zoom
- [ ] Rig deforms with no S1/S2 defect (test poses rendered)
- [ ] All texture paths resolve; no missing files; validator passes
- [ ] License recorded and credit text written
- [ ] Turns 360° without a visible seam, hole or wrong normal

**Shot (QG-C), per shot**
- [ ] All S1/S2 items from §12 are absent on first, key and last frames
- [ ] 3-frame strip + key-event frames reviewed by both agents
- [ ] Frame checks pass (count, resolution, not black)
- [ ] Continuity anchors (damage, rain, lights, side) match neighbours
- [ ] Render time is within plan
- [ ] Known limitations written in the shot notes

**Film (QG-D):** use the 7 steps in §13.

---

*End of Quality Standards v1.0. When in doubt, reject and fix: a late good frame beats an
early bad release.*
