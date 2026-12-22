---
name: papermorph
description: Muse adaptation of Papermorph (MIT, DozenTwelve/Papermorph) — turn a textbook PDF, story, book or idea into an animated, narrated, interactive static web book, picture-book film, documentary, upright short, scroll story or explorable map. Use when Ali asks to turn a book/PDF/lesson/story into a narrated animated web lesson, interactive chapter, documentary or short, e.g. chemistry lectures into animated lessons with quizzes.
---

# Papermorph — Muse adaptation

Upstream: https://github.com/DozenTwelve/Papermorph (MIT License,
Copyright (c) 2026 TedKaczynski — see LICENSE in this folder; keep the
copyright and licence notices in any copy). Pinned commit audited
2026-12-22: `d4b436b81f733fcae8f7adf9214fd1df7b20b771` (2026-12-21).
Live examples: https://papermorph.diamonddoge.org/

This folder is the adapted Muse skill (workflow + guardrails). The full
upstream skill (references/, scripts/, engine/) is installed from the
pinned upstream when a book is actually made — do not bulk-copy the
upstream `site/` examples: their pictures/recordings keep their own
licences (some CC BY-SA), and the bundled MathJax is Apache-2.0.

Install upstream skill (Claude Code / OpenCode):
`npx skills add DozenTwelve/Papermorph --skill papermorph --agent claude-code`
(or `--agent opencode`). In Muse, clone the pinned commit and read
`.claude/skills/papermorph/SKILL.md` plus only the tier references the
current step needs.

## What it makes (one engine, static pages, no server/account)
- **Lessons** from a textbook PDF: animated lesson film per chapter,
  narration, quick checks + practice inside the picture, quizzes that
  grade the maths, not the string.
- **Picture books** from a story/joke/fairy tale: paper-puppet films,
  voices, effects, music.
- **Films**: narrated documentaries from public-domain pictures/maps;
  upright shorts (<3 min) for Shorts/TikTok/Reels.
- **Scroll stories** and **explorable pages/maps**: picture changes
  with scroll, or history plays year by year and places/people click.
- Output is a static folder (`site/<book>/`) hostable anywhere;
  SVG stage 1600×900 (900×1600 shorts), beats pair narration clips
  with timed actions.

## Workflow
1. Intake conversation first, saved to `books/<book>/style.json`:
   Ali's own words, look, voices, which model does which step, paid
   steps chosen. Reuse answers/approvals already given; user requests
   override defaults.
2. Pick the tier (lessons / picture books / documentary / shorts /
   scroll / explore) and read that tier's first upstream reference,
   then only what the current step needs. Arabic/RTL books also read
   upstream `references/core/rtl.md`.
3. Re-create explanations, examples and drawings in our own words.
   Keep source PDFs, page images and extracted text outside the static
   output folder and out of version control.
4. Build chapter by chapter; each chapter is a first cut — review
   rounds (frames, smoothness, captions vs picture) and Ali's viewing
   come before publishing. Kings Shop/education media still passes
   the Gemini see/critique/fix/re-review gate before any publish.
5. Preview locally (`scripts/serve.py`), run upstream checks
   (`lint.py`, `check.py`), export MP4/.srt only if asked.

## Requirements
- `uv`, `ffmpeg`/`ffprobe` (ffmpeg present locally; `uv` not yet).
- Narration: Edge TTS network access (free) or Kokoro (local).
- Playwright browsers for checks/screenshots; github.com for
  `engine.py` when the repo `engine/` folder is not at hand.
- Paid steps ONLY if Ali chooses them: OpenRouter key
  (`paint.py`, `eleven.py`, `video.py`), OpenAI key
  (`paint_openai.py`). Optional Blender for the clay look.

## Guardrails (Ali / Kings Shop, non-negotiable)
1. Free-first: no paid model, key, voice or image step without Ali's
   explicit go-ahead and the cost stated first. Log every paid step
   in the upstream cost ledger (`ledger.py`).
2. Copyright: a book made from someone else's textbook is for Ali's
   personal study unless rights are checked; publishing it is Ali's
   decision after a rights check. Never publish source PDFs, page
   scans or extracted textbook text. Public-domain/CC media keeps
   its licence and credits (`commons.py`).
3. Keys only via Secure Vault / env at run time — never in chat,
   never committed, never in the static output.
4. Halal/honest content; no invented facts, prices or claims.
   Chemistry/education content checked against the source material;
   questions in English with Arabic+English explanation when Ali's
   quiz format applies, essay questions stay essay.
5. Arabic version EGP / English version USD rules apply if a
   Papermorph output ever becomes a Kings Shop ad; product posters
   still follow the Muse Image 2 + Gemini pair rules.
6. No unsafe execution: run only the pinned upstream scripts after
   reading them; `new_book.py` can delete a half-made `site/<book>/`
   (`shutil.rmtree`) — run it only inside a fresh book workspace.

## Security audit 2026-12-22 (pinned commit above)
- Licence MIT (LICENSE size 1069, copyright TedKaczynski 2026);
  MathJax Apache-2.0; `site/` media own licences — not copied here.
- Read upstream SKILL.md (14,550 bytes), README, SECURITY.md and all
  48 skill scripts (736 KB): no `eval`/`exec`/`os.system`/`shell=True`.
  Subprocess use is ffmpeg/ffprobe/node/git/lsof with argument lists.
  Network: Wikimedia Commons API, Crossref/doi.org, GitHub release
  tarball (engine sync), Edge TTS, and paid OpenRouter/OpenAI only in
  the opt-in paid scripts, keys from env/`~/.config`.
- Full clone was not kept (repo carries hundreds of MB of example
  media); audit used the pinned commit via GitHub API + raw files.
- Safe test: all 48 scripts `py_compile` OK; upstream `serve.py`
  served a local sample page on 127.0.0.1 with no-store headers.
  No paid step, no key, no book generated yet.
