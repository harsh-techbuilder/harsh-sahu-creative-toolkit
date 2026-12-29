# Harsh Sahu Creative Toolkit

A source-focused creative production toolkit for Blender, original animation, filmmaking, sound editing, and game/XR asset workflows. It contains fourteen reusable, independently written Codex skills and a reproducible manual setup guide with direct vendor sources.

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
| code-motion-design-direction | Intentional art direction, fixed-clock code motion and rendered visual review |
| reel-retention-and-growth | Hook/payoff, accessible captions, discovery and measured retention tests |

## Restore after data loss or on a new system

Start with the [portable recovery guide](docs/RECOVERY.md) and the dated [recovery/version lock](manifest/recovery-lock.json). The optional Windows [recovery script](scripts/Restore-CreativeToolkit.ps1) previews by default; select components and explicitly add `-Apply` to restore original skills, verified portable Blender, public extension archives, HyperFrames, or Whisper CPU. It never automatically activates paid tools, trial licenses, accounts, or cloud services. The GNM CPU exporter and tested dependency-version list are also provided as a manual recovery recipe. Existing files are preserved. Vendor packages, personal projects, private footage and account data are not recoverable from this public repository; maintain a separate private backup.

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

The installer copies only the fourteen known skill directories. Existing directories are skipped; it does not install applications, change Blender preferences, start services or access accounts. On another operating system, manually copy the fourteen folders beneath `skills/` into your Codex skill directory. Restart or start a new Codex session to refresh discovery. Invocation examples are included in each skill's UI metadata. For compatible Claude Code skills, copy each desired skill's SKILL.md into its own folder under the Claude personal skill directory (usually ~/.claude/skills); the Codex UI metadata is optional there.

## Public inspiration and verification sources

The [code-motion design direction](skills/code-motion-design-direction/SKILL.md) and [reel retention and growth](skills/reel-retention-and-growth/SKILL.md) workflows are original guidance inspired by two public creator posts ([coded motion design](https://www.instagram.com/p/DhLZjK6vt5e/), [reel growth techniques](https://www.instagram.com/p/De_U0HnPFNM/)). The creator's advertised gated skill was not acquired or copied. Growth hypotheses are checked against [Meta's Best Practices hub announcement](https://about.fb.com/news/2024/10/best-practices-education-hub-creators-instagram/), [Reels watch-time guidance](https://about.fb.com/news/2023/04/instagram-reels-trending-audio-and-gifts-updates/) and [Trial Reels guidance](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfoms-best/). The workflows do not authorize posting, account changes or automatic trial sharing.

Further public reference pointers considered in the independent skill revisions: [thetechharsh](https://www.instagram.com/p/Dheqyy6pN4F/) (HyperFrames, FFmpeg and local speech-to-text workflow), [techlite](https://www.instagram.com/p/DhhBcsQI380/) (3D tool stack), [robertmckeaveney](https://www.instagram.com/reel/DfrEJGFTZ7J/), [viewcci](https://www.instagram.com/reel/DeXnbhxurWk/), [deveshvinodsharma](https://www.instagram.com/reel/DhST9fuBqVm/) (public TRAP stages: promise/payoff, re-hook, answer placement and relevant next-video direction; timing is a creator hypothesis, not a universal rule), [aashrayy0](https://www.instagram.com/reel/Dg9D4CpIAm-/), [seo.bros](https://www.instagram.com/reel/Dgv6I7KR4gw/), [holcdenis](https://www.instagram.com/p/DhLZjK6vt5e/), [artgrowthclub](https://www.instagram.com/p/De_U0HnPFNM/), [aisenseii](https://www.instagram.com/reel/DhPjkb4BxQW/), [many.talks.biz](https://www.instagram.com/reel/Dgh0T2_KxNa/) and [heyfloe.ai](https://www.instagram.com/reel/Dhf7LtGDjoV/). These are source links, not copies or licenses to redistribute the videos, creator assets, or gated skills. Practical lessons are treated as independent storytelling, pacing, art-direction and measurement hypotheses; no assertion is made that every claim in a source was verified.

## Set up creative applications

See [Setup guide](docs/SETUP.md) and [official-source manifest](manifest/tools.json). Every third-party tool is an optional upstream dependency; obtain software and assets from its official source. Check current compatibility and licensing, choose only needed tools and test small scenes. See the [creator asset catalog](docs/ASSET_CATALOG.md) for 33 reviewed listings, including the unmodified approved Paint System archive, six exact CC0 Blendkit downloads and four Poly Haven CC0 assets (eleven original files including dependencies). The four Wild add-ons and nine creator-claimed Gumroad products are link-only. [Blendkit attribution](assets/vendor/blendkit-cc0/ATTRIBUTION.md), [Poly Haven attribution](assets/vendor/polyhaven-cc0/ATTRIBUTION.md) and the [asset manifest](manifest/assets.json) provide original creator credits, official links, version IDs and checksums. No user account credentials, model weights, commercial projects or source footage are included.

## Local smoke-test results

Blender 5.3 tests passed for WildFog, WildWater, WildClouds (draft cloud creation, no final render) and Paint System. The creator Comic Shader produced a successful test render. GNM CPU photo prediction and iterative fitting using an upstream sample completed and exported a mesh with 17,821 vertices and 35,324 triangles. Optional KeenTools FaceBuilder 2026.4.0 and its matching Core loaded in Blender 5.3; the standard Add Head operator created a neutral mesh (18,024 vertices, 17,978 polygons). This was a local trial smoke test, not a photo-fit or animation quality test, and neither the proprietary software nor test mesh is bundled. HyperFrames 0.10.81 rendered an original silent 3-second vertical H.264 animation with 72 frames and zero lint errors. Whisper.cpp b5907 on CPU with Tiny multilingual model transcribed a synthetic speech sample into valid SRT, TXT and JSON. The official HyperFrames upstream agent skills are documented via [official source](https://github.com/heygen-com/hyperframes), not copied here. These are scoped local validation results, not a guarantee for every project or computer; no GNM weights or sample media are included.

## Validate

```text
python scripts/validate_toolkit.py
```

This checks package structure, source links and common accidental disclosure patterns. The Codex skill validator can additionally check each skill using its bundled `quick_validate.py`. Validation is a structural check, not a guarantee of production quality or third-party compatibility.

## License and attribution

See [NOTICE](NOTICE.md). Third-party software remains under its own license. Original documentation and scripts are separate from the explicitly identified third-party GPL/CC0 archive and seventeen CC0 asset files. Publishing a repository publicly does not automatically grant redistribution or commercial-use rights to any referenced software.