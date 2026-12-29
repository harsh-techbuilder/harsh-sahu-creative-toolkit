---
name: vfx-and-compositing
description: Create and refine VFX, motion tracking, compositing, keying, CG integration, masks, particles and cinematic effects in Blender or DaVinci Resolve/Fusion.
---

# VFX and compositing

Work in the user's existing app and project when practical: Blender compositor for render integration and native passes; Resolve/Fusion for editable video composites; another tool only when chosen or necessary. Preserve the clean footage, shot timing and project. Establish target aspect ratio, color management, frame rate, camera lens and shot reference before modifying a composite.

## Choose the workflow
- For CG integration, track camera or planar surface as the shot requires, locate stable features and validate by projecting a marker/grid on the surface through the shot. Estimate perspective and scene scale from references; integrate a shadow catcher or contact shadow, matched light direction, reflection, texture softness, depth of field, grain and motion blur. Fix visible sliding before adding effects.
- For keying or masking, choose key/roto based on actual edge conditions. Review at source resolution around hair, hands, transparencies and moving objects. Preserve correct alpha association (straight/premultiplied) at import/export; check foreground against both light and dark backgrounds. Avoid matte chatter and spill; don't cover important details or provenance indicators to masquerade as unrelated footage.
- For a CG environment, use Blender render layers/passes only as needed: depth/mist, diffuse/specular or Cryptomatte selections. For atmosphere, use depth-dependent fog with plausible light interaction; use subtle particles, shadow consistency and correct scale. Physical water and cloth should be simulated/baked only where visible or necessary; use suitable procedural or geometry alternatives for background elements.
- For procedural effects and motion graphics, align timing with story beat; strong silhouette and controlled light/color contrast matter more than high effect counts. Stage dust, smoke, sparks, stylized impact or light trails in layers; don't obscure character action. Keep brand logo/text legible and clear of vertical-platform UI. Use editable nodes/passes rather than burn effects irreversibly into source media.

## Check output

Use a representative frame at start/middle/end and problem frames (occlusions, fast movement, fades, cut boundaries). Review at full playback speed with original timing; inspect alpha edges, tracking drift, geometry intersection, exposure flicker, temporal noise, clipped whites/crushed blacks and mixed color spaces. Use a short render or cache before full output; confirm actual frame range, missing media, export alpha/color intent, resolution and playback. Don't render or publish the final unless requested.