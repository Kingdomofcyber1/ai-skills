---
name: security-audit
description: Defensive security audit of our own codebase (Kings Shop website/bot) adapted from Cloudflare's security-audit-skill (MIT). Use for security questions, diff reviews, threat models, or a full audit of code we own/are authorized to test. Never run against other people's systems. Verified 2026-12-23; re-verify upstream before relying.
---

# Security Audit — مراجعة أمنية دفاعية لكودنا إحنا بس

Adapted summary by Ali Zahran / Kings Shop, learned from **Cloudflare `security-audit-skill`**
(https://github.com/cloudflare/security-audit-skill, **MIT License, Copyright (c) 2025-2026
Cloudflare, Inc.** — full MIT text must accompany any substantial copy of upstream material;
this file is an original adaptation, not a copy). Upstream HEAD checked 2026-12-23:
`ff8913ca900023b4b50b7d0db54fb9c321d7d29f`. Fork via GitHub connector failed 403
(Resource not accessible by integration) — fork from the GitHub website if wanted; nothing deleted.

**Honest status: upstream skill NOT installed/run here yet.** No audit of Kings Shop has been
run with it. This is the checked method + our plan. Upstream needs a coding agent with
sub-agents, Node.js 18+, git, and (strongly recommended) a disposable container/VM.

## What it is

A coding-agent skill that turns the agent into a security auditor of a codebase you own:
it maps trust boundaries, hunts by attack class, gives every finding an independent second
check (the checker is never the finder), and reports attacker path → missing control →
impact → smallest fix. Findings are strong leads from reading code, **not proof** — the
default audit executes no code. Confirm before acting.

## Choose the workflow (upstream design)

| Workflow | When | Agents / cost (upstream measured, medium effort) |
|---|---|---|
| Guidance | Security question / focused review | 1 agent, minutes, no files |
| Diff review | One change / PR / branch, in CI | 1 agent, minutes; baseline stops re-reporting known defects |
| Full audit (unit review) | Whole codebase, default | ~1 read-only reviewer per ~12 files + second check (1 per 10 findings) + cross-unit pass. Small repo 20–40 min; medium 1–2.5 h, **$17–51 model cost** measured by Cloudflare |
| Six-phase audit | Deep, sandboxed reproduction, coverage ledger | 120–150 agents, 6–9 h, several × full-audit cost |

Add-ons: second unit pass (coverage), lifecycle pass (sessions/tokens/states), dependency
check (sends public package names+versions to OSV — ask owner first), entry-point pass,
variant search, history lens. Two runs find different defects: one run ≈ half of what
repeated runs find together.

## Core rules we keep

1. **Own code only.** Audit only repositories/systems we own or have explicit written
   authorization for. Never probe deployed endpoints, other users' data, or live services.
2. **Container/VM, read-only mount, one writable output dir, no home directory, network
   only to the model provider.** Start the agent outside the target repo so it doesn't load
   the repo's own agent instructions.
3. **No target code execution** outside an OS-enforced sandbox (no network, sanitized env,
   read-only target, resource limits). Without it, findings stay `needs_validation`.
4. **Severity = likelihood × impact** on a real trust boundary. Defense-in-depth gaps are
   hardening notes, not vulnerabilities. Conditional findings state the outside fact they need.
5. **Independent second check** of every finding; refuted findings listed with reasons.
6. **Reports/baselines stay private** — they list unfixed defects. Never publish them,
   never put customer data/secrets in prompts, reports, or Git.
7. **Ask before**: starting many agents (state count/time/cost), sending package names to
   OSV, fetching dependency source. Code goes only to the model provider.

## Honest model costs — «مجاني» مش مجاني

- Skill itself: MIT, $0. **Model usage is the real price**: Cloudflare measured
  $17–51 and 1–2.5 h for a medium full audit at medium effort; six-phase several times more.
- Kings Shop rule: **no paid audit run without Ali's explicit approval of the estimate.**
  Free path = guidance mode + diff review on small changes inside existing Muse usage,
  scoped unit review of the highest-risk files first, medium effort, one pass, then decide.
- Never burn free credits/quota silently: state agents, model, time, and expected cost first.

## Kings Shop audit plan (prepared, not run)

Targets we own: website (`~/workspace/kings-shop-website-v2/`, static GitHub Pages) and
Telegram bot (`~/workspace/custom-connectors/custom.telegram/`, `kings_shop_bot.py` ~54k lines).

1. **Threat model first (1 agent, cheap):** attackers = fake customers, payment-proof
   forgers, scrapers, account-takeover attempts; assets = customer data, wallet balances,
   catalogue/prices, owner controls, supplier info (never leak), bot token/session.
   Properties: only Ali confirms payment; one discount/order; no below-cost sale;
   customer names/numbers never public; secrets never in Git/chat.
2. **Diff review on every bot change** (1 agent): payment proof, wallet/discount,
   Steam credential handling, owner callbacks, catalogue writes — the money paths.
3. **Scoped unit review, highest risk first:** payment-proof verification, order/wallet/
   discount logic, Steam direct-purchase credential flow, owner panel callbacks,
   website catalogue sync + search (XSS/injection in product data), dependency lockfiles.
   Estimate agents/cost and get Ali approval before a full-repo run (bot is large).
4. **Dependency check** only after Ali approves sending public package names to OSV.
5. **Fix loop:** confirmed → smallest fix → test → diff-review the fix → update baseline.
   Private report in `hidden_files/`, summary to Ali in Arabic, no public disclosure of
   unfixed defects.
6. **Never**: run against suppliers/competitors/platforms, comment-keyword funnels,
   install upstream scripts without disclosing repo/licence/security/free limits first
   (Ali's GitHub rule, 2026-12-23), or execute target code unsandboxed.

## Sources (checked 2026-12-23)

- Upstream: https://github.com/cloudflare/security-audit-skill (MIT)
- Blog: https://blog.cloudflare.com/build-your-own-vulnerability-harness
- Licence: MIT, Copyright (c) 2025-2026 Cloudflare, Inc. — keep notice with any copy.
