### 4.19 UGC creator testimonial

> A close relative of this format has been made for real. Read `references/recipes/30-ugc-host-over-b-roll.md` first, and `references/product-consistency.md` for every shot with the product.

**What and when.** A handheld vertical "creator" talks into a phone in a real-looking home, often holding the product; the pipeline stages the real product in a person-holding still with Nano Banana, then animates it, describing only the movement and the line ([Oakgen summary](https://oakgen.ai/youtube-summaries/automating-ugc-video-ads-with-ai-agents-veo-3-1-and-sora-2-AYsg5gAMWyo)). Realism comes from capture cues: open with "A selfie video of", keep the arm in frame, add grain and natural glances ([Replicate](https://replicate.com/blog/using-and-prompting-veo-3)), and avoid studio lighting and perfect composition ([Luma](https://lumalabs.ai/news/ugc-style-ai-video-prompts)). This is also the format with the most legal exposure (Section 5): use an AI presenter clearly framed as a brand spokesperson saying only substantiated facts, or dramatize a real customer's verbatim, consented review.

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Hook selfie close-up | 3-6 s | Omni Frames from a Nano Banana 3 keyframe, or Ingredients |
| 2 | The problem line | 6 s | Omni Ingredients (@Ava, @Voice:Ava) |
| 3 | Product-in-use close-up | 6 s | Omni Frames (keyframe composited from @HeroBottle) |
| 4 | Reaction or demo | 6 s | Omni Ingredients |
| 5 | CTA; end card in post | 4 s | Omni Ingredients plus post |

```text
UGC STYLE: Authentic user-generated style: a selfie video filmed on a phone held at arm's length with the arm visible, slight handheld shake, natural smartphone zoom, slightly askew framing, natural window light, real unpolished surfaces, light grain. Not commercial-glossy, not studio-lit. One continuous shot.

SHOT 2 (Omni Ingredients, 8 s, 9:16; refs @Ava, @AvaBathroom, @HeroBottle)
No subtitles, no captions, no on-screen text.
[UGC STYLE] @Ava, late 40s, holds @HeroBottle still beside her chin, label facing the lens, fingers behind it, glances off-camera, then back to the lens.
Dialogue: @Ava, casual and upbeat, says: I'm an AI presenter, so here are just the facts. [TRUE FACT 1]. [TRUE FACT 2].
Ambient: bathroom fan hum, distant street. Music: none. [PRODUCT LOCK] No on-screen text.
```

**Real people and real rooms, not polish.** Say how it was filmed: an ordinary phone photo by a window. Place the skin detail: pores on the nose and cheeks, fine lines at the eyes, uneven tone, a few loose hairs. For ages 40 to 60 say the true age and put the lines where they belong. Leave out photorealistic, 4K, ultra-detailed, flawless and sharp focus: they push toward plastic ([smixs, CC-BY-4.0](https://github.com/smixs/visual-skills/blob/HEAD/image/references/de-slop.md)). (Trial)

**Shot sizes.** Hook chest up, product hand close-up, application close-up, result line chest up. Make each as its own still from one master.

**Hook and pace, to test.** Name the reason to keep watching and the exact shot that pays it off. The first frame is already a finished picture, and the first word is not buried under a sound. For a talking-head ad, one public audit used cutaways for at most a quarter of the time and no more than 3 a minute ([ghost-editor](https://github.com/kurbaitaev/ghost-editor/blob/HEAD/scripts/broll_qa.py)). Our Ad 1 format used far more, so treat it as a style choice, not a rule.

**Consistency, post, pitfalls.** Check product-in-hand realism every take: hand occlusion, finger count and label legibility ([Alici.ai](https://alici.ai/blog/nano-banana-pro-ai-ugc-ads-2026)). Add native captions and jump cuts, and the AI label. Even "three things I like about this" is out, because the AI person likes nothing. Sunscreen is regulated as a drug in the US, so its claims must match the approved label. An AI person saying "I tried this and it changed my life" presents a testimonial from someone who doesn't exist, which the FTC rule prohibits whatever the label says.
