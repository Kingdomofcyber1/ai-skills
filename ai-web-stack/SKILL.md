---
name: ai-web-stack
description: Build a website/app with Codera's 16-tool AI web stack for free — Antigravity, GitHub, Next.js, Supabase, Google Authenticator, FCM, Cloudflare R2, Cloudflare, Vercel, Railway, Resend, Paddle, Umami, Search Console, Sentry, OpenSEO. Use when planning a $0 web build, checking free limits/commercial traps, or mapping the stack to Kings Shop website. Verified 2026-12-23; re-verify before relying.
---

# AI Web Stack — 16 أداة لبناء موقع مجانًا بصراحة

Original guide by Ali Zahran, inspired by a short social-media reel listing 16 tools, rewritten and verified against official pricing/docs on **2026-12-23**.

**Honest status: this stack is NOT installed and no new accounts were created for Kings Shop.** Kings Shop already uses GitHub and a static GitHub Pages website; the rest is a checked map, not hands-on experience. «مجاني» below always states the ceiling and the trap.

**الحالة بصراحة:** ولا أداة جديدة متثبتة ولا عملنا حسابات. دي خريطة متحققة بحدود المجاني وفخاخه، مش تجربة عملية.

## The 16 at a glance

| # | Tool | Role | Free (verified 2026-12-23) | Commercial trap |
|---|---|---|---|---|
| 1 | Google Antigravity | AI coding agent/IDE | Individual $0, baseline agent quota refreshed **weekly**, unlimited Tab completions; paid quota via Google AI Pro $19.99/mo / Ultra $99.99+ | Quota size unpublished and changes; burn it Monday = wait a week. No standalone subscription |
| 2 | GitHub | Code, CI, Pages | Unlimited public+private repos/collaborators; Actions $12/mo compute on private (≈2,000 Linux min), free on public standard runners; 500MB Packages | Private-repo branch protection/Pages/wiki need Team $4/user/mo; no payment method = Actions stop at quota |
| 3 | Next.js | React framework | MIT licence, $0 forever, self-host anywhere (Node/Docker/static export) | Framework free ≠ hosting free; some features optimised for Vercel first |
| 4 | Supabase | Postgres + Auth + Storage | 2 active projects, 500MB DB/project, 50k MAU, 5GB egress, 1GB storage, 500k Edge invocations | **Pauses after 1 week idle**, no automatic backups, 50MB upload cap, auth email ~2/hr default |
| 5 | Google Authenticator | TOTP 2FA codes | Free app, unlimited accounts, offline, optional Google-account sync | Cloud sync not end-to-end encrypted — Google account becomes the boundary; no desktop app. Protect admin accounts, never share codes |
| 6 | FCM (Firebase Cloud Messaging) | Push notifications | **No-cost at any volume**, 600k msgs/min/project, 4KB payload | Transport only — you build targeting/tokens; adjacent Firebase (Functions/Firestore) can bill on Blaze |
| 7 | Cloudflare R2 | Object storage (images/files) | 10GB-month, 1M Class A + 10M Class B ops/mo, **egress free**; overage $0.015→$0.0185/GB-mo from 2027-01-01 | **Payment method required to enable**, overage auto-bills, no hard spending cap |
| 8 | Cloudflare (Pages/Workers/DNS) | Hosting + CDN + DNS | Pages static requests/bandwidth unlimited, 500 builds/mo, 20k files/site, 25MiB/file; Workers 100k req/day, 10ms CPU/req | Dynamic code counts against Workers quota; heavy CPU needs Workers Paid $5/mo |
| 9 | Vercel | Next.js hosting | Hobby $0: 100GB transfer, 1M function invocations, 1M CDN req, 4 CPU-hours/mo | **Hobby = personal/non-commercial ONLY** (Terms §4). A shop site selling/advertising needs Pro $20/mo. Limits pause ~30 days, no overage purchase |
| 10 | Railway | Backend/containers/DB hosting | Free $0 with $5/mo usage credit (raised from $1 on 2026-12-04), 1 project/3 services, 0.5GB RAM/service, no card; new accounts +$5 one-time 30-day trial | Free services **sleep when idle**, no custom domain on Free; always-on = Hobby $5/mo minimum (fee = usage credit, excess billed) |
| 11 | Resend | Transactional email | 3,000 emails/mo, **100/day hard cap**, 3 domains, 1,000 marketing contacts, no overage on Free | Daily cap bites before monthly; needs verified custom domain for branded sending; Pro $20/50k |
| 12 | Paddle | Payments (merchant of record) | No monthly fee; **5% + $0.50 per checkout**, handles global sales tax/VAT, fraud, chargebacks | Egypt not on unsupported list (checked 2026-12-20) but approval + domain/product review required; payouts monthly wire/Payoneer, **never EGP**; built for software/digital — Kings Shop product eligibility must be confirmed before relying; 5%+$0.50 kills low-price items |
| 13 | Umami | Privacy analytics | Cloud Hobby $0: 100k events/mo, 1 website, 6-month retention, no card; self-host MIT free | Collection pauses at cap; self-host needs PostgreSQL + your server; Pro $20/1M events |
| 14 | Google Search Console | SEO indexing/performance | Free, unlimited properties | Needs domain/property verification; data delayed/sampled; not a ranking tool by itself |
| 15 | Sentry | Error monitoring | Developer $0: 1 user, 5,000 errors/mo, 5M spans, 50 replays, 5GB logs, 30-day retention | Events **dropped** past quota (no pay-as-you-go on Free); 1 user only; Team $26/mo annual |
| 16 | OpenSEO | Keyword/rank/backlink research | MIT software $0 self-host (Docker/Cloudflare); hosted from $10/mo with $10 usage; $0.50 trial credit no card | **Data is not free**: DataForSEO per-lookup (hosted +28%); self-host DataForSEO min top-up $50 after $1 credit; young project — verify maintainer/activity before depending |

## Map to Kings Shop website — free build order

Current state (verify live): static site on GitHub Pages, catalogue synced from bot. The stack upgrades it in this order, cheapest-risk first:

1. **Keep GitHub + static export (Next.js or current site) on Cloudflare Pages free** — commercial-safe (unlike Vercel Hobby), unlimited static bandwidth, 500 builds/mo is plenty. This is the single biggest free win: **do not put the shop on Vercel Hobby** — selling/advertising violates its terms.
2. **Search Console + Umami Hobby** — free SEO + privacy analytics on the existing domain/site; 100k events/mo is far above current traffic. No card.
3. **Sentry Developer** — free error alerts for the website/bot webhooks; 1 user (Ali) is fine; sample errors to stay under 5k.
4. **Supabase free** — only when the site needs accounts/orders/wishlist: 500MB DB + 50k MAU is plenty, but add a weekly keep-alive + manual export backups (pausing + no backups are the traps). Auth emails need Resend/custom SMTP past ~2/hr.
5. **Resend free** — order/receipt emails once a custom domain exists; 100/day cap fits current order volume; never marketing blasts from transactional quota.
6. **Cloudflare R2** — product images/posters with free egress, **only after Ali approves adding a payment method** and sets usage alerts; overage auto-bills with no hard cap.
7. **FCM** — free push for a future PWA/app (restock/order alerts); build token storage in Supabase; no per-message cost ever.
8. **Railway Free** — small always-sleeping backend jobs/webhooks test; anything customer-facing needs Hobby $5/mo (Ali decision, not free).
9. **Paddle** — investigate only: confirm Kings Shop digital-goods eligibility, Egypt payout route (wire/Payoneer, no EGP), and fee impact per product before any integration. Local methods (InstaPay/Vodafone Cash/Binance Pay) stay primary for Egypt.
10. **Antigravity free + Google Authenticator** — AI coding help within weekly quota; 2FA on GitHub/Cloudflare/Supabase/Paddle admin accounts (Ali's phone, codes never in chat/Git).
11. **OpenSEO** — use free Search Console data + $0.50 hosted trial for keyword checks; do not top up DataForSEO $50 without Ali approval.

## Traps — «مجاني» مش دايمًا مجاني

- **Commercial-use bans:** Vercel Hobby is the headline trap for any shop. Cloudflare Pages free has no such ban for static hosting — prefer it.
- **Sleep/pause:** Supabase (1 week idle) and Railway Free (minutes idle) will embarrass a live shop if used naively; keep-alive or paid tier required.
- **Card-required “free”:** R2 (and OpenSEO Cloudflare path via R2) needs a payment method and auto-bills overage. No card = no R2.
- **Hard caps vs overage:** Resend/Sentry/Umami/Vercel Hobby stop or drop at cap (safe, no bill); R2/Railway paid/Paddle bill usage/fees (watch alerts).
- **Fees on every sale:** Paddle 5% + $0.50 — on a $3.51 item that's ~$0.68 (19%). Price it in or keep local payments.
- **Data ≠ software:** OpenSEO MIT is free; search data is metered. Same pattern as AI platforms: model/data costs separate.
- **Quota opacity:** Antigravity free quota is unpublished and has been cut before; never plan a deadline on it.
- **Security:** Authenticator sync, Supabase RLS, Sentry PII scrubbing, R2 bucket policies, Paddle webhooks — customer data first; secrets in secure vault only, never chat/Git.
- **No installs/accounts/payments without Ali approval per tool**, Egypt availability + card requirement checked first, disclose repo/licence/security/free limits before downloading anything (Ali's GitHub rule, 2026-12-23).

## Official sources (checked 2026-12-23)

- Antigravity: https://antigravity.google/pricing
- GitHub: https://github.com/pricing · https://docs.github.com/en/billing
- Next.js: https://github.com/vercel/next.js (MIT) · https://nextjs.org
- Supabase: https://supabase.com/pricing
- Google Authenticator: https://support.google.com/accounts/answer/1066447
- FCM: https://firebase.google.com/products/cloud-messaging · https://firebase.google.com/pricing
- Cloudflare R2: https://developers.cloudflare.com/r2/pricing/
- Cloudflare Pages/Workers: https://developers.cloudflare.com/pages/platform/limits/ · https://developers.cloudflare.com/workers/platform/pricing/
- Vercel: https://vercel.com/pricing · https://vercel.com/docs/plans/hobby
- Railway: https://railway.com/pricing · https://docs.railway.com/reference/pricing/plans
- Resend: https://resend.com/pricing
- Paddle: https://www.paddle.com/pricing · https://www.paddle.com/help/start/intro-to-paddle/which-countries-are-supported-by-paddle
- Umami: https://umami.is/pricing · https://github.com/umami-software/umami (MIT)
- Search Console: https://search.google.com/search-console
- Sentry: https://sentry.io/pricing/
- OpenSEO: https://github.com/every-app/open-seo (MIT) · https://openseo.so/pricing
