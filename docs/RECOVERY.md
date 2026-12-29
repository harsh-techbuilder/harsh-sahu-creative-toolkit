# Recovery from a new system or data loss

This repository is the reproducible **public recovery kit**, not an image of a particular computer. It contains 14 original creative skills, reviewed documentation and exact permitted CC0 assets, one reviewed GPL archive, an optional Windows bootstrap, a dated package/version lock, and the independently authored GNM CPU photo-export helper. It deliberately excludes proprietary programs, personal recordings, project footage, account data, machine-specific configuration, model weights and trial artifacts. Those must be downloaded from their vendors or restored from a separate private backup.

The compatibility snapshot is dated **2026-12-29**. Check current vendor releases and security advisories before relying on this snapshot; update individual tools only after a separate compatibility test. Preserve older working projects and preferences.

## 1. Start on a new Windows PC

- Install Windows updates, the current appropriate graphics driver, and a supported official build of Git, Python, Node.js and FFmpeg as required. [Blender](https://www.blender.org/download/), [Git](https://git-scm.com/downloads), [Python](https://www.python.org/downloads/), [Node](https://nodejs.org/en/download), [FFmpeg](https://ffmpeg.org/download.html), and [Unity Hub](https://unity.com/download) are direct official entry points.
- The tested software baseline was Windows x64, Blender 5.3.0 side by side with an earlier Blender LTS, Node 24.22.0, FFmpeg 9.1, and Python 3.12 for GNM. Hardware with 4 GB GPU memory is appropriate for modest Eevee scenes, CPU captions, procedural graphics, small rigs and light textures; it is not appropriate for large recent diffusion/mesh/video models. Use the official VRAM requirements and benchmark before investing time or storage.
- Keep a generous amount of disk space for installer caches and decompressed tools. The optional Blender archive alone is about 425 MB, and GNM prediction weights are about 2 GB. Do not run a recovery during an important render or session.
- Recover Codex or another AI application from its official installer before using skills. Reconnect your own authorized accounts manually. Do not copy credentials, browser-profile exports, payment details, OAuth tokens or signed download links to this repository.

Clone the public toolkit and run the structural/asset validator:

```powershell
git clone https://github.com/harsh-techbuilder/harsh-sahu-creative-toolkit.git
Set-Location harsh-sahu-creative-toolkit
python scripts/validate_toolkit.py
```

The repository history preserves previous versions; use an exact verified commit when a production workflow depends on a known older setup.

## 2. Preview, then choose recovery components

The Windows [Restore-CreativeToolkit.ps1](../scripts/Restore-CreativeToolkit.ps1) script **does nothing by default** beyond printing a plan; it does not write or download anything. Choose a destination outside the public repository (default is a recovery folder under your home directory). It supports Windows PowerShell 5.1+ and PowerShell 7. If Windows restricts a downloaded script, review it and use the normal documented PowerShell execution policy; do not bypass organizational protections.

Preview every component together:

```powershell
.\scripts\Restore-CreativeToolkit.ps1 -Components Skills,Blender,HyperFrames,Whisper,PublicAddons
```

Use `-Apply -WhatIf` for a second no-write preview. To perform a specific step:

```powershell
.\scripts\Restore-CreativeToolkit.ps1 -Components Skills -Apply
.\scripts\Restore-CreativeToolkit.ps1 -Components Blender -Apply
.\scripts\Restore-CreativeToolkit.ps1 -Components PublicAddons -Apply
.\scripts\Restore-CreativeToolkit.ps1 -Components HyperFrames -Apply
.\scripts\Restore-CreativeToolkit.ps1 -Components Whisper -Apply
```

Optional parameters: `-DestinationRoot` for the tool/cache folder and `-SkillDestination` for the Codex skill directory. On a new machine keep the default skill location unless Codex is configured differently. Each chosen component runs independently; no OS-wide tool installation, login, payment, trial activation or application preference migration is performed.

| Component | What an explicit apply does | What is still manual |
|---|---|---|
| Skills | Installs only the 14 original skills, skips existing copies | Restart Codex; for other agents copy compatible skill folders by their documented procedure |
| Blender | Obtains exact official 5.3.0 Windows ZIP, checks publisher checksum and extracts a separate portable installation | Launch Blender, install extensions, choose render settings |
| PublicAddons | Downloads seven exact official checksummed Blender extension ZIP files | Review licenses; install from disk individually |
| HyperFrames | Uses public package-lock and npm integrity checks to install pinned CLI/GSAP into a dedicated directory, creates local launcher | Install Node and FFmpeg first; optional browser shell download; official upstream skills |
| Whisper | Downloads exact verified CPU release ZIP and multilingual Tiny model, creates local caption launcher | Install FFmpeg and required Windows runtime dependencies; use local authorized media |

Existing files are never replaced by this script. Matching verified downloads and portable runtime markers are reused; version-matching existing npm packages are preserved instead of running npm ci over a populated directory. A damaged or conflicting file is reported and left in place; choose a fresh folder or deal with it yourself. The first-time npm install may run official dependency package install scripts and downloads only from the public registry; inspect the lock before applying. A failed partial download may remain for debugging. The bootstrap is a recovery aid, not a sandbox or substitute for reviewing vendor software. It will not automatically install the previously licensed or gated tools. No package is fetched from a social-media DM or unknown mirror.

The complete [recovery lock](../manifest/recovery-lock.json) identifies the tested artifacts and provenance. It includes exact SHA-256 values, official public sources, and manual tools with the observed versions; an updated mutable vendor URL may legitimately serve a new file. If a digest no longer matches, obtain the exact published release or deliberately test a trusted newer version and record its new digest, never disable integrity checks. HyperFrames uses the corresponding public npm [package lock](../recovery/hyperframes/package-lock.json), not a bundled node_modules directory.

## 3. Restore Blender and assets

1. Launch the recovered Blender executable in the isolated portable directory. The script creates its own portable config directory; older installed Blender versions and preferences remain separate. Do not copy all preferences from an unknown or newer build; first create a clean test scene.
2. Use the [tool manifest](../manifest/tools.json) and the version-locked references in [recovery-lock.json](../manifest/recovery-lock.json). Enable Rigify, Node Wrangler and built-in import/export/renderer components as needed, not everything blindly.
3. For official public extension ZIPs downloaded by the bootstrap, use Blender Preferences, Add-ons, Install from Disk. Test each extension, restart and verify registration. The tested Blender 5.3 setup included Easy Tree, AutoCam, Relay, Select Pro, UVen, AC9 Cloth Sim, WildGrass, MPFB, Sapling Tree Gen, Extra Mesh Objects, Grease Pencil Tools, Scatter Objects, Retarget, LoopTools, Blendkit, plus optional creator extensions. Exact tested versions and observed artifact hashes are listed where known. Easy Tree required a local RNA compatibility correction on 5.3; stock package functionality must be tested again before production. Do not install an old patched vendor source from an unknown mirror.
4. The [asset catalog](ASSET_CATALOG.md) and [asset manifest](../manifest/assets.json) identify included and link-only items. The repo already contains the reviewed Paint System GPL archive and 17 verified CC0 raw files with license and attribution; those files are immediately recoverable. The CC0 assets include texture dependencies as listed. Preserve directory structure when copying materials/HDRIs/models into a separate asset library. Verify textures, objects and linked references on import. Do not redownload all high-resolution variants on a low-memory device.
5. Unbundled WildGrass/WildFog/WildWater/WildClouds, Comic Shader and other creator releases must be legitimately reacquired from the listed official sources under their own terms; a free price does not grant broad redistribution rights. For BlenderKit and Poliigon sign in with your legitimate account, then choose licensed assets. Keep access keys and login sessions private.
6. Test local Blender MCP using the official setup directions in the manifest, with loopback/local scope. A connection test and small disposable scene are sufficient before production. Verify actual Blender version and selected computer before sending edit commands. Restore neither stored account tokens nor blindly copied MCP configuration from an unknown device.

## 4. Motion, captions, and GNM

### HyperFrames (optional)

Run its recovered local launcher from the project folder with `doctor`, then optionally `browser ensure` to fetch the official headless renderer, and use `render` only on an original or authorized composition. The launcher disables usage telemetry and uses its own cache/config directories. The prior smoke test rendered 3 seconds of original silent motion, 360x640, 24 fps, 72 H.264 frames, using one software-render worker. For a new 4 GB GPU system, start with one worker, modest resolution and no browser GPU; test timing before increasing the resolution. The four upstream HyperFrames agent skills (hyperframes, hyperframes-cli, hyperframes-registry, media-use) can be installed separately through the [official instructions](https://hyperframes.heygen.com/guides/skills) and official GitHub source. They are not part of the 14 independently authored skills and are not redistributed here.

### Whisper CPU (optional)

The script installs the published whisper.cpp Windows CPU b5907 build and Tiny multilingual checkpoint by exact checksum. Drag an authorized local audio/video file onto the new `TranscribeLocal.cmd` launcher; optional language code can be passed as its second argument. It converts to 16 kHz mono PCM WAV with FFmpeg, then outputs SRT, TXT and JSON in a new folder. The tested Tiny CPU model completed a synthetic English speech sample; actual noisy Hindi/English footage should be checked for missed words and time alignment. No recording, audio upload or third-party account is needed. If an operating-system rule blocks an unsigned verified binary, stop and review or install an approved build; do not bypass the policy.

### GNM Head CPU (manual; advanced)

GNM is optional and separate from Blender and KeenTools FaceBuilder. The tested CPU path used a clean Python 3.12 environment, official GNM source commit `69a73d4e70c0daacdb2af9e71cc8e52260868781` and an independently authored [photo exporter](../recovery/gnm/gnm_photo_export.py). It predicted 729 landmarks, exported neutral and camera-posed geometry with 17,821 vertices and 35,324 triangles, and the separate official JAX fitter workflow passed 50 steps on the upstream synthetic sample. The direct exporter is restored here; the upstream fitter is a separate workflow, not part of the helper. These are scoped smoke tests, not production-quality face matching, rigging, video reconstruction, or complete texture/hair recovery.

Use a separate work directory outside this repo. Obtain the official [GNM source](https://github.com/google/GNM) in a fresh directory and verify the source commit. With official [uv](https://docs.astral.sh/uv/) installed, create an isolated Python environment and install the [observed package versions](../recovery/gnm/requirements-win-py312.json) using the public Python package index. The package list is a version snapshot, not a wheel hash lock; review dependency provenance and use a compatible Windows/Python build. Do not reuse another application's Python packages. From the public toolkit root:

```powershell
$toolkit = (Get-Location).Path
$work = Join-Path $HOME 'GNM-Recovery'
git clone https://github.com/google/GNM.git $work
Set-Location $work
git checkout --detach 69a73d4e70c0daacdb2af9e71cc8e52260868781
uv venv --python 3.12 .venv_pred_lite
$deps = (Get-Content -Raw (Join-Path $toolkit 'recovery/gnm/requirements-win-py312.json') | ConvertFrom-Json).packages
uv pip install --python .venv_pred_lite/Scripts/python.exe @deps
Copy-Item -LiteralPath (Join-Path $toolkit 'recovery/gnm/gnm_photo_export.py') -Destination .
```

After reviewing official model terms, use the following public model files. In the fresh GNM checkout, preserve the exact cache-relative layout below under `model_cache`:

| File in cache | Official HTTPS source |
|---|---|
| v4_0/gnm_head.npz | https://huggingface.co/google/gnm-v4/resolve/main/v4_0/gnm_head.npz |
| prediction/v4_0/landmarks/head/edge_xxs/metadata.json | https://huggingface.co/google/glr-v4/resolve/main/v4_0/tflite/glr_head_small/metadata.json |
| prediction/v4_0/landmarks/head/edge_xxs/model.tflite | https://huggingface.co/google/glr-v4/resolve/main/v4_0/tflite/glr_head_small/model.tflite |
| prediction/v4_0/gmr/head/vit_large/metadata.json | https://huggingface.co/google/gmr-v4/resolve/main/v4_0/tflite/gmr_head/metadata.json |
| prediction/v4_0/gmr/head/vit_large/model.tflite | https://huggingface.co/google/gmr-v4/resolve/main/v4_0/tflite/gmr_head/model.tflite |

Create parent directories, download only from the identified official URLs, compute SHA-256 on the three binary checkpoints and compare to the recovery lock. The direct helper refuses missing/changed binary checkpoints or existing outputs. It expects the official sample in the pinned source checkout. Before using a real subject, run the default synthetic sample and import the resulting OBJ into Blender.

```powershell
.\.venv_pred_lite\Scripts\python.exe .\gnm_photo_export.py --landmarks-only
.\.venv_pred_lite\Scripts\python.exe .\gnm_photo_export.py --output output/sample_mesh
```

For the optional full refinement workflow, use the pinned upstream GNM [prediction documentation](https://github.com/google/GNM/tree/69a73d4e70c0daacdb2af9e71cc8e52260868781/gnm/prediction) and its fitter APIs. The default visualizer may require Mitsuba/LLVM; a CPU OBJ export can use fitted identity coefficients, neutral expression/pose, the official shape evaluator and its triangle topology. No part of the upstream example, sample media, private photos or model weights are mirrored here. Only use photographs you have permission to process; never upload them to a provider without the appropriate authorization.

## 5. Manual account, paid/trial, and hardware-dependent checklist

- **KeenTools FaceBuilder 2026.4.0**: [official download](https://keentools.io/download/facebuilder-for-blender), matched Core, [EULA](https://link.keentools.io/eula). 15-day trial begins when launched with installed KeenTools. Setup requires an eligible license or user-approved trial; reinstalling does not create another trial or reset licensing. Prior neutral-head smoke test passed; photo fitting remains a separate validation. Do not store license keys in a public repository.
- **Blender Bridge 1.1.4**: [official releases](https://github.com/Blender-Bridge/blender-bridge/releases), [terms](https://blenderbridge.com/terms). Official installer is proprietary and the tested download was unsigned. Verify SHA256 and review any Windows security warning; use manual sign-in, explicit eligible 7-day trial activation, account confirmation and device selection. No automatic paid conversion under the trial terms; never bypass trial limits or sign into another account. Only connect the computer/profile you intend to control.
- **RenderMan and FaceBuilder subscriptions, paid/Gumroad/Patreon creator products, commercial providers and host-specific plugins**: use official account/license entitlement and obtain explicit approval before payment/trial. Gated source files are not bundled here; the asset catalog lists legitimate source links, and some downloaded items may require private re-download from your own purchase account.
- **Unity/XR and VR applications**: Unity version and project package lock matter more than general inventory. Use your own Unity Hub and project repository, restore OpenXR/XR Interaction Toolkit as required by the project, and obtain the current official [HTC VIVE software](https://www.vive.com/setup/) separately. A Unity editor smoke test does not verify hardware. Reconnect the actual headset, verify controllers, performance and deployment on the target computer separately.
- **Large AI models**: TRELLIS.2, Wan Animate, Pixal3D, Direct3D-V3, GEM-X, MapAnything, Hunyuan3D and UniRig were not suitable for the lightweight 4 GB graphics setup; several have resource, model and output restrictions. Recheck exact official requirements and license before deciding to use a higher-VRAM workstation. Do not treat cloud or browser demos as an automatically permitted commercial asset source.

## 6. What you need to back up privately

A public repository cannot recover your personal animation projects, media footage, current edits, account sessions or proprietary licensed downloads. Keep at least two separate recoverable copies in addition to the working copy (one off the device). For example, make an encrypted external SSD or private cloud-backup snapshot, and test restoring a small project periodically. Do not publish private material to this public toolkit.

- Blender master files and rolling backups; a packaged copy with File > External Data > Pack Resources where appropriate, and all external textures, linked libraries, fonts, caches, simulation data and supported media. Use relative paths where practical, retain the exact Blender version, and check that the project opens/renders on the restored computer.
- DaVinci Resolve project archive or project export with required media, fonts, LUTs and audio; original reference and delivery footage, authorized music, subtitles and editable audio tracks. The toolkit does not contain copyrighted music.
- Unity/Unreal or other source repositories, exact package/engine lockfiles, asset licensing receipts, textures and source files. Exclude machine-generated caches that can be rebuilt unless needed for a deliberate private archive. Never commit service tokens, credentials or private client material.
- Private secure account recovery information and subscription evidence, stored via your password manager or provider; do not export browser sessions or token files to public GitHub. Record versions, plugin source URLs, project-level settings and manual restore instructions independently of passwords.
- Any restricted assets obtained via legitimate account should be recoverable from that account or a permission-appropriate private backup. The manifest does not establish the right to redistribute files collected elsewhere.

After restoring, run the validator, confirm the intended application versions, open copied sample projects, verify geometry, caches, materials and audio, and render a first/middle/last frame. Check the actual headset for VR projects. Only then resume work on the real master file.
