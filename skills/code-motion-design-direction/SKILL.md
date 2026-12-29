---
name: code-motion-design-direction
description: Art-direct original code-based 2D/3D motion graphics, product films, typography, explainer transitions and animation in Three.js, Canvas, SVG or a chosen code renderer; plan shots and verify rendered visual quality.
---

# Code motion design direction

Use when the result should look intentionally designed rather than like a default procedural demo. Follow the requested renderer and production pipeline; this skill defines art direction and timed visual design, not a substitute engine. Use existing licensed tools in their intended scope and do not copy protected creator skill files or video assets.

## Design before implementation

Define the message, viewer, format, duration and a single visual metaphor that makes the concept tangible. Choose a deliberate design language (for example editorial type, tactile product, schematic technical, soft abstract, or cinematic environment), then constrain palette, typography, shape family, whitespace, camera and lighting to support it. Don't mix presets because they are available. Keep the main subject or information unmistakable at phone size.

- Develop a rough storyboard with timecoded beats: what the viewer sees, where attention should go, and what changes. Add keyframes, anchor positions, focal lengths and screen-space type hierarchy as needed. Each beat must reveal, connect or resolve something. Give it breathing room; avoid default bouncing boxes, excessive fly-ins, rotating icon grids or gratuitous particle effects.
- Build one convincing style frame at intended resolution/aspect first. Specify type family and sizes, safe margins, contrast, visual weight, foreground/background depth and alignment. For a 3D shot, choose physically plausible material/light response or intentional stylization; check silhouette and color separation before adding blur, bloom or fog. A cover frame should work without animation.
- In Three.js, Canvas, SVG or the selected renderer, separate authored scene data, temporal logic and rendering. Use a deterministic timeline based on seconds or frame index at fixed FPS, not elapsed wall time or inconsistent frame deltas. Seed procedural variation, preload fonts/assets and use stable dimensions. For simulations, choose reproducible stepping or bake the state. Render exact start and end frame boundaries.
- Use motion to establish relationships: objects have inertia, readable arcs, purposeful acceleration/deceleration, anticipation or settling where appropriate. Select easing per motion (linear for uniform travel, natural easing for starts/stops, restrained overshoot for a justified elastic response), stagger secondary elements, and hold important words or images long enough to read. Avoid easing every property the same way. Preserve readable cuts and consistent screen direction.
- If music or sound is required, follow the approved audio workflow and material. Synchronize selected visual events to actual audible cues, rather than changing frame rates or adding effects indiscriminately. Don't retrieve or recreate protected musical material not provided by the user.

## Render and review

Render a representative contact sheet from opening, transition, important intermediate pose and ending frames. Inspect glyphs, clipping, contrast, optical balance, continuity, intended motion, animation seam if looping and absence of unexpected black frames. Review encoded video at normal speed; check duration and actual FPS, export dimensions, font loading, colors and audio synchronization if applicable. Iterate from visible defects, not from a claim that a generated animation is complete. Keep editable code, assets and preview separate from the approved master; don't overwrite original project or publish without authorization.

Public inspiration: https://www.instagram.com/p/DhLZjK6vt5e/ discusses better art direction for coded motion. This is an independent original workflow, not the creator's advertised gated skill; do not claim it was acquired or copy its contents.