# 5-Minute Blender 3D Previs Layout Playbook

Consult when **Phase 1** selects **3D Previs Layout Mode**.

## When Blender Earns Its Keep (and When to Skip It)

**Use Blender 3D Previs ONLY when a shot needs:**
1. **Strict multi-angle 3D consistency** — same complex vehicle, architecture, or prop seen from 3+ radically different camera angles without AI morphing limbs/wings/engines.
2. **Complex 3D camera trajectories** — orbiting 180°, diving under wings, flying through gaps, Dutch rolls, or crane pulls where text prompts drift.
3. **Multi-subject occlusion & exact scale** — fleets, crowds, interior blocking where foreground/midground/background overlap must obey real perspective.

**Skip Blender entirely** for single-angle expressive portraits, landscapes, or simple slow pans — Pure-AI Mode is faster and unlocks higher concept originality.

## The 5-Minute Whitebox Rule

When Blender is used as a previs viewfinder for AI image/video models:
- **Geometry budget**: Primitive silhouettes only (boxes, cylinders, spheres, rough imported `.glb` proxies — 5 to 30 objects total, **never** 400 hand-coded bolts).
- **Material budget**: Flat neutral clay + 2–3 solid color-coded IDs (e.g., dark grey hull, bright orange light source, cyan exhaust cone) so AI clearly reads light direction and semantic zones.
- **Render budget**: Fast OpenGL/Workbench viewport render or `EEVEE` / `6-sample Cycles` (`1280×720` or `1920×1080`, `< 2 seconds/frame`). Never burn hours tuning final Cycles lookdev or denoising!

## Two Output Modes Feeding Downstream AI

### Mode A: 3D Framing Stills (`refs_3d/ref_XX.png`) → Anchor-Locked Keyframes
- Best for **Google Flow (Veo 3.1 Frames-to-Video)**, **Nano Banana / Gemini Image**, and **Kling I2V**.
- Render 1 key still per shot (plus an end still if start+end frame interpolation is planned).
- Feed `ref_01.png` into the image generator to create the Hero Styleframe (`kf_01.png`).
- Feed **BOTH** `kf_01.png` (visual identity) + `ref_02.png` (camera/pose) to generate `kf_02.png`, and repeat for every shot.

### Mode B: 3D Layout Video (`refs_3d/layout_shot_XX.mp4`) → Video-Guided Motion Generation
- Best for **Seedance 2.5 video-reference**, **MiniMax H3 Max**, **Runway Gen-4 / Act / Depth**, or **ComfyUI Depth/Canny ControlNet**.
- Animate the whitebox proxies + camera trajectory at `24 fps` for `5–8 s` with smooth Bezier inertia (avoid robotic linear motion).
- Export a crisp flat-shaded or depth-pass MP4 (`layout_shot_XX.mp4`) alongside the approved `kf_01.png` style keyframe.
- The video model inherits **100% of the physical 3D camera trajectory, timing, and perspective** while inventing cinema-grade surfaces, volumetric fire/smoke, and lighting from `kf_01.png`!
