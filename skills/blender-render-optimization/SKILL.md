---
name: blender-render-optimization
description: Optimize Blender Eevee or Cycles renders for measured speed, image quality, GPU memory and stability; diagnose slow or failed renders and portable render packages.
---

# Optimize Blender rendering without changing the approved scene

Determine current device, Blender build, engine, CPU/GPU, free memory and storage, output resolution/frame range, external caches and existing render settings. For a low-memory GPU, avoid workstation-only assumptions. Preserve older scene versions and duplicate before changes. Don't alter an active unsaved or rendering project.

## Measure and choose
- Record baseline render seconds per representative frame and memory/VRAM when available. A static empty frame is not representative of a heavy scene; choose a geometry-heavy and effects-heavy frame, plus final look checks. In animations, use temporally spaced frames to spot flicker and simulation problems.
- Eevee for efficient stylized/real-time scenes: adjust samples after preview, shadows/light sizes, reflections/probes, volumetric density/resolution, geometry complexity and texture allocations. Prefer instancing/LODs and shared materials; budget camera-visible assets and keep off-camera casters/reflections when needed. Test reflections, shadows and fog on actual camera frames. Verify settings against the installed version rather than writing legacy Blender property names blindly.
- Cycles when physically accurate lighting or secondary bounces materially improve the result: test GPU device and actual scene memory, choose adaptive samples/noise threshold and denoising, selectively limit costly light paths (especially transmission/volume), simplify or bake procedural detail when practical. CPU fallback may be more stable on insufficient VRAM; measure, don't assume GPU always wins. Check skin/transparency and dark/shadowed regions after denoise.
- Profile expensive assets: high subdivision levels, repeated unique geometry, dense leaves/particles, high-resolution images, excessive hair, motion blur, shadows and sim caches. Replace with visually appropriate proxies/instances or bake. Maintain user-requested final resolution and camera/lighting style unless approved otherwise; lower preview resolution separate from production settings.
- For long animation prefer numbered image sequence and a final video assembly when reliable resume is useful. Bake time-dependent simulation/cache before render when needed and test early/late frames with actual camera, audio and animated materials. Maintain correct frame start/end and FPS. Render outputs to a named location, not over an approved deliverable. For portable package preserve linked assets, fonts, HDRI, audio and caches; use relative paths, verify packed dependencies and document engine/build.

## Verify

Repeat baseline frames after adjustments, compare visual defects and timings, estimate total from representative per-frame range (not a guaranteed ETA). Avoid claiming a speedup without measured data. For completed render, count expected frames, identify missing/corrupt frames, verify FPS/resolution/audio duration, and inspect playback including water/particle behavior. When user asks only optimization, do not launch full render until requested. Preserve source project and backup.