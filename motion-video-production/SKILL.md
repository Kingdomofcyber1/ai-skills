---
name: motion-video-production
description: Produce 15-90s motion-graphics, promo and character videos through seven gated stages (reference, story, character, keyframes, clips, audio, edit) with Remotion or HyperFrames, measuring the final file against the reference. Use for short promo/explainer videos where quality gates matter more than speed.
---

# Motion Video Production (gated stages)

> Learned/adapted 2026-12-20 from the open-source **motion-video-skill** by unclejobs-ai (MIT License): https://github.com/unclejobs-ai/motion-video-skill — original authors keep all credit; this is an honest summary in our own words, not a copy of their code. Install theirs with `npx skills add unclejobs-ai/motion-video-skill --skill motion-video-production` (Node 24+, ffmpeg, Python 3, Bash). Remotion needs a paid Company License for companies of 4+ people; HyperFrames is Apache-2.0. Voice/music APIs (ElevenLabs, Fish Audio, Suno) need your own keys in `.env` — never commit keys; the workflow also works manually via web/CLI generators with no keys.

## When to use
Short (15–90s) motion graphics, promos, character clips — especially "make it feel like this reference video".

## Ask first (six questions)
Where it will be published, length + aspect ratio, tools available, what to avoid, the reference video, which engine (Remotion vs HyperFrames).

## Seven gated stages — never skip a gate
0. **Reference** — measure cuts, motion, blur, grain, look as numbers (OpenCV); the final render is measured the same way.
1. **Story** — BPM, music-sync table, scene table.
2. **Character** — one-paragraph description, fixed colors, character sheet image.
3. **Keyframes** — draw keyframes first; check duplicates and aspect ratio. The video model fills only motion between keyframes.
4. **Clips** — duration, frame count, start-frame match, frame strips for human review.
5. **Music & voice** — one fixed voice ID, dialogue files, procedural score on the beat.
6. **Edit** — beat grid, cut continuity, dialogue length, loudness (~-14 LUFS, peak under -1 dBTP).

Gate exit 0 = proceed; exit 1 = fix the listed lines and re-run. Things only eyes can judge (face drift, clipped text) pass only after a human/agent actually looks at frame strips and writes a review — never claim PASS for LOOK rows.

## Verify the finished file
Every frame decodes, fps/size correct, audio and picture same length, loudness in range, something carries over each scene change (no bare jump cuts), no overlay card over 9s. Save the verification table beside the video.

## Kings Shop limits
King Video / Muse 2 makes shop videos with generation tools only — this code pipeline (Remotion/HyperFrames) is NOT a substitute for a blocked video generator in shop ads, and never a cartoon slideshow. Every shop asset still passes the Gemini see-critique-fix-re-review gate before publishing, with verified price/stock and no supplier/cost leaks. Free-first: no paid APIs without Ali's approval.
