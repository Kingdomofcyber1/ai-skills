---
name: vork-3d-vfx-agent-engine
description: Use Vork, a headless Rust/Slang 3D, VFX and motion-graphics engine built for AI agents (write scene as code, render preview on GPU, look at the frame, fix, re-render). Use when a shot needs real 3D/VFX rendered from code rather than AI-generated video.
---

# Vork — 3D/VFX engine for agents

> Learned 2026-12-20 from **Vork** by voyager-so: https://github.com/voyager-so/vork — dual-licensed MIT OR Apache-2.0 (verified in its LICENSE file; GitHub shows NOASSERTION because of the dual licence). Example assets/renders keep their own licences. This doc is our own summary; no Vork code is copied here. Credit belongs to the Vork team.

## What it is
A headless 3D, VFX and motion-graphics engine (Rust, Vulkan/Metal, Slang shaders) designed for the agent loop: the agent writes the scene as code (`scene.json`), renders a preview on your GPU, looks at the frame, and fixes it. Output is rendered from code, not AI video — every frame is diffable and re-renderable. Path tracing (`std/path`), fast ray-traced final (`std/final`), 2D titles/charts/captions, rigid bodies, fluids, fire/smoke, terrain, rigging, glTF/USD import. Python and TypeScript SDKs; kept-alive sessions re-render edits fast.

## Requirements
Apple Silicon Mac (macOS 15+), or Linux/Windows with a recent NVIDIA/AMD Vulkan GPU (ray queries + storage buffer arrays), FFmpeg for video. No GPU = their cloud render (paid — Ali approval first, free-first rule).

## Safety — install carefully
Their README suggests `curl -fsSL https://vork.world/install | sh`. **Never pipe an installer to a shell blind.** Download it, read it, verify checksums from GitHub Releases, then run. Same for `install.ps1` on Windows. We did not run their installer during examination.

## Workflow
1. `vork init my-shot` then `vork skills add` (bundled agent skill) and read `vork help` / `vork help TOPIC --all`.
2. Describe the shot; write/edit `scene.json`.
3. `vork render scene.json --profile std/previs --out preview.png` — actually open and look at the preview.
4. Revise from what you see; repeat until the frame is right.
5. `vork render scene.json --profile std/final --out final.png` (or video export) only when the shot is ready.
6. If setup says the GPU is unsupported, stop and report — do not force it.

## Kings Shop limits
Code-rendered 3D is not a substitute for King Video's generation-tool videos in shop ads, and never a cartoon slideshow. Any shop asset still needs the Gemini gate, verified price/stock, no leaks. Cloud rendering is paid: no use without Ali's explicit approval.
