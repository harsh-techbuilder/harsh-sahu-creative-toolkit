---
name: game-xr-asset-optimization
description: Prepare and optimize Blender assets for real-time games or XR in Unity or the selected engine, with LODs, materials, collisions, memory and performance verification.
---

# Game/XR asset production and performance

Establish target runtime (desktop, native standalone headset, streamed PC VR, web), engine and render pipeline, device profile, required refresh rate, expected visible geometry and scene scale. Treat editorial camera rendering and interactive headset rendering as distinct. A desktop test doesn't prove native-headset or actual headset performance.

## Optimize assets
- In Blender preserve high-detail source and create game-ready copies. Check consistent meter scale, origin/pivot, transforms, axes and normals before export. For static and rigged assets use topology appropriate to silhouette, animation and distance; bake detail from source to lower mesh where useful, rather than arbitrary decimation of deforming joints.
- Build LODs with progressively reduced silhouette/detail, test transitions at actual viewing distances, and avoid obvious pops on near eye-level objects. Reuse instanced vegetation/props where feasible; group or batch appropriate static geometry while preserving meaningful culling. Keep materials/submeshes reasonable; use atlases or shared materials when they improve draw calls without unacceptable UV density or memory.
- Use power-of-two texture sizes and suitable import compression based on actual target (including alpha/normal channels); choose mipmaps where helpful and measure residency. Treat transparencies/foliage, repeated lights/shadow maps, overdraw, reflections, post effects and particles as performance costs; use baked lighting/probes and selective real-time lighting where compatible with interaction. Test specularity/shadows and color consistency inside the engine.
- Separate visible render meshes from collision proxies. Use primitive/convex colliders for interactive moving objects where suitable; validate floor and wall contacts, grab pivots, physical scale, hand reach and animation action behavior. Keep collision complexity and physics update rates tied to interaction needs. Inspect imported animation root motion, avatar mappings, hierarchy, scale and bones when applicable.
- In Unity use established pipeline and XR/OpenXR interaction already present. Build isolated test scenes with representative density; profile CPU, GPU, memory, draw calls and frame timing on the actual target. Frame budget is 1000/refresh-rate ms (e.g. 72 Hz about 13.9 ms; 90 Hz about 11.1 ms). Preserve comfort: stable horizon, clear controls, avoid forced rapid rotation/acceleration and maintain target framerate; validate stereo rendering and interaction if device connected.

## Verify

Compare before/after measurements with representative scene traversal and lighting; test collision, LOD switches, object scale, material look and player interaction. Record device, resolution/quality, build, refresh target, frame timing variability, asset budgets and test conditions. If headset connectivity, tracking or APK deployment is missing, report editor/desktop-only results; no claims of headset-ready validation until an actual headset session. Preserve original models, editable optimized assets and tested import/export settings.