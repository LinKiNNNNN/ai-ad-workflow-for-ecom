### 4.4 1980s drama style (retro VHS)

**What and when.** A 1980s soap opera or TV commercial pastiche: grain, tracking lines, pastel and teal, over-acted melodrama, then a product punchline. It interrupts the feed because it doesn't look like a 2026 ad, and it suits nostalgic 35-55 year-old buyers and comedy brands. Name a specific year and format rather than "retro", name the artifacts (scan lines, tracking, chroma bleed, head-switching noise), lock era props, and keep background labels unreadable ([media.io](https://www.media.io/ai-prompts/vhs-video-prompts.html)); Google's own retro example asks for a look "shot as if on 1980s color film, slightly grainy" ([Cloud guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)).

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Cold open: heroine gasps, organ sting | 6-8 s | Omni Ingredients (@Linda, @LivingRoom80s) |
| 2 | Partner in doorway holding the product, accusation two-shot | 10 s | Omni Ingredients (@Linda, @Richard, @HeroProduct) |
| 3 | Punchline: the product is the "secret" | 8 s | Omni Ingredients |
| 4 | 1986 pack shot on rotating pedestal, announcer | 6-8 s | Omni Frames from a Nano Banana 3 keyframe (Veo Lite if silent) |
| 5 | Chrome logo and offer card | 3 s | Post |

```text
VHS STYLE (append last): 1985 American daytime TV, shot on broadcast videotape and dubbed to consumer VHS. Soft focus, warm diffused tungsten key light, blooming highlights, saturated pastel and teal palette, slight chroma bleed on reds, faint horizontal tracking lines, brief head-switching noise along the bottom edge, light tape grain. Set and wardrobe strictly 1985: shoulder pads, permed hair, wood-panel walls, CRT television, corded phone. No smartphones, no modern logos, all background labels unreadable. Slightly compressed mono TV sound, faint tape hiss. Keep subjects centered for a 4:3 crop.

SHOT 2 (Omni Ingredients, 10 s, 16:9)
No subtitles, no captions, no on-screen text.
REFERENCES: @Linda is the heroine. @Richard is her husband. @HeroProduct is the bottle.
Set: 1985 living room, wood-panel walls, floral sofa, CRT television, corded phone.
Slow push-in on a single two-shot: @Linda at a rain-streaked window in the foreground, @Richard in the doorway behind her holding @HeroProduct with the label toward camera.
Dialogue: @Linda, trembling and breathy, says: Richard. You hid the [PRODUCT]?
@Richard, deep and grave, says: Linda. I can explain.
SFX: dramatic organ sting under the gasp. Music: none.
[PRODUCT LOCK] [VHS STYLE]
```

**Consistency, post, pitfalls.** Build one cast sheet per character and one set plate, and generate everything at 16:9 with subjects centered so a single 4:3 pillarbox crop works; Flow only outputs 16:9 and 9:16 ([Flow Help: models](https://support.google.com/flow/answer/16352836?hl=en)). Keep in-model artifacts "faint" and add heavier VHS damage in post only on shots where the product isn't the focus, so the pack stays legible. For Reels, place the 4:3 frame inside 9:16 with a tape-label header. Don't parody a real 1980s show or brand by name.
