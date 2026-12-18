---
id: 003
title: Clinicore thumbnail precise reference match
stage: general
date: 2026-12-18
surface: agent
model: claude-opus-5-5
feature: none
branch: claude/kind-galileo-a7i838
user: shumailawaheed
command: none
labels: ["etsy", "thumbnail", "redesign"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - etsy-thumbnail/Clinicore-Etsy-Thumbnail-2000x2000.png
tests:
 - side-by-side comparison with reference; overlap crops at bottom
---

## Prompt

no abhi b same nh hai ahey se analyze karen reffrece

## Response snapshot

Measured the reference pixel-by-pixel against the render and rebuilt: larger wordmark and logo (cross + outlined heart + ECG + swoosh), device frames resized to the reference's aspect ratios (laptop ~1.41, tablet ~1.24, phone ~2.4) with fresh screenshots captured at matching viewports, silver device rims, circles resized/repositioned with radial gradients, thinner 96px bottom pill, dark tagline on cream, and green waves coming from both bottom corners kept clear of all text. Verified with side-by-side and close-up crops.

## Outcome

- ✅ Impact: thumbnail now matches reference layout
- 🧪 Tests: visual comparisons
- 📁 Files: etsy-thumbnail/Clinicore-Etsy-Thumbnail-2000x2000.png
- 🔁 Next prompts: gallery images
- 🧠 Reflection: measure reference coordinates first instead of eyeballing

## Evaluation notes (flywheel)

- Failure modes observed: zoomed-in viewports broke the app's responsive layout, so reverted to the larger captures
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
