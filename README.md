# Harsh Sahu Creative Toolkit

A source-focused creative production toolkit for Blender, original animation, filmmaking, sound editing, and game/XR asset workflows. It contains twelve reusable, independently written Codex skills and a reproducible manual setup guide with direct vendor sources.

## What's included

| Skill | Use |
|---|---|
| blender-production-toolkit | Blender modeling, environment assets, PBR, UVs, garment and camera workflows |
| cinematic-action-animation | Staged animation, readable contact and action cinematography |
| multiplayer-game-prototyping | Authoritative networking, responsiveness and local multiplayer testing |
| cinematic-script-and-storyboard | Original scripts, shot planning, visual storytelling and animatics |
| 2d-animation-production | 2D craft, motion graphics and Grease Pencil |
| facial-animation-and-lip-sync | Expressions, visemes and dialogue sync |
| motion-capture-and-retargeting | Skeletal motion fitting, deformation cleanup and export |
| vfx-and-compositing | Tracking, mattes, CG integration and cinematic effects |
| realistic-character-production | Anatomy, sculpt, retopology, UVs and skin |
| sound-design-and-voiceover-editing | Dialogue, authorized audio, effects and mix |
| blender-render-optimization | Measured Eevee/Cycles performance, stable animation output |
| game-xr-asset-optimization | Real-time geometry, textures, LODs and profiling |

## Install the skills

Prerequisites: a Codex installation and Windows PowerShell 5.1+ or PowerShell 7. Default location is `$CODEX_HOME/skills` if configured, otherwise `~/.codex/skills`.

From the cloned repository, preview the operation:

```powershell
.\scripts\Install-ToolkitSkills.ps1 -WhatIf
```

Install without replacing existing skills:

```powershell
.\scripts\Install-ToolkitSkills.ps1
```

The installer copies only the twelve known skill directories. Existing directories are skipped; it does not install applications, change Blender preferences, start services or access accounts. On another operating system, manually copy the twelve folders beneath `skills/` into your Codex skill directory. Restart or start a new Codex session to refresh discovery. Invocation examples are included in each skill's UI metadata.

## Set up creative applications

See [Setup guide](docs/SETUP.md) and [official-source manifest](manifest/tools.json). Every third-party tool is an optional upstream dependency; obtain software and assets from its official source. Check current compatibility and licensing, choose only needed tools and test small scenes. See the [creator asset catalog](docs/ASSET_CATALOG.md) for 29 reviewed listings, including the unmodified approved Paint System archive and six exact CC0 Blendkit downloads. The four Wild add-ons and nine creator-claimed Gumroad products are link-only. [Asset attribution](assets/vendor/blendkit-cc0/ATTRIBUTION.md) and the [asset manifest](manifest/assets.json) provide original creator credits, official links, version IDs and checksums. No user account credentials, model weights, commercial projects or source footage are included.

## Local smoke-test results

Blender 5.3 tests passed for WildFog, WildWater, WildClouds (draft cloud creation, no final render) and Paint System. The creator Comic Shader produced a successful test render. GNM CPU photo prediction and iterative fitting using an upstream sample completed and exported a mesh with 17,821 vertices and 35,324 triangles. These are scoped local validation results, not a guarantee for every project or computer; no GNM weights or sample media are included.

## Validate

```text
python scripts/validate_toolkit.py
```

This checks package structure, source links and common accidental disclosure patterns. The Codex skill validator can additionally check each skill using its bundled `quick_validate.py`. Validation is a structural check, not a guarantee of production quality or third-party compatibility.

## License and attribution

See [NOTICE](NOTICE.md). Third-party software remains under its own license. Original documentation and scripts are separate from the explicitly identified third-party GPL/CC0 archive and six CC0 asset files. Publishing a repository publicly does not automatically grant redistribution or commercial-use rights to any referenced software.