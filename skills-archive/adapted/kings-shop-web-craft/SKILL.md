---
name: kings-shop-web-craft
description: Professional Kings Shop website craft — human, non-generic design, frontend engineering, accessibility, SEO, performance and static-site security. Use for building, reviewing, attacking (own site only) or improving the Kings Shop website/prototype.
---

# Kings Shop Web Craft

Adapted synthesis (concepts only, no upstream code/text copied) from audited
open-source skills, 2026-12-22. Attribution and licenses:
- pbakaus/impeccable — Apache-2.0 — anti-generic-AI-UI critique/polish/audit
- Leonxlnx/taste-skill — MIT — art direction, reference-first, browser check
- addyosmani/agent-skills (frontend-ui-engineering, security-and-hardening) — MIT
- GoogleChrome/modern-web-guidance — Apache-2.0 code / CC-BY-4.0 guides
- vercel-labs/agent-skills (web-design-guidelines) — MIT declared in README
  (no root LICENSE file: concepts only, do not vendor)
- blader/humanizer — MIT — remove AI writing patterns
- OWASP/CheatSheetSeries — CC-BY-SA-4.0 — reference only, do not copy text
- AgriciDaniel/claude-seo — MIT — SEO audit structure (heavy: reference only)
- Nutlope/hallmark — MIT — structural variety, hard floor gates, browser lint
  at many widths (concepts only; its scripts/photos not vendored/run)
- jakubkrehel/skills (better-ui/accessibility/typography/layout/writing)
  — MIT — exact polish values, WCAG 2.2 (concepts only)
- addyosmani/web-quality-skills — MIT — measurement-first Lighthouse/CWV/
  WCAG 2.2/SEO audit (unpinned npx Lighthouse: pin before any run)
- boazsegev/omoya web-frontend — MIT — platform-first, logical properties,
  strict CSP, untrusted-data handling (concepts only, low-star source)

## Human, not AI-looking
- Ground design in the shop's real world: gold crown, dark neon poster style
  Ali approved, Egyptian Arabic voice, real prices/stock. No generic purple
  gradient hero, no three identical feature cards, no stock-photo filler.
- One clear job per screen; varied rhythm (dense catalogue, calm trust strip);
  typography with intent for Arabic RTL and English LTR separately.
- Copy like a person: short Egyptian Arabic, concrete facts (price, region,
  manual delivery, warranty in bot), no inflated claims, no rule-of-three
  slogans, no fake urgency/scarcity/discounts, never invent facts to sound
  specific. Humanizer pass before publish.
- Motion only answering user action; respect prefers-reduced-motion.

## Frontend / accessibility / performance
- Semantic HTML, skip link, visible focus, aria-live result counts, labels on
  every control, touch targets >=44px, contrast AA, keyboard-complete flows.
- Available-only default; unavailable items offer restock alert + closest
  in-stock alternatives. Budget/persona/compatibility entry points.
- Paginate/virtualize large catalogues (1,308 items); cap search input;
  no external scripts/fonts/trackers; system font stack; lazy images with
  width/height; Core Web Vitals budget checked before ship.
- Modern platform first (dialog, container queries, view transitions) with
  fallbacks; verify in a real browser at mobile + desktop widths, RTL + LTR.

## SEO (only when Ali approves going public; prototype stays noindex)
- Unique title/description AR+EN, canonical, OG, JSON-LD (Organization +
  ItemList), hreflang self+alternate, sitemap/robots, crawlable category
  pages, descriptive anchors, no keyword stuffing, honest E-E-A-T signals.

## Security (own site only, authorized attack then fix then re-attack)
- Sanitized allowlist data only: never supplier/cost/customer/secret fields.
- textContent only (no innerHTML with data), strict CSP script-src 'self',
  fixed-host deep links with sanitized ids, no-referrer, frame-busting where
  headers unavailable, zero third-party supply chain.
- Test: stored/reflected/DOM XSS, link injection, data-leak/secrets scan,
  clickjacking, path traversal, cache poisoning surface, broken links,
  price/count accuracy vs payload. Fix, retest, record pass/fail honestly.

## Device simulation gate (automatic, before publish/sync)
- Simulate mobile/tablet/laptop/PC/large screens + newest iPhone Safari:
  320/360/375/390/430/768/1024/1280/1440/1920, portrait+landscape, RTL+LTR,
  200% text zoom, safe-area/Dynamic Island, 100dvh, slow network.
- Fail on: horizontal overflow, clipped controls/Arabic ascenders, tap
  targets <44px, hero pushing search/order below first screen on mobile,
  sticky elements covering content. Screenshot-verify mobile after deploy.
- Hard floor (never ship): contrast, focus, reduced-motion, invented facts,
  broken phone layout. Reflex defaults (generic hero/cards/gradients) may
  only stay with a written reason tied to the shop's real content.
- Logical CSS properties only (margin-inline, inset-inline, text-align:start);
  prices/codes/durations in <bdi> with tabular-nums; mirror arrows, never
  logos/codes. Measure first (Lighthouse/CWV lab + field when available),
  fix by evidence, re-measure; pin any tool version before running it.

## Ship gate
Design critique (impeccable-style) + guidelines audit (Vercel-style) +
humanizer copy pass + accessibility check + security attack/retest +
Gemini review of AR and EN separately before any public promotion.
