---
name: realistic-character-production
description: Create or refine realistic 3D character meshes, human likeness, anatomy, sculpting, retopology, UVs, skin and clothing texturing with an animation-ready workflow.
---

# Realistic character production

Identify intended use (portrait, cinematic full-body, real-time/XR, print), shot distance, existing model/scan/rig and reference quality before committing the modeling budget. Preserve existing likeness and original mesh; if the user asks to correct a scan, work on a duplicate and repair rather than replace it. Distinguish a verified reference from artistic interpretation.

## Build and refine
- Start from an existing authorized model, scan or MPFB/appropriate base mesh. Establish human proportions, silhouette, skull/jaw, eye placement, facial planes and asymmetry with multiple views; do not invent side/back details as factual if only one photo is available. Use reference overlays and orthographic comparisons. Check ears, hands, teeth and neck-to-shoulder region where visible.
- Separate anatomical sculpt, hair, garments and accessories where that simplifies rigging and reuse. Make the silhouette and facial planes convincing in clay/material override before adding texture. Use multires or a high-detail source with a separate low-poly mesh; avoid unnecessary subdivision on small-screen subjects.
- For deformation-ready retopology, design loops around eyes/mouth, shoulder, elbows/knees, wrists and hips; put poles away from important bend areas. Resolve nonmanifold and flipped surfaces where relevant, keep consistent scale, and test deformation before baking. Reuse existing topology if it supports the target animation.
- Make readable UV islands and proportional texel density; protect face detail while economizing hidden surfaces. Bake detail to the low-poly mesh with controlled cage/rays, adequate margins, proper normal map orientation and data-map color space. Verify seams and no projection overlap in neutral lighting.
- For skin, use plausible base-color variations without painted lighting, subtle roughness and normals and restrained subsurface scattering appropriate to the chosen renderer. Test eye wetness, corneal highlights, tearline and groom silhouette; model/simulate cloth where needed with collision and natural folds, not oversized sculpted blobs. Confirm lighting and materials in close and wide frames. Keep editable texture inputs and verify all asset licenses before client use.

## Verify

Inspect front, profile, three-quarter and full body in neutral light; compare likeness/proportions and material detail to authorized reference. Test movement (smile/blink, head turn, arm/knee bends, hands) where rigged; check artifact-free topology and UVs, intersections, unit scale and exported textures. For real-time targets, build separately optimized mesh/bakes/LODs. For a server handoff, pack or document external files and save source plus verified export. Don't claim a finished digital double when only a rough base mesh exists.