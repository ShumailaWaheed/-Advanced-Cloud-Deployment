---
id: 001
title: Clinicore Etsy listing thumbnail
stage: general
date: 2026-12-18
surface: agent
model: claude-opus-5-5
feature: none
branch: claude/kind-galileo-a7i838
user: shumailawaheed
command: none
labels: ["etsy", "thumbnail", "mockup", "clinicore"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - etsy-thumbnail/Clinicore-Etsy-Thumbnail-2000x2000.png
tests:
 - visual check of rendered PNG
---

## Prompt

@"/root/.claude/uploads/426c8b76-4bbd-522d-8d82-71143e3028a0/6d8f700c-Clinicore.html" @"/root/.claude/uploads/426c8b76-4bbd-522d-8d82-71143e3028a0/c3fe8f2b-Clinicore-Demo.html" iska etsy listingk lye acha sa professioanl thumnail banaen

## Response snapshot

Captured real screenshots of the Clinicore app (sample data loaded) at laptop, tablet and phone sizes with Playwright, then composed a 2000x2000 hero thumbnail following the web-planner-mockups Hero layout: kicker, serif "Clinicore / Clinic Operations Hub" headline, module subtitle, staggered laptop+tablet+phone mockup, "New 2026 Edition" pill, three circle badges (12 Modules, Light & Dark Mode, No Monthly Fees), and an "Instant Download · Opens in Any Browser" bottom pill. Colours from the product's own pine/mint/coral palette.

## Outcome

- ✅ Impact: Etsy hero thumbnail PNG delivered
- 🧪 Tests: visual review of render
- 📁 Files: etsy-thumbnail/Clinicore-Etsy-Thumbnail-2000x2000.png
- 🔁 Next prompts: remaining gallery images (features, what's included, how-it-works)
- 🧠 Reflection: real app screenshots beat illustrated mockups for trust

## Evaluation notes (flywheel)

- Failure modes observed: full version starts empty; needed Settings > Load sample data
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): 4:3 crop variant for Etsy search grid
