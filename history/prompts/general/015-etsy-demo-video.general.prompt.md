---
id: 015
title: Build Etsy listing demo video
stage: general
date: 2026-12-18
surface: agent
model: claude-opus-5-5
feature: none
branch: claude/kind-galileo-a7i838
user: shumailawaheed
command: none
labels: ["etsy","video","clinicore","playwright","ffmpeg"]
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

Make the video

## Response snapshot

Built a silent 14.9s, 1080x1080 H.264 MP4 (3.6 MB) of the real Clinicore app with sample data. The app runs in an iframe on a cream stage that matches the slide style (kicker pill, Fraunces captions with mint italic words, thin black frame, animated cursor with a click ripple). Playwright drives the app and frames are captured with the CDP screencast at ~38fps, then encoded with ffmpeg. Scenes: Command Center; Temp Log, where typing 9.1°C into Log reading shows the out-of-range warning under a zoom-in; Expiry & Lots, zooming to the "Use first" badges; theme cycle pine, plum, navy, wine, then dark; phone mockup sliding in and scrolling; end card with the logo and "Instant download · Opens in any browser".

## Outcome

- ✅ Impact: Etsy-ready listing video (5–15s, silent, <100MB)
- 🧪 Tests: duration and keyframes verified
- 📁 Files: video added to the listing folder and zip, recording sources saved
- 🔁 Next prompts: listing title, description and tags
- 🧠 Reflection: iframe on a local HTTP server kept the app same-origin, so it could be driven and zoomed with captions
