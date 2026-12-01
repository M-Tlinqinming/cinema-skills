# Director's Changelog (Living Production Rules)

Append distilled, checkable lessons here after every real film review and push to GitHub so this skill compounds in quality.

---

## 2026-12-01 — Lesson 06 & 07 (`HORIZON-06` Black Hole Edge)

### Rule 1: Never Hand-Code Hero Aesthetics in Python `bmesh`
- **What went wrong**: Building a 419-part spacecraft from procedural `bevel_box` primitives + 3D extruded text + procedural concentric-ring black hole looked like a plastic toy & wooden record even after 5 blind critiques and 3 hours of Cycles GPU rendering.
- **Adopted rule**: Use Blender strictly as a **5-minute whitebox previs viewfinder** (camera trajectories, multi-angle consistency, occlusion) — delegate final surface realism, volumetric fire/smoke, and lighting to **anchor-locked AI keyframes + video models** (or real 4K artist-sculpted PBR assets for pure-3D projects).

### Rule 2: Never Hand-Synthesize Cinema Soundtracks in `numpy`
- **What went wrong**: Pure `numpy` sine/noise synthesis sounded like a retro video-game demo and undercut emotional gravity.
- **Adopted rule**: Always direct **native cinema audio** inside Veo 3.1 / video-model prompts and/or layer real physical SFX libraries + AI orchestral score (Google Lyria 3 / real stems). Local code only handles timing, crossfades, and EBU R128 loudness normalization.

### Rule 3: Kill PPT Cutting — Hold Long Breathing Shots
- **What went wrong**: Cramming 13 camera cuts into 28.8 seconds (`~2.2 s/shot`) felt like a mechanical model turntable slideshow instead of a film.
- **Adopted rule**: A `24–30 s` short film gets **`3–5` deliberate long shots (`6–9 s` each)** with strong scale contrast and optical depth of field.

### Rule 4: Dual-Reference Anchor Chain Locks Multi-Angle Consistency
- **What worked brilliantly (Lesson 07)**: Generating `kf_01_establish.png` from `ref_01.png` first, then feeding **BOTH** `kf_01.png` (visual bible) + `ref_02/03.png` (exact 3D Blender camera angle) produced 4 radically different camera angles with 100% identical weathered spacecraft geometry, V-tails, nozzles, and volumetric Gargantua black hole — transforming raw 3D blockouts into IMAX 70mm movie stills in under 3 minutes.
- **Caveat noted on wide finale shots**: When anchoring a distant tiny-subject finale (`ref_03_end.png`) to a close-up hero ship (`kf_01.png`), image models bias the ship slightly larger (`~28%` vs `12%` width). Keep the 3D end-frame silhouette explicit and review 2 variants if exact micro-scale is critical.
