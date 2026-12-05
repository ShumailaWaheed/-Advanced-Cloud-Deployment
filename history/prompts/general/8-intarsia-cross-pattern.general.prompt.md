---
id: 8
title: Intarsia Cross Pattern
stage: general
date: 2026-12-05
surface: agent
model: claude-opus-5-5
feature: none
branch: claude/cool-gauss-syczzp
user: shumailawaheed
command: none
labels: ["intarsia","woodworking","pattern","svg","pdf"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - intarsia-cross/cross_intarsia_pattern_fullsize.svg
 - intarsia-cross/cross_intarsia_pattern_11x17.pdf
 - intarsia-cross/cross_intarsia_pattern_letter_tiled.pdf
 - intarsia-cross/cross_intarsia_color_guide.svg
 - intarsia-cross/cross_intarsia_color_guide.png
 - intarsia-cross/cross_intarsia_pattern_preview.png
 - intarsia-cross/source/gen.py
 - intarsia-cross/source/final.py
tests:
 - Visual check of rendered pattern, color guide and tiled page
---

## Prompt

[image: flared wooden cross made of walnut, cherry and maple with two flowing maple ribbons]
craete intarsia pattern

## Response snapshot

Designed an original 12-piece "Flowing Ribbon Cross" intarsia pattern (9.37" x 14") inspired by the photo: walnut background, cherry center, two maple ribbons. Generated full-size SVG, 11x17 PDF, letter-size tiled PDF (color guide + 4 tiles with 1" check square), and a color/wood guide with thickness, grain arrows and build notes. Geometry produced with shapely from bezier cut lines.

## Outcome

- ✅ Impact: Printable intarsia pattern ready for cutting
- 🧪 Tests: Visual inspection of rendered PNGs/PDF pages
- 📁 Files: intarsia-cross/ (6 outputs + 2 source scripts)
- 🔁 Next prompts: resize, change piece count, swap woods
- 🧠 Reflection: Splitting the outline by cut curves keeps pieces gap-free

## Evaluation notes (flywheel)

- Failure modes observed: early cut lines made thin slivers near inner corners; fixed by moving curves and adding seams
- Graders run and results (PASS/FAIL): none
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): offer a 10" and 18" size option
