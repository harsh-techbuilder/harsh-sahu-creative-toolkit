# Harsh Sahu Creative Toolkit

A source-only creative production toolkit for Blender, original animation, filmmaking, sound editing, and game/XR asset workflows. It contains twelve reusable, independently written Codex skills and a reproducible manual setup guide with direct vendor sources.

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

See [Setup guide](docs/SETUP.md) and [official-source manifest](manifest/tools.json). Every third-party tool is an optional upstream dependency; obtain software and assets from its official source. Check current compatibility and licensing, choose only needed tools and test small scenes. See the [creator asset catalog](docs/ASSET_CATALOG.md) for five reviewed releases, including an unmodified approved Paint System archive under its upstream license. Other creator packages are linked only. No user account credentials, model weights, commercial projects or source footage are included.

## Validate

```text
python scripts/validate_toolkit.py
```

This checks package structure, source links and common accidental disclosure patterns. The Codex skill validator can additionally check each skill using its bundled `quick_validate.py`. Validation is a structural check, not a guarantee of production quality or third-party compatibility.

## License and attribution

See [NOTICE](NOTICE.md). Third-party software remains under its own license. Original documentation and scripts are separate from the explicitly identified third-party GPL/CC0 archive. Publishing a repository publicly does not automatically grant redistribution or commercial-use rights to any referenced software.