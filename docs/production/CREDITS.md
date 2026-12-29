# THE LAST MILE — PRODUCTION CREDITS

| Field | Value |
|---|---|
| Owner | Agent 1 — Creative Director |
| Version | 1.0 (draft, 2026-12-29) — **not for release yet** |
| Rule | Every third-party asset used in the film gets a line here **before** the first downloaded file enters the project. Format: asset ID · work title · author · source URL · licence · changes made |

This file is the credit block the film must ship with. It grows as assets enter
production. The final end credits are built from section 1 and 2 at M8.

---

## 1. Third-party works (must be credited on screen or in the end credits)

### 1.1 Vehicle model — `VEH_GWAGON_01` (hero car)

- **Work:** "Gelandewagen G-Class" (v57 assembled model), Thingiverse thing 4807995
- **Author:** Anatoliy Larsen (Thingiverse user **Vorobej72**)
- **Source:** https://www.thingiverse.com/thing:4807995
  · download used: https://archive.org/download/thingiverse-4807995/_4807995.zip
  (archive.org item `thingiverse-4807995`), file `files/Gelandewagen_G-Class_v57.stl`,
  sha256 `bcc4c3469cd754134ada0ec85296c907dd9dc17d118eab595120ddef9a6b9f0e`
- **Licence:** archive.org item record states **CC-BY 4.0**
  (https://creativecommons.org/licenses/by/4.0/). The author's own `LICENSE.txt`
  in the zip states **"cc-sa"**. **Conflict recorded — D-029. The human owner confirms
  the licence before any public release.**
- **Changes:** rotated 180° and scaled to 4.87 m length; faces reassigned to
  project materials (gloss black paint, dark glass, rubber, rim, headlight LED,
  tail light); wheels split off for rotation; two small emissive headlight lens
  discs added in front of the lamp bowls.
- **Credit line (draft):**
  `G-Class vehicle model "Gelandewagen G-Class" by Anatoliy Larsen (Vorobej72), Thingiverse thing:4807995, CC BY 4.0 (licence to be confirmed) — modified (scale, materials, wheels, lights).`

### 1.2 Road surface texture — `TEX_ASPHALT_02`

- **Work:** "Asphalt 02" (2K JPG PBR set: diffuse, normal GL, roughness, AO, displacement)
- **Author:** Poly Haven (polyhaven.com)
- **Source:** https://polyhaven.com/a/asphalt_02
- **Licence:** CC0 1.0 (public domain dedication) — no credit required; given as courtesy
- **Changes:** loaded in the wet-asphalt shader with a procedural puddle mask
  (`blender/environment/corridor_kit/corridor_base.py`).

### 1.3 Tools (credit as courtesy, not a licence requirement)

- **Blender 4.2 LTS** (© Blender Foundation, GPL) — 3D production
- **Cycles** — render engine
- **FFmpeg** — assembly and encoding (planned)

---

## 2. Original work (project-owned, no third-party credit needed)

- Story, screenplay beats, storyboard, shot list: Agent 1 (Creative Director), 2026-12-29
- `VEH_GWAGON_BLOCKOUT_01` — scripted G-Class blockout (`blender/vehicle/gwagon/gwagon_blockout.py`)
- `CHAR_COLOSSUS_01` — design, blockout, hide/bark/moss materials (`blender/characters/colossus/colossus_blockout.py`)
- Corridor look-dev kit — procedural conifers, forest, rain, fog, wet asphalt shader, reflector post (`blender/environment/corridor_kit/`)
- S02 look-dev scene (`blender/shots/S02_THE_BLACK_WAGON/lookdev_s02.py`)

---

## 3. Pending items (to fill before release)

| Asset | What is needed |
|---|---|
| `CHAR_WANDERER_01` | Grab3D zombie GLB credit (author, URL, licence) — D-030 |
| `CHAR_COLOSSUS_01` | Original — no credit |
| Environment models (firs, rocks, signs) | Poly Haven CC0 credits if used |
| HDRIs / skies | Poly Haven CC0 credits if used |
| Audio (SFX, ambience, music) | OpenGameArt CC0 pack credits — D-026 |
| Fonts for the title | Licence and credit |

*End of credits draft.*
