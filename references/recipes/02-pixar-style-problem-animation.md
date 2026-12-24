### 4.2 Pixar-style problem animation (3D characters act out a pain point)

> A close relative of this format has been made for real. Read `references/recipes/31-3d-character-story.md` first.

**What and when.** A 15-30 s spot in which a soft-3D character hits a relatable everyday annoyance with physical comedy, discovers the product and gets the task done. Keep the annoyance practical, not a pain or symptom, unless you hold clinical evidence. Use it for broad consumer goods where a realistic AI face would feel uncanny; stylized and absurd spots have drawn less backlash than sentimental realistic ones ([NBC News](https://www.nbcnews.com/world/europe/mcdonalds-ai-generated-christmas-advert-social-media-backlash-rcna248590); [TechRadar](https://www.techradar.com/computing/artificial-intelligence/popeyes-drops-ai-powered-diss-track-against-mcdonalds-and-the-results-are-hilarious)), though that is a pattern, not a measured effect.

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Hook: @Dana mid-struggle at her desk | 6 s | Omni Ingredients (@Dana, @Office, @Voice:Dana) |
| 2 | Escalation gag: chair rolls away, papers fly | 6-8 s | Omni Ingredients |
| 3 | Discovery: @Dana now holds @HeroProduct (wordless) | 6 s | Omni Frames (end frame built in Nano Banana 3) |
| 4 | Payoff: same task now easy, big grin, one line | 8 s | Omni Ingredients (@Dana, @Office, @HeroProduct) |
| 5 | 3D-styled packshot and CTA | 3-4 s | Nano Banana 3 still with light motion; text in post |

```text
SHOT 1 (Omni Ingredients, 6 s, 9:16)
No subtitles, no captions, no on-screen text.
[STYLE 3D]
REFERENCES: @Dana is the office worker. @Office is the location.
@Dana: woman in her 30s, about four and a half heads tall, short curly red hair, round glasses, mustard cardigan, signature gesture: pushes glasses up with one finger.
Medium shot, eye-level, slow push-in. @Dana tugs at a hopeless knot of desk cables, then slumps back in her chair, defeated.
Dialogue: @Dana, exasperated, says: Every. Single. Afternoon.
SFX: a cartoonish chair creak as she slumps. Ambient: soft office hum. Music: none.
Lighting: warm golden afternoon from the window on the left, orange bounce from the desk, soft rim light on her hair.
RULES: same character throughout, no face changes, no outfit changes, no cuts, no on-screen text.
```

**Consistency, post, pitfalls.** State proportions numerically in the character sheet and keep an expression sheet for every face that carries a turn; reuse one named lighting preset word for word ([google-flow-scripting](https://github.com/agbelemi/google-flow-scripting-skill)). End each prompt with an identity anchor such as "Same character throughout: no face changes, no outfit changes" ([Imaginary FAQ](https://www.imaginary.app/blog/veo3gen-prompt-debugging-faq-2026-fix-12-common-failures-like-too-static-random-)). If surfaces look like plastic toys, name matte materials ("matte fabric cardigan, soft skin shading"). Heighten Foley in post (impacts slightly punchier than life). The payoff must not show a result the product cannot deliver.
