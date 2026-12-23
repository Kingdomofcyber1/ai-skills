---
name: free-app-stack
description: Plan and build a small web app on genuinely free tiers — Cloudflare Pages (hosting), Neon (Postgres), Clerk (auth), Resend (email), Cloudflare R2 (file storage), and Vercel Hobby (personal projects only). Use when choosing free hosting/database/auth/email/storage, estimating whether an app fits free limits, or avoiding surprise bills. Verified limits checked 2026-12-23 against official pricing pages; re-verify before relying.
---

# Free App Stack — دليل البناء المجاني بصراحة

An original student guide by Ali Zahran, inspired by a short social-media reel listing free services, rewritten and verified against each provider's official pricing/limits pages on **2026-12-23**. Not an official document of any provider.

**Honest status:** Ali has **not created accounts or deployed with this stack yet**. Limits below were read from official pages, not from hands-on use. Free tiers change often — re-check the linked official page before building or budgeting. No paid plan is required to start, and nothing here needs a credit card except R2 (see its caveat).

**الحالة بصراحة:** علي **لسه ما عملش حسابات ولا نشر بالتكديس ده**. الحدود دي مقروءة من الصفحات الرسمية مش من تجربة عملية. الخطط المجانية بتتغير كتير — راجع الصفحة الرسمية قبل ما تبني أو تحسب تكلفة.

## The stack at a glance

| Need | Service | Free allowance (verified 2026-12-23) |
|---|---|---|
| Static hosting + CDN | Cloudflare Pages | Unlimited static requests/bandwidth; 500 builds/mo, 1 at a time, 20-min timeout; 20,000 files/site, 25 MiB/file; 100 projects, 100 custom domains/project |
| Dynamic code (optional) | Pages Functions / Workers Free | 100,000 requests/day, 10 ms CPU per invocation |
| Database | Neon Postgres | 100 projects; 1 GB storage/project (20 GB total); 100 CU-hours/project/mo, autoscale to 2 CU; scale-to-zero after 5 min idle; 5 GB egress/project/mo; 10 branches/project; 6-hour instant restore; no card, no time limit |
| Auth | Clerk Hobby | 50,000 monthly retained users (MRU)/app; unlimited apps; 3 dashboard seats; no card. No MFA/passkeys/branding removal (Pro $20/mo annual) |
| Email | Resend Free | 3,000 transactional emails/mo, max 100/day, no overage; 3 domains, 3 inboxes, 1 webhook, 30-day retention; marketing free to 1,000 contacts |
| File storage | Cloudflare R2 | 10 GB-month Standard storage/mo; 1M Class A (write/list) + 10M Class B (read) ops/mo; egress free. **Bills past the allowance — payment method required, no hard cap** |
| App hosting (personal only) | Vercel Hobby | 100 GB Fast Data Transfer/mo; 1M CDN requests; 1M function invocations; 4 CPU-hours; 360 GB-hours memory; 200 projects; 100 deployments/day. **Personal/non-commercial use only** |

## Pick the hosting first — Pages vs Vercel

- **Commercial or shop use → Cloudflare Pages.** Static requests are free and unlimited, and there is no non-commercial restriction. This is the safe default for anything that sells, advertises, or takes payments.
- **Personal learning project → Vercel Hobby is fine** and very easy for Next.js. But Vercel's terms limit Hobby to personal/non-commercial use: ads, payments, affiliate links, or being paid to build/host the site all count as commercial and require Pro ($20/mo). Hobby also has no overage purchase — hit a limit and that feature typically waits ~30 days.
- Never put a commercial site on Vercel Hobby hoping nobody notices; deployments can be removed.

## Honest limits and traps

1. **Neon compute is the real ceiling.** 100 CU-hours at the smallest 0.25 CU size ≈ 400 hours — under 17 days always-on. Scale-to-zero after 5 idle minutes saves idle apps, but a busy app suspends compute when CU-hours or 5 GB egress run out, until the next cycle. Design for short queries and caching.
2. **Clerk counts retained users, not signups.** An MRU returns at least 24 hours after signing up, so 50,000 MRU is generous. Past it on Hobby you get a grace period, then must upgrade. MFA/passkeys need Pro from day one if you require them.
3. **Resend's daily cap bites first.** 100 emails/day, hard stop, no pay-as-you-go on Free. A launch-day signup spike over 100 verification emails fails. Plan email volume before launch; a custom domain needs DNS records (SPF/DKIM) you control.
4. **R2 is free-tier, not free-capped.** Past 10 GB / 1M / 10M ops it bills automatically and needs a payment method on file; there is no spending hard-stop. Set usage alerts, avoid list-in-a-loop code, and keep Infrequent Access off (no free allowance there). Storage rate rises to $0.0185/GB-month for subscriptions from 2027-01-01.
5. **Pages Functions are Workers.** Static is unlimited; dynamic routes share the 100,000/day Workers Free quota with only 10 ms CPU each — heavy parsing or image work does not fit.
6. **Free ≠ no domain cost.** A custom domain still costs registrar money (~$10/year); the free `*.pages.dev` / `*.vercel.app` subdomains cost nothing.
7. **Data safety:** free tiers are not backups. Export the Neon database regularly, keep user data exportable (Clerk allows full export on Hobby), and never store the only copy of anything in one free bucket.

## Suggested build order (no accounts until Ali approves each)

1. Static/front-end on Cloudflare Pages from a GitHub repo (500 builds/mo is plenty).
2. Neon project for Postgres; connection string goes in environment variables / secure vault — never in code, chat, or Git.
3. Clerk app for sign-in; publishable key in front-end env, secret key server-side only.
4. Resend with a verified domain for transactional email; respect 100/day.
5. R2 bucket only when files exceed Pages' 25 MiB/file limit — and only with billing alerts understood.
6. Vercel Hobby only for personal, non-commercial experiments.

## Safety rules

- Never paste API keys, database URLs, or tokens into chat, Git, or this skill. Use each provider's dashboard + secure credential storage.
- Create accounts only with Ali's explicit approval per service; verify Egypt availability and any card requirement first.
- Re-verify every limit on the official page at build time; reel numbers go stale (Clerk's free tier alone changed from 10,000 to 50,000 MRU in Feb 2026).

## Official sources (checked 2026-12-23)

- Cloudflare Pages limits: https://developers.cloudflare.com/pages/platform/limits
- Cloudflare R2 pricing: https://developers.cloudflare.com/r2/pricing/
- Neon free plan: https://neon.com/faqs/managed-postgres-databases-free-tier
- Clerk pricing: https://clerk.com/pricing
- Resend pricing: https://resend.com/pricing
- Vercel pricing: https://vercel.com/pricing
