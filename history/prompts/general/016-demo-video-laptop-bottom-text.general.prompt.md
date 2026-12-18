---
id: 016
title: Demo video laptop mockup and bottom text
stage: general
date: 2026-12-18
surface: agent
model: claude-opus-5-5
feature: none
branch: claude/kind-galileo-a7i838
user: shumailawaheed
command: none
labels: ["etsy","video","clinicore"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - etsy-thumbnail/Clinicore-Etsy-Demo-Video.mp4
 - etsy-thumbnail/Clinicore-Etsy-Listing-Images/11-Demo-Video-15s.mp4
 - etsy-thumbnail/Clinicore-Etsy-Listing-Images.zip
 - etsy-thumbnail/video-src/stage.html
 - etsy-thumbnail/video-src/rec.js
tests:
 - ffprobe duration 14.9s; keyframe contact sheet visually checked
---

## Prompt

Good bus isko laptop bana den r buttom pe kuch add kar den text

## Response snapshot

The app window in the video is now a laptop mockup: a dark bezel with a silver base and notch, matching the slides. A dark pill strip at the bottom stays on screen the whole time: ✓ Instant download | ✓ Mac, PC & phone | ✓ Data stays on your device. In the phone scene the laptop slides slightly left and the phone slides in from the right beside it. Re-recorded and re-encoded: 14.9s, 1080x1080, silent, 3.4 MB.

## Outcome

- ✅ Impact: Video looks like a product mockup, with persistent key benefits
- 🧪 Tests: keyframes verified, no overlaps
- 📁 Files: video replaced in both locations, zip rebuilt
- 🔁 Next prompts: listing title, description and tags
- 🧠 Reflection: keeping the laptop on screen in the phone scene shows both devices together
