---
name: facial-animation-and-lip-sync
description: Animate or repair facial performance, eye direction, expressions, dialogue visemes and audio synchronization on rigged 3D or 2D characters.
---

# Facial performance and dialogue

Use the intended character, existing rig and approved narration. Establish the character's neutral, target expressions, eyelid controls, jaw, lips, tongue and teeth before animating. Do not change facial identity or generate replacement dialogue just to get around a rig problem.

## Build a performance

- For a 3D character with facial controls or shape keys, test neutral, open jaw, closed/lip seal, wide/narrow mouth, smile/frown and eye closure in isolation. Check left/right control names or ARKit blendshape mappings rather than assuming their names. Correct double jaw motion and overdriven shape-key combinations before adding animation.
- For an existing head without expression controls, work on a copy and establish deformation topology and neutral shape first. Add a small usable viseme/expression set if needed, not an entire new character.
- Use the actual audio waveform and transcript to mark phrase stresses, pauses, and phoneme boundaries at project FPS. Build economical visemes: closed M/B/P, labiodental F/V, rounded O/U, broad E/I, open A, tongue/teeth cues when visible. Listen rather than apply English mappings blindly to Hindi or another language. Anticipate mouth closure/opening naturally and blend overlapping sounds; don't key every written letter or use a constant audio-amplitude mouth flap.
- Layer eye focus, small head motion, eyebrow changes, cheek movement, blinks and deliberate rests. Keep acting subordinate to the spoken meaning, not random blinking or exaggerated mouth motion. When matching to a real clip, preserve timing, expression and identity of the authorized source without inventing missing source speech.
- Bake or retain editable facial curves as appropriate; export expression tracks only in a format that the target application actually supports. Keep original rig, reference and audio separate; no private facial or speech asset goes to a remote service without authorization.

## Verify

Review at normal speed with audio, then inspect close-up frames on stressed syllables, plosives, pauses, eye closure and transitions. Prioritize intelligible visemes and intentional acting over literal waveform matching. Fix teeth-through-lips, crossed eyes, implausible jaw pivots, frozen cheeks, drifting facial proportions, mouth flicker or offset audio. Check frame rate and audio sample alignment in the assembled clip. Deliver an editable performance and preview if requested; say whether synchronization was assessed visually, with sound, and in the target application.