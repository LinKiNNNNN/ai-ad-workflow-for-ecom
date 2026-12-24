### 4.15 2D animation (anime, storybook, flat cartoon)

**What and when.** Flat vector explainers dominate AI cartoon ads on Meta, alongside pencil line-art with one red product, flat mascots on neon, 1930s rubber-hose and TV-cartoon looks ([Ghostfeed](https://ghostfeed.ai/blog/2d-cartoon-ads-with-ai)). Omni officially demonstrates anime, watercolor and a "contemporary flat-media style" with neon colors, stipple shading and grainy gradients ([DeepMind guide](https://deepmind.google/models/gemini-omni/prompt-guide/)). 2D is cheap to iterate and explains mechanisms clearly, while painterly anime or storybook signals emotion. Describe traits, never studios: copying a general style is usually not infringement, but recreating specific characters is, and trading on a studio's name invites affiliation claims ([Federalist Society](https://fedsoc.org/commentary/fedsoc-blog/what-risk-does-your-business-face-for-creating-social-media-posts-in-the-studio-ghibli-style)).

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Hook scene, top fifth left empty for a question overlay | 5-6 s | Omni Ingredients (@Ben) |
| 2-3 | Problem scenes, one subject each | 5-6 s each | Omni Ingredients |
| 4 | Mechanism: flat icons and arrows | 5-6 s | Omni Text to Video or Veo Lite |
| 5 | Product scene | 5-6 s | Omni Ingredients (@Ben, @HeroBox) or Frames |
| 6 | Progress loop, icons added in post | 4-6 s | Veo Lite |
| 7 | End card | 3 s | Post |

```text
STYLE LIBRARY (pick one, paste verbatim):
FLAT VECTOR: 2D flat vector cartoon illustration, hand-drawn animation style, no 3D render, no gradients, no shading, thick even black outlines, flat color fills, plain pure white background, palette: mustard yellow, navy, coral red, black, white. Static camera.
PAINTERLY ANIME: 2D hand-painted anime look, soft watercolor backgrounds of rolling green hills and big cumulus clouds, warm afternoon light, wind in the grass, expressive large-eyed characters with clean line art, soft-edged cel shading, calm nostalgic mood.
STORYBOOK: hand-drawn children's-book illustration, gouache and colored-pencil texture on cream paper, visible paper grain, gentle limited animation, warm muted palette.
RUBBER-HOSE: 1930s rubber-hose cartoon, black-and-cream ink, bouncy loops, pie-cut eyes, white gloves, film grain and flicker.

SHOT 1 (Omni Ingredients, 6 s, 9:16; refs @Ben, @HeroBox)
No subtitles, no captions, no on-screen text.
[FLAT VECTOR] Keep the top fifth of the picture empty white.
@Ben stands at a small table, yawns and rubs his eyes, then notices @HeroBox on the table and tilts his head curiously. He never frowns. The table and box stay exactly where they are; the camera does not pan or follow.
SFX: a soft yawn, a curious hm. Music: none. Static camera, one continuous shot with no cut.
```

**Consistency, post, pitfalls.** Lock one character picture and one product picture into every scene, repeat "2D, no 3D render" in every prompt, keep one subject per scene, and finalize close-ups at 720p or a carefully checked upscale ([Ghostfeed](https://ghostfeed.ai/blog/2d-cartoon-ads-with-ai)). Add brand fonts, claims, 2-4 word captions and progress icons in post. Never write "Ghibli", "Disney", "Pixar", "Miyazaki" or show names in prompts or copy, and never reproduce recognizable characters or signature creatures.
