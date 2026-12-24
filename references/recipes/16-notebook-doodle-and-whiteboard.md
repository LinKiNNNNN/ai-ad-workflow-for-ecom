### 4.16 Notebook, doodle and whiteboard

**What and when.** Ballpoint doodles on lined paper or marker sketches on a whiteboard feel personal and turn "3 reasons why" or mechanism stories into a process the viewer watches unfold; making the product the only colored element echoes a live pencil-line ad on Meta ([Ghostfeed](https://ghostfeed.ai/blog/2d-cartoon-ads-with-ai)). Omni can restyle footage as "a graphite pencil sketch on textured paper" ([DeepMind guide](https://deepmind.google/models/gemini-omni/prompt-guide/)), and the blank-page-to-finished-doodle reveal works best with first and last frames plus a style-lock clause ([veo3ai drawing guide](https://www.veo3ai.io/blog/veo-3-turn-drawing-into-video-2026)).

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Overhead notebook, hand starts a sad stick figure | 6-8 s | Omni Text to Video or Veo Lite |
| 2 | Problem doodle completes | 6 s | Omni Frames (start blank page, end finished doodle) |
| 3 | "Why" doodles, one drawing per beat | 6 s each | Omni Frames |
| 4 | Product drawn in red, or real packshot slid in | 6 s | Omni Frames or Ingredients (@HeroPack) |
| 5 | Closing doodle: the product in a daily routine, no promised result | 6 s | Omni Frames |
| 6 | Headline writes on, CTA | 3 s | Post |

```text
NOTEBOOK STYLE: Top-down overhead shot of an open spiral notebook with lined paper on a wooden desk, soft window daylight, a real hand holding a blue ballpoint pen. Simple doodles in blue ballpoint ink: stick figures, arrows, hearts, small icons, imperfect wobbly lines, slight ink pressure variation, visible paper texture. Only the product is drawn in red ink. Locked-off overhead camera. Maintain the original art style, linework, proportions and color palette. No written words, no letters on the page.

SHOT 2 (Omni Frames, 6 s; start = blank page still, end = finished doodle still)
No subtitles, no captions, no on-screen text.
[NOTEBOOK STYLE]
Starting from the blank page, the hand draws a tired stick figure slumped at a tiny desk, adds three big coffee cups beside it and scribbled storm clouds above its head, ending exactly on the final frame. The pen lifts away at the end.
SFX: pen scratching on paper, a page rustle. Music: none. One continuous shot, no jump cuts.
VO IN POST: Three p.m. Third coffee. Sound familiar?
```

**Consistency, post, pitfalls.** A synthetic narrator must not speak as a past customer ("this was me"). For supplements, drop the tired-to-energetic story unless you can prove it. AI handwriting turns into pseudo-letters, so prompt "no words or letters" and add every headline as a write-on text layer or SVG stroke animation in the editor, one drawing per narration beat ([iart-ai whiteboard skill](https://github.com/iart-ai/explainer-video-skills/blob/main/skills/whiteboard-animation/SKILL.md)). Close-up hands can gain fingers; keep the hand partly out of frame or rely on the Frames route. Drawing order isn't controllable in pure text-to-video. A whiteboard variant swaps in "front-on locked shot of a clean whiteboard, a hand with a black dry-erase marker, marker squeaks."
