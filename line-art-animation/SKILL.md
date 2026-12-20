---
name: line-art-animation
description: Create animated ink-on-paper line-art SVG components — figures that walk, ride and react, scenes with a day/night cycle — with a small dependency-free TypeScript library (ink, gait solver, motion springs, day/night palette), plus deterministic frame capture to video and reference-clip matching. Use for charming hand-drawn web animations and loops.
---

# Line-Art Animation (SVG ink figures)

> Learned/adapted 2026-12-20 from **line-art-animation** by JDhruv14 (MIT License): https://github.com/JDhruv14/line-art-animation — credit to the original author; this is our own summary, no code copied. Their plugin/skill installs locally (Node 22.18+); the skill and its local MCP server need no credentials and no network (stdio, read-only kit browsing). Examples need `npm install`; capture needs Chrome/Chromium; encoding/clip analysis need FFmpeg.

## The style rules that make it work
- Everything drawn live in SVG: sharp at any size, pointer-reactive.
- Figures drawn in their own space (~95 units tall, feet at y=120), placed with a transform.
- Limbs are two open pen strokes around a curve through the joints — that is what reads as hand-inked.
- `gait()` solves legs instead of keyframing: planted foot slides back at exactly travel speed, swing follows minimum-jerk, heel peels before each step, hip height from leg reach (body rises over each step, dips when both feet down). Clothes drawn around knees/ankles so coats open/close with the stride.
- `palette(τ)` gives sky/paper/ink for any time of day; ink is `currentColor`, paper fills carry a class, so night becomes pale ink on indigo with glowing windows.

## Workflow
1. Describe the scene ("a bakery at dawn with a baker carrying trays").
2. Build with the four modules: `ink.ts` (primitives), `gait.ts` (walk/run solver), `motion.ts` (springs, pendulums, wind), `daynight.ts` (palette).
3. Add interactions: click figures, drag sun/moon, pointer wind.
4. Verify visually in a browser at day and night; check feet don't slide and clothes follow joints.
5. Video: deterministic capture (headless Chrome, one frame per screenshot, machine-speed independent) then FFmpeg encode. Match a reference clip by resampling by time (social clips are variable-frame-rate), measuring loop period and foot blobs, overlay-checking poses.

## Kings Shop limits
Line-art code animation is a web/loop style, not a substitute for King Video generation-tool ads and never a cartoon slideshow for products. Shop use still needs Gemini gate + verified price/stock. Free-first; no paid assets.
