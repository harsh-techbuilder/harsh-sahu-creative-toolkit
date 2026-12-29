# Reproducible setup checklist

This guide is a recipe, not an unattended installer. It does not require external accounts, remote compute, paid tools, or every tool in the manifest.

## 1. Blender baseline

1. Pick the stable Blender release and platform at https://www.blender.org/download/; read its requirements. Use the latest stable build you need, not a daily build. Keep an existing working version and project backups.
2. On Windows the official ZIP is convenient for a side-by-side portable test installation. Verify package integrity against the publisher's released checksum before extraction when available. Do not copy machine-specific preferences or credentials into the new setup.
3. Start with a clean sample scene. Check the renderer and GPU. On low-memory GPUs (for example 4 GB VRAM), start with Eevee and small assets, shared/instanced geometry and modest texture sizes. Measure before committing to heavier effects. A different device may require different settings.
4. For each add-on, obtain official package from the manifest and follow its documentation; Blender extension and legacy add-on installation methods differ. Check version compatibility, license and publisher before enabling. Preserve a prior working package or configuration, and disable unnecessary add-ons.
5. Verify the add-on after restart; test one tiny sample, save on a separate project, then test its actual operation before production. Registration without errors is not a functional test.

## 2. Pick tools by job

| Need | Useful starting point | Functional acceptance test |
|---|---|---|
| Vegetation | Easy Tree, Sapling Tree Gen, WildGrass Free | Generate one small tree/meadow/moss object; inspect editability and animation |
| Camera paths | AutoCam Free | Create a path, camera and native animation; play and render 3 frames |
| Hard-surface editing | Relay, Select Pro, LoopTools, Extra Mesh Objects | Model a simple prop, inspect meshes and selections |
| UV and PBR | UVen, Node Wrangler, Material Maker | Pack/unwrap and bake one map; inspect seams and orientation, export to Blender |
| Garments | AC9 Cloth Sim | Create a small collision proxy and basic garment; test solver and inspect drape |
| Characters | Rigify, MPFB, Blender Retarget | Create a rig, move joints, fit a short clip; review contacts/deformation |
| 2D/Toon | Grease Pencil, Blender native shaders, optional Comic Shader | Build a native test shot with clean silhouettes and compare frame consistency |
| Assets | BlenderKit, Poliigon | Download only an authorized asset, confirm license and texture portability |
| Local AI connection | Blender MCP or Blender Bridge | Verify expected local connection in a disposable scene; test an action |
| Parametric head | GNM Head | Use upstream CPU shape example and export a synthetic neutral mesh; photo fitting requires separate verification |
| Photo-based digital double | KeenTools FaceBuilder (optional trial/subscription) | Install a compatible Blender Pack and matching Core after accepting the provider terms; create a neutral head in a disposable scene, then separately test fitting authorized photos and texture reconstruction |
| Documentation/timelapse | Cap, AppFlowy | Record a short non-private sample and inspect playback; create a sample task board |
| Code motion graphics | HyperFrames and FFmpeg | Render a silent original vertical shot, verify frame count and check opening, middle and closing frames |
| Captions | whisper.cpp (small CPU model), FFmpeg | Transcribe synthetic speech locally, verify transcript and subtitle timing before use |
| Environment materials | Poly Haven | Select official CC0 HDRIs, PBR materials and models; validate dependencies and GPU memory |

## 3. External tools and AI models

The manifest also records optional or deferred models, links and companion workflows. Use the provider's official documentation to assess OS, GPU, memory, runtime, and output licensing. A 4 GB consumer GPU is a poor starting point for recent high-VRAM video/mesh-generation models; avoid installing multi-gigabyte models blindly. Check runtime and mesh export with official public demo inputs before using private inputs. A browser demo's output is not automatically a commercial asset.

For optional KeenTools FaceBuilder, the [2026.4 release](https://keentools.io/news/2026-4) officially supports Blender 5.3. Obtain the matching Blender Pack and Core from the [official download page](https://keentools.io/download/facebuilder-for-blender) and read the [EULA](https://link.keentools.io/eula). The provider's 15-day trial starts on first launch with the plug-in installed; do not install it before deciding to start the trial. A scoped test verified Core 2026.4.0 and creation of a neutral mesh (18,024 vertices, 17,978 polygons). It does not establish accuracy of photo fitting, textures or animation. No proprietary package, Core, trial files or test mesh are redistributed here.

For a licensed asset library or creator-released file, obtain it directly through the legitimate vendor account. Never mirror a gated ZIP, paid asset, model weight or copyrighted recording into this toolkit. For AI integration, retain local-only access if possible; don't make a server publicly accessible as part of routine setup.

## 4. Production checks

- Maintain original source and rolling backup; update only working copies.
- Before a server render, verify textures, fonts, linked files, caches, project FPS, camera timeline and required Blender build.
- Test the first/middle/last frames and playback before final render.
- In game/XR, verify imported scale, collisions, deformation, materials and measured frame timing; distinguish editor/PC testing from actual device testing.
- For audio, use authorized material and preserve source tracks; do not distribute copyrighted assets through the repo.
- For paid features, check current license and price; the setup guide never authorizes a purchase or subscription.

Optional skill invocation: `$blender-production-toolkit`, `$realistic-character-production`, `$facial-animation-and-lip-sync`, `$blender-render-optimization`. Choose the most relevant skills; not all are needed per project.
### Poliigon library recovery (account-based)

Install the official [Blender add-on](https://www.poliigon.com/blender) and sign in through the vendor flow. The 1.17.0 add-on was verified on Blender 5.3 with an authenticated asset library and all eight free catalog assets marked owned and zero-credit. For repeatable recovery, use the vendor links under `docs/ASSET_CATALOG.md`, select 2K where available for lower VRAM use, and set a dedicated asset library folder. Download only assets the account is entitled to; do not store account tokens, license keys, proprietary asset ZIPs or raw marketplace files in this public toolkit. Verify that downloads finish before using them in a scene.
