# The Odd Detail: how to make a video

Faceless vertical explainers (1080x1920, 30 fps, usually 21-30 s; see Money for the weekly longer one). One everyday thing, one surprising true fact.

## Script
- ALWAYS open with "Wait!" as its own line, then a surprising question or claim (owner's decision, 2027-01-01). Short, punchy sentences, one per entry.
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

The voice is a fixed blend set in `audio.py`. Do not swap it. The owner wants it exciting: `LIVELY` widens its rises and falls, and scripts should use exclamation marks, quick reactions ("Nope!", "BAM!"), stressed words in CAPS and speeds of about 1.08-1.18.

## Money
Goal: qualify for payouts on TikTok, YouTube and Instagram. Rules checked 2026-12-29; recheck the official pages monthly.
- TikTok Creator Rewards: 18+, 10,000 followers, 100,000 views in 30 days, personal account, original videos of at least one minute. https://www.tiktok.com/creator-academy/article/creator-rewards-program
- YouTube bars channels whose videos feel interchangeable or mass-produced from a template, AI-made or not. AI use itself is allowed. https://support.google.com/youtube/answer/1311392
- Instagram: thresholds vary by feature and sources conflict. Check the account's own dashboard.

What that means for every video:
- Make it clearly its own: new drawings, a different structure or visual idea from the last three, and a real point of view or explanation, not just a fact read aloud. Every video opens with "Wait!", so vary the line right after it.
- One video a week (Wednesday) runs 61-75 s, so it can count on TikTok. It needs enough story to hold attention. Compare its watch time with the short ones; stop the test if it clearly loses people.
- Always label as AI-generated. Never buy followers or views, or use engagement tricks.
