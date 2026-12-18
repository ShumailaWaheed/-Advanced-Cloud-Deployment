---
id: 007
title: Clinicore annotated slides 3 and 4
stage: general
date: 2026-12-18
surface: agent
model: claude-opus-5-5
feature: none
branch: claude/kind-galileo-a7i838
user: shumailawaheed
command: none
labels: ["etsy", "mockups", "gallery", "annotations"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - etsy-thumbnail/gallery/03-Command-Center-explained.png
 - etsy-thumbnail/gallery/04-Never-miss-an-expiry.png
 - etsy-thumbnail/gallery/03-alt-Log-once-flow.png (renamed from 03-Log-once-updates-everywhere.png)
tests:
 - visual check of renders
---

## Prompt

3/4 banane arrow guide k sath but  design thora change karen

## Response snapshot

Built two annotated slides with a changed design versus the Shopkeep reference: dark-green browser-chrome frames with dots and a URL pill, kicker inside an outlined pill, callout cards with a green left stripe and numbered circles, coral dashed boxes placed from the app's real element positions, and elbow arrows with numbered coral badges. Slide 3 explains the Command Center (monitor, vitals, KPI cards, needs attention); slide 4 explains Expiry & Lots (value at risk, expiry filters, use-first lots, recall/dispose) plus pills for the print report, waste log and recall list. The earlier flow slide was kept as 03-alt.

## Outcome

- ✅ Impact: 2 annotated gallery slides ready for review
- 🧪 Tests: visual check
- 📁 Files: see above
- 🔁 Next prompts: slides 5-10
- 🧠 Reflection: placing boxes from DOM bounding boxes keeps them exact

## Evaluation notes (flywheel)

- Failure modes observed: number badges covered UI at first; moved outside boxes
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
