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

---

## 2026-12-01 (v1.1) — Lesson 07 First Google Flow (Veo 3.1) Real-World Test Post-Mortem

### Rule 5: Pretty Video Without Story, Human Stakes & Timecoded Beats = Screensaver Wallpaper
- **User real-world test verdict on v1.0 Veo 3.1 prompts**: *"生成的视频效果可以，但是完全没有完美的分镜和时间线，也没有故事可言。"*
- **Exact root causes**:
  1. **All exterior beauty shots, zero human stakes**: 3 exterior spaceship-near-black-hole clips with no crisis, no interior cockpit decision, no anchor object, and no causal action-reaction cuts read as a tech demo, not a film.
  2. **Violated Veo 3.1 I2V Motion-Only Law**: Wasted ~80% of prompt tokens re-describing static first-frame visuals and lazy adjectives (`majestic`, `monumental`, `cinematic`), leaving zero second-by-second physical events — causing Veo to merely shimmer the image for 8 seconds.
  3. **Wasted Veo 3.1's native dialogue/radio & SFX timing**: Omitted `Says:` (cockpit/radio voice) and time-pinned `SFX:` (`at 3.5s`, `at 7.2s`).
- **Adopted hard rules (baked into `SKILL.md` v1.1)**:
  1. Always define **Five Anchors** (Emotion, Visual Motif, Anchor Object, The Crack, Final Image) + include at least one intimate human/interior/reaction shot carrying the turning-point decision.
  2. Every clip MUST specify **2–3 explicit timecoded internal beats** (`0–3s → 3–6s → 6–8s`) with concrete physical consequences, plus a **causal cut trigger** bridging Clip N into Clip N+1.
  3. Every I2V prompt MUST follow the **Motion-Only Law** (start with `Maintain the exact ... from the first frame`, zero static re-description, zero banned adjectives) and provide a **Veo 3.1 Structured JSON Timeline** alternative.
