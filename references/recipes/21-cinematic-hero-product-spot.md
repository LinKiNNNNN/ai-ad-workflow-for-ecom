### 4.21 Cinematic hero product spot

**What and when.** The luxury, beverage, perfume, cosmetics or tech spot: macro textures, slow orbits, splashes, a final packshot. The Hero Frame Anchor method treats one clean packshot as ground truth, prompts only what changes, limits turns to about 10-25 degrees and push-ins to about 5% over 5 s, and lays out a 15 s spot as hook reveal 0-2 s, macro proof 2-6 s, lifestyle 6-11 s and end-card hold 11-15 s ([Imaginary](https://www.imaginary.app/blog/product-video-consistency-in-veo3gen-the-hero-frame-anchor-workflow-for-clean-ad)). Liquids such as honey, coffee and chocolate render well, but splashes can intersect or deform the product at the peak ([MotionPromptLab](https://motionpromptlab.com/veo-product-splash/)).

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Atmosphere, product not yet shown | 2-4 s | Omni Text to Video |
| 2-4 | Macro and slow-motion proof beats | 4-6 s each | Omni Frames from Nano Banana 3 keyframes |
| 5 | Lifestyle moment | 5 s | Omni Ingredients |
| 6 | Packshot hold | 4 s | Real render or photo with parallax in post |

```text
HERO STYLE: High-end commercial cinematography: pristine product rendering, precise controlled lighting with clean held highlights, glossy contemporary color grade, shallow depth of field, immaculate surfaces. Not documentary, not gritty, not animated.

MACRO BEAT (Omni Frames, 6 s, 16:9; first frame = hero keyframe on black stone)
No subtitles, no captions, no on-screen text.
Slow 20-degree orbit around the glass perfume bottle on black stone while a thin ribbon of mist drifts behind it, never touching the glass. Hard rim light traces the bottle's edges. SFX: a soft airy whoosh, then a low bass hit as the orbit settles. Music: none. Product shape, proportions, logo and label unchanged; no new objects, no added text.
```

**Consistency, post, pitfalls.** Use "locked-off" for pours ([NemoVideo](https://www.nemovideo.com/blog/ai-video-workflows/google-flow-ai-prompts)), restate the material ("matte, low specular") when color or finish drifts, and rebuild the hero frame with softer highlights if reflections misbehave. Lay licensed music in the edit. The end card should be the real product photo or render, not a generated one.
