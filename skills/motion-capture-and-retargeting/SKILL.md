---
name: motion-capture-and-retargeting
description: Fit, clean and retarget authorized body motion capture or existing skeletal animation to a character rig, including Mixamo, BVH, FBX and Blender constraints.
---

# Motion capture and animation retargeting

Favor the user's current character and motion sources. If they provide video, analyze body action and timing; use a tested pose-estimation tool only when they request that route and local hardware supports it. Never equate video tracking with a clean, production-ready skeletal solve.

## Retarget

- Identify skeleton hierarchy, rest pose (T/A), root/hips, local axes, scale and frame rate; inspect both original skeletons before edits. Duplicate destination rig/animation or create a new action. Use installed Blender Retarget, Rigify and native constraints as appropriate. Use Just Add Z only if requested; follow its native check-work skill for studio exports.
- Map core joints explicitly (pelvis, spine, neck/head, clavicles, shoulders/elbows/wrists, hips/knees/ankles/feet); handle twist or auxiliary joints deliberately. Reconcile coordinate and rest-pose differences. Resolve root translation and unit scaling separately from joint orientation; preserve intended traveling motion or produce in-place motion as requested.
- Transfer to the deform bones or intended control rig without double-transform; bake sampled action after testing a short range. Keep original source motion and unbaked constraints until approved. For game export, verify root motion, time span, action naming and loop behavior in engine.
- Clean only issues visible in representative poses or motion: foot contact, knee direction, wrist orientation, hand placement, clipping through clothing/body, trajectory and jitter. Correct contacts with IK or keyframe constraints rather than smoothing an entire take until it loses energy. Inspect world-space planted feet and pelvis over their contact interval, plus transitions between clips. Match eye line and interaction props; preserve timing on accents.

## Verify

Play normal-speed front, side and useful camera views. Inspect frame-by-frame at heel strike, toe-off, fast turns, hand contact, floor interaction and any props. Compare source/target timings and contact points; verify expected body motion, root displacement and end frame. For physics or cloth, introduce collision proxies and test after cleaned motion. Keep original action and export separate. If only an imported animation or viewport test succeeded, don't report headset/engine playback as verified.