---
name: blender-production-toolkit
description: Build and refine Blender scenes, environment art, UVs, PBR materials, hard-surface assets, garments or cinematic camera rigs using installed production add-ons where appropriate.
---

# Blender production workflow

Use the actual scene and user references as source of truth. Confirm machine and Blender version, preserve the current master and a backup. On low-memory GPUs, use compact scenes, Eevee previews, linked instances and sensible texture sizes. Render only as requested. Do not assume capabilities from a different computer.

## Route to the correct tool

- **Easy Tree**: geometry-node trees for landscapes; test a few variations first, avoid repeated identical silhouettes, instance rather than duplicate high-poly trees, balance leaf scale and seasonal colors. Recheck presets and foliage controls after upgrades.
- **AutoCam Free**: build camera paths and editable rigs; use controlled orbit, push/pull, tracking and reveal angles; avoid incoherent subjects or excessive wide-angle motion, and bake to native keys for portable renders when appropriate. Test camera clipping, compositional focus, speed ramps and face visibility.
- **Relay**: non-destructive hard-surface modeling; use modifier stacks, checks on topology and scale, duplicate before destructive geometry edits.
- **Select Pro**: context-aware selections; verify topology selections before edit, bevel or delete.
- **UVen**: GPU packing/baking; use a test atlas and verify texel density, seams, margins and PBR channel orientation.
- **Material Maker**: procedural PBR maps; author base color, roughness, normal and height maps at 1K/2K initially, then upscale only after look approval. In Blender use non-color data for data maps; pack textures and check real-world scale.
- **AC9 Cloth Sim**: verify the current host compatibility, runtime and alpha stability. Work on a copy; create simple patterns, proper seams, avatar collision proxy and try a small solver test before high-resolution garments. Save a baked/exported garment and keep a backup; inspect direction, drape, contact and intersections.
- Use Rigify/MPFB for humanoid base rigs and Blender Retarget for motion as appropriate. Avoid generating replacements instead of using authorized reference assets when the user requests authored work.
- **WildGrass Free**: grow vegetation or moss on test meshes and use growth animation when appropriate. Use sparse instances and inspect contact, scale, shadows, wind and render memory. Check the actual installed version and test before heavy scenery.
- **GNM Head**: distinguish the parametric synthetic head shape workflow from photo-identity fitting. Use the official documentation and verified local CPU/GPU workflows; don't misrepresent or transmit private references. For portrait prediction, independently verify model and dependency compatibility.
- **Optional tool integrations**: verify the actual installed version and connection of Blender MCP, Blender Bridge, and asset libraries. Do not claim that mere add-on registration proves the live client/server connection or actual scene editing. Only use third-party accounts or online services as authorized.

## Verify

After edits, inspect representative viewport/render shots, normals, UVs, lighting, animation continuity and textures. Preserve native cameras, geometry, scene scale, and original project hierarchy. Pack external dependencies before server ZIP delivery. Report install vs tested vs not tested separately. Check official source and licensing for every third-party extension before using it, especially for commercial work. For new Blender versions, keep a working side-by-side installation and test copies of old projects before saving them in the newer format.