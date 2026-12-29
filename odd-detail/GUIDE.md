# The Odd Detail: how to make a video

Faceless vertical explainers (1080x1920, 30 fps, 21-35 s). One everyday thing, one surprising true fact.

## Script
- Open with "Wait!" then a surprising question. Short, punchy sentences, one per entry.
- One or two stressed words in CAPS. Twist: "Here's the odd detail." End on a question that invites comments.
- Sound sure and concrete. Every claim must be true: check each with at least two sources and record links in LOG.md. Drop a fact that cannot be confirmed.
- Topics: money, pricing, business and jiu-jitsu first, then movies/TV and everyday life. Follow what the numbers say. Never repeat a topic in LOG.md.
- No real characters, logos, brand clips or show clips. Nothing personal about the page owner.

## Look
- Flat cartoon, thick navy outlines, bright solid backgrounds with slow sunburst rays, new scene every line or two.
- Yellow #FFC93C, blue #8FD0FF, red #F0503C, cream #FFF6E3, navy #161D3A, green #2FA66A.
- Captions: flat navy or cream, no outline, one coloured key word. Small smiling characters.
- "THE ODD DETAIL" card on the twist, "COMMENT IT" button at the end, red progress bar (automatic).
- Keep key art between y=850 and y=1650 and away from the right edge, where app buttons sit.

## Build
1. `./setup.sh` once per machine.
2. Copy `episodes/gas-price` to `episodes/<name>`; edit:
   - `script.json`: `scene`, `say` (spoken), `caption` (`*word*` = coloured), `gap` seconds, `speed`, `gain`.
   - `spoken.json`: caption tokens spoken differently, e.g. `"$3.50.": "three fifty"`.
   - `scenes.js`: `BG` colour and `S` drawing function per scene. `t` = video time, `u` = scene time, `k` = when the scene's last line starts.
3. `./make.sh episodes/<name> stills`, look at `build/sheet.jpg`, fix overlaps and clipped text.
4. `./make.sh episodes/<name>`, compare the printed transcript with the script. Reword any line that is misheard (the voice slurs "So" at the start of a line).
5. Copy `build/video.mp4` to `videos/<name>.mp4`.

The voice is a fixed blend set in `audio.py`. Do not change it.
