---
name: open-source-alternatives
description: Choose among 10 open-source / source-available alternatives to paid SaaS — Supabase, NocoDB, Coolify, Twenty, Chatwoot, AFFiNE, n8n, Dify, Firecrawl, Steel Browser. Use when replacing Firebase/Airtable/Vercel/Salesforce/Intercom/Notion/Zapier/AI-platform/scraping/browser APIs for free, checking licenses, self-host cost, or cloud free limits. Verified 2026-12-23; re-verify before relying.
---

# Open-Source Alternatives — بدائل مجانية بصراحة

Original guide by Ali Zahran, inspired by a short social-media reel listing 10 tools, rewritten and verified against official repos/pricing on **2026-12-23**.

**Honest status: none of these is installed, self-hosted, or account-created for Kings Shop yet.** This is a checked map, not hands-on experience. No keyword comment was sent to get a list; repos below are the official public ones.

**الحالة بصراحة:** ولا أداة من دول متثبتة عندنا ولا عملنا حسابات. دي خريطة متحققة، مش تجربة عملية.

## The 10 at a glance

| Tool | Replaces | Official repo | License (core) | Cloud free | Self-host |
|---|---|---|---|---|---|
| Supabase | Firebase | github.com/supabase/supabase | Apache-2.0 | 2 active projects, 500MB DB/project, 50k MAU, 5GB egress, 1GB storage; pauses after 1 week idle, no auto backups | Free software, heavy: ~11 containers, plan 4 vCPU/8GB test floor |
| NocoDB | Airtable | github.com/nocodb/nocodb | Sustainable Use (source-available, internal/personal/non-commercial; not OSI) | 1,000 records, 1GB, 3 editors, 1,000 API calls/mo | Community free software, 1 Docker box; you pay server |
| Coolify | Vercel/Heroku | github.com/coollabsio/coolify | Apache-2.0 | Coolify Cloud from $5/mo (managed control plane; your servers still yours) | Free; docs 2 CPU/2GB/10GB, installer may want 30GB total/20GB free |
| Twenty | Salesforce/HubSpot | github.com/twentyhq/twenty | AGPL-3.0 core; paid licence for SSO/row-level | No free cloud; trial only, Pro from $9/user/mo yearly | Self-hosted Pro $0, community support |
| Chatwoot | Intercom/Zendesk | github.com/chatwoot/chatwoot | MIT outside `enterprise/`; enterprise folder separate licence | Hacker free: 2 agents, live chat only, 500 conv/mo, 30-day retention | Community free forever; Captain AI/SSO/SLA/audit are paid |
| AFFiNE | Notion+Miro | github.com/toeverything/AFFiNE | MIT editor/client; backend CE MPL-2.0 / EE source-available — read both LICENSE files | 10GB cloud, 3 members/workspace, 10MB/file, 7-day history, unlimited local | CE free up to ~10 seats/workspace per pricing; EE features paid $10/seat/mo |
| n8n | Zapier/Make | github.com/n8n-io/n8n | Sustainable Use (fair-code; `.ee` enterprise) | No free cloud; 14-day trial 1,000 executions, no card | Community free, unlimited workflows/executions; server is yours |
| Dify | AI app/RAG platform | github.com/langgenius/dify | Modified Apache-2.0: no multi-tenant SaaS, keep logo/copyright | Sandbox free: 200 message credits, 1 member, 5 apps, 50 docs/50MB | Community free, 1 workspace; min ~2 cores/4GiB RAM; model API costs separate |
| Firecrawl | Scraping API | github.com/firecrawl/firecrawl | AGPL-3.0 core; anti-bot Fire-engine cloud-only | 1,000 credits/mo, 2 concurrent, no card (1 credit/page, search 2/10 results) | Free software; modified network service triggers AGPL source disclosure |
| Steel Browser | Browserbase | github.com/steel-dev/steel-browser | Apache-2.0 | Launch $0 + $30 one-time credits (expire ~90d), 10 concurrent, 15-min sessions, $0.10/browser-hour after | Free Docker; proxies/CAPTCHA are paid usage on cloud |

## Map to Kings Shop needs (priority, free-first)

1. **Customer inbox first — Chatwoot.** Closest to real need: WhatsApp/Telegram/web chat in one inbox for Ali + Abdo. Start cloud Hacker free (live chat only, 2 agents) to learn, or self-host Community later when a server exists. Captain AI is paid — do not budget on it.
2. **Automation — n8n self-hosted Community.** Order alerts, price-watch glue, sheet/Telegram workflows. No execution quota self-hosted. Cloud trial only for a 14-day test; never build a dependency on trial.
3. **CRM — Twenty self-hosted.** Customers/orders pipeline replacing spreadsheets. AGPL is fine for internal use; do not resell it as a hosted CRM. No free cloud, so it waits for a server.
4. **Database — Supabase cloud free now, NocoDB for spreadsheet views.** Supabase free fits a small shop backend (500MB is plenty) if a weekly keep-alive avoids pausing and we export backups ourselves. NocoDB cloud free (1,000 records) is too small for catalogue; self-hosted NocoDB over existing Postgres is the Airtable-like admin view.
5. **Deploy — Coolify only when we already pay for a VPS.** It makes a cheap server feel like Vercel/Heroku and can host Twenty/Chatwoot/n8n/NocoDB together. Without a server it saves nothing; Cloud $5/mo still needs your own server.
6. **AI — Dify Sandbox free + Firecrawl free credits + Steel one-time credits.** Dify for a support/FAQ RAG prototype (200 credits is a test, not production). Firecrawl 1,000 credits/mo for supplier-page extraction tests. Steel $30 one-time for browser-agent experiments; sessions cap 15 min, CAPTCHA/proxy extras cost money.
7. **Notes — AFFiNE local/cloud free.** Shop SOPs/whiteboards, 10GB free. Read backend licence before any production self-host; local-first use is the safe free path.

## Traps — «مجاني» مش دايمًا مجاني

- **Server cost is the real price.** Self-hosted = free licence + VPS + domain + backups + updates + your time. One small VPS can host several, but Supabase self-host alone is heavy; do not stack all 10 on one tiny box.
- **Source-available ≠ open source.** NocoDB and n8n (Sustainable Use), Dify (modified Apache), AFFiNE backend, Chatwoot `enterprise/` restrict resale/multi-tenant/white-label use. Internal Kings Shop use is the safe zone; selling access to others needs a licence check first.
- **AGPL (Twenty, Firecrawl).** Internal use fine; modifying and serving to others over a network triggers source disclosure.
- **Free cloud ceilings bite:** Supabase pauses idle + no backups; Chatwoot free is live-chat-only/30-day retention; NocoDB 1,000 records; Dify 200 credits; Steel credits are one-time and expire; n8n/Twenty cloud have no permanent free tier.
- **AI/model costs are separate.** Dify/n8n/Chatwoot Captain need model API keys/credits; the platform being free does not make inference free.
- **Security when self-hosting:** these hold customer chats/orders — HTTPS, strong admin passwords/2FA where available, updates, off-server backups, firewall, never expose admin panels publicly without auth. A breached Chatwoot/Twenty leaks customer data.
- **No installs/accounts without Ali approval per tool**, Egypt availability + card requirement checked first, secrets in secure vault only — never chat/Git.

## Suggested order when Ali says go

1. Chatwoot Hacker free test (no server) → decide inbox fit.
2. Supabase free project for a non-critical shop tool + manual export routine.
3. Firecrawl free key for extraction tests within 1,000 credits/mo.
4. Only if a VPS is justified: Coolify → n8n + Twenty + Chatwoot Community + NocoDB on that one server, backups first.
5. Dify/Steel/AFFiNE as experiments, not dependencies.

## Official sources (checked 2026-12-23)

- Supabase: https://github.com/supabase/supabase · https://supabase.com/pricing
- NocoDB: https://github.com/nocodb/nocodb · https://nocodb.com/pricing
- Coolify: https://github.com/coollabsio/coolify · https://coolify.io/pricing
- Twenty: https://github.com/twentyhq/twenty · https://twenty.com/pricing
- Chatwoot: https://github.com/chatwoot/chatwoot · https://www.chatwoot.com/open-source
- AFFiNE: https://github.com/toeverything/AFFiNE · https://affine.pro/pricing
- n8n: https://github.com/n8n-io/n8n · https://n8n.io/pricing
- Dify: https://github.com/langgenius/dify · https://dify.ai/pricing
- Firecrawl: https://github.com/firecrawl/firecrawl · https://www.firecrawl.dev/pricing
- Steel: https://github.com/steel-dev/steel-browser · https://steel.dev/pricing
