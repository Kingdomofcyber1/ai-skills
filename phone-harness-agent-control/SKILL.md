---
name: phone-harness-agent-control
description: Let an AI agent see and control a real phone with Phone Harness — tap, type, scroll, open apps. iPhone via Mac iPhone Mirroring, Android via adb (USB/Wi-Fi), or hosted cloud phones. Use only when a task truly needs the user's phone, with the safety gates below.
---

# Phone Harness — Agent Phone Control

> Learned 2026-12-20 from a Facebook reel about **phone-harness** (https://github.com/phone-harness/phone-harness, MIT license, ~7.6k stars when checked). This is our own write-up of the method with credit to the project; we did not install or run it. Always re-check the repo's README/install docs and license before any real use — versions and terms change.

## What it does
Gives a coding agent (Claude Code, Codex, etc.) hands on a **real phone**: read the screen (OCR / accessibility tree / screenshot), tap, swipe, type, open apps — no jailbreak, no Xcode, nothing installed on the phone itself.
- **iPhone:** through the macOS **iPhone Mirroring** window (macOS 15+, iOS 18+), needs Accessibility + Screen Recording permission on the Mac.
- **Android:** over **adb** (USB or Wi-Fi debugging) from macOS/Linux/Windows.
- **Cloud phones (paid):** hosted Android/iPhone from Phone Harness Cloud (per-minute/subscription + deposits) — paid service, free-first rule applies; never sign up or pay without Ali's explicit approval.

## How it works (summary)
Install the CLI on the computer (`uv tool install phone-harness` per their docs — read install.md first, never run blind installers), register its skill with the agent, connect the phone, then the agent drives it with helpers like `open_app()`, `tap_text()`, `type_text()`, `screen()`. `phone-harness doctor` checks setup. Limits: no multi-touch, no camera/Face ID flows, DRM video is black, OCR sees text not icons, unlocking pauses mirroring.

## ⚠️ Safety — full phone control means full risk
This is effectively handing the agent the unlocked phone: messages, photos, banking apps, authenticator/2FA, saved logins, payment apps. Rules, no exceptions:
1. **Ali connects the phone himself** (pairing, USB-debugging Allow, mirroring) — the project's own docs say connecting is always the user's job.
2. **Never type or ask for passwords, PINs, or OTP/2FA codes in chat.** The harness itself never types a PIN; keep it that way. If a screen asks for a secret, stop and hand back to Ali.
3. **Confirm before anything irreversible or outward:** sending messages, payments/purchases, deleting, posting, changing settings, granting permissions. Show exactly what will happen and wait for Ali's yes.
4. **Stay in scope:** only the app/task Ali named. No browsing other apps, chats, photos, or notifications "to look around". Screenshots may contain private data — never share/upload them anywhere.
5. **Prefer safer routes first:** official APIs/connectors, the app's web version, or Ali tapping himself. Phone control is the last resort, session-by-session, and disconnect when done (revoke USB debugging / stop mirroring if Ali wants).
6. **Cloud phones = someone else's hardware:** never log personal/banking accounts into a hosted phone. Paid plans/deposits need Ali's explicit approval first.
7. **Telemetry:** the CLI has usage telemetry (can be disabled: `phone-harness config set telemetry false`) — turn it off before first use.

## Kings Shop / Ali limits
Free-first: local Android-over-adb route only unless Ali approves paid cloud. No supplier/customer messages, payments, or account changes from the phone without Ali's explicit go-ahead for that exact action. Customer privacy first — never expose customer names/numbers seen on screen. Halal, honest use only.
