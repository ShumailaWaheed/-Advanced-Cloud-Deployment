---
id: 004
title: Shorten phone in Clinicore thumbnail
stage: general
date: 2026-12-18
surface: agent
model: claude-opus-5-5
feature: none
branch: claude/kind-galileo-a7i838
user: shumailawaheed
command: none
labels: ["etsy", "thumbnail"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - etsy-thumbnail/Clinicore-Etsy-Thumbnail-2000x2000.png
tests:
 - visual check
---

## Prompt

kar den halka sa

## Response snapshot

Reduced the phone mockup height from 740px to 680px (ratio about 2.2, closer to a real phone), moved it down 20px, re-rendered and saved.

## Outcome

- ✅ Impact: phone looks more realistic
- 🧪 Tests: visual check
- 📁 Files: etsy-thumbnail/Clinicore-Etsy-Thumbnail-2000x2000.png
- 🔁 Next prompts: none
- 🧠 Reflection: n/a

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
