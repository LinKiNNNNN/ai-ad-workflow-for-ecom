### 4.7 Claymation

**What and when.** Handmade plasticine characters on a felt-and-cardboard set read as crafted, warm and nostalgic, which suits food, kids, gifting, sustainability and cozy brands. Google lists claymation among Omni's demonstrated styles and supports restyling an input video while keeping its motion ([DeepMind guide](https://deepmind.google/models/gemini-omni/prompt-guide/)). Community recipes from the Veo era say to open with "Stop-motion clay animation," name tactile defects such as thumbprints and stepped motion, lock the camera, give one action with a clear endpoint and ban smooth CGI motion ([Viralmint](https://viralmint.net/tools/veo-3-prompts/); per-claim attribution across these pages is approximate).

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Establishing miniature clay set | 6 s | Omni Ingredients (@ClayKitchen) |
| 2 | Clay character meets the problem | 6-8 s | Omni Ingredients (@ClayBaker) |
| 3 | Clay replica of the product arrives | 6 s | Omni Frames |
| 4 | Squash-and-stretch payoff gag | 6-8 s | Omni Ingredients |
| 5 | Real packshot composited on the clay set, CTA | 3-4 s | Nano Banana 3 still, text in post |

```text
CLAY STYLE (lead every prompt with it): Stop-motion clay animation. Handmade plasticine characters with visible thumbprints and tool marks, slightly lumpy edges, matte clay surfaces; miniature set built from felt, cardboard and painted wood; warm tungsten practical lamps, soft shadows, tabletop shallow depth of field. Movement is slightly stepped and jittery, like 12 frames per second. Medium shot, locked camera. Not photorealistic, no smooth CGI motion.

SHOT 4 (Omni Ingredients, 8 s; refs @ClayBaker, @ClayJamJar)
No subtitles, no captions, no on-screen text.
[CLAY STYLE]
@ClayBaker, a round clay baker in a flour-dusted apron, holds up a slice of clay toast topped with glossy red clay jam, @ClayJamJar beside him, and his eyes pop wide with delight.
Dialogue: @ClayBaker, warm and jolly, says: Fresh from the jar! [TRUE FACT, e.g. what is in it].
SFX: squishy clay sounds, a soft xylophone sting at the end. Music: none.
RULES: one continuous shot, locked camera, no on-screen text.
```

**Consistency, post, pitfalls.** For exact product geometry, film a phone clip of the real product in use and restyle it with an Omni edit ("Restyle this video as stop-motion clay animation with visible thumbprints and a felt set; keep the original motion, framing and product shape"), where uploaded-video editing is available. Fake true stop-motion cadence in post by conforming to 12 fps (in ffmpeg, `-vf "fps=12,fps=24"` keeps the stepped look at a 24 fps delivery), add faint exposure flicker and grain, and leave audio untouched. The model reverts to smooth CGI when the style appears late or once, and long multi-action prompts melt the clay. Don't name clay studios or their characters in prompts or copy.
