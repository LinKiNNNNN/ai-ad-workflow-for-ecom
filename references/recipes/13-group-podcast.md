### 4.13 Group podcast (multi-speaker)

**What and when.** Two to three hosts debate the product in a playful skeptic-versus-fan arc, borrowing the social proof of banter. The constraint is references: the Omni API allows reference images for at most two characters per generation ([AI Studio Omni](https://aistudio.google.com/docs/omni)), and reliable lip-sync still favors one speaker per clip ([veo3ai two-character guide](https://www.veo3ai.io/blog/veo-3-two-character-dialogue-guide-2026)). So build wides from a composited three-host plate with one speaker or none, and carry the conversation in singles and two-shots.

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Wide three-shot, one short line, others react | 6-8 s | Omni Frames or Ingredients (one @HostsPlate image) |
| 2 | Single on @Theo, skeptic line | 6 s | Omni Ingredients (@Theo, @Studio) |
| 3 | Single on @Maya, product claim | 8 s | Omni Ingredients (@Maya, @Studio, @HeroBottle) |
| 4 | Silent reaction: @Ruth laughing | 3-4 s | Omni Ingredients, "no dialogue" |
| 5 | Two-shot quick exchange | 10-12 s | Omni Ingredients (@Theo, @Maya, @HeroBottle) |
| 6 | Single on @Ruth, CTA | 6 s | Omni Ingredients |

```text
HOSTS (identical every clip; seats fixed: Theo left, Maya center, Ruth right):
@Maya: woman, 30s, curly black hair, mustard sweater, gold hoops; low warm voice, slow, dry humor.
@Theo: man, late 20s, buzz cut, denim jacket; higher energetic voice, fast, laughs easily.
@Ruth: woman, 50s, silver bob, black turtleneck, glasses; crisp British accent, measured.

SHOT 5 (Omni Ingredients, 12 s, 16:9)
No subtitles, no captions, no on-screen text.
Medium two-shot across the podcast desk, each at their own mic.
Dialogue: @Theo (denim jacket), leaning in, fast and excited, says: Okay, so the bottle reminds you to drink.
@Maya (mustard sweater) raises an eyebrow and, slow, says: So does my mother.
@Theo, laughing, says: Your mother doesn't have [TRUE FEATURE].
Natural lip-sync, distinct voices, clear turn-taking, no overlapping speech. [PODCAST STYLE] [PRODUCT LOCK] No on-screen text.
```

**Consistency, post, pitfalls.** Generate the studio plate first in Nano Banana 3, then each host in that studio as a separate reference, then the three-host plate from those approved images. State seat positions every prompt and give each host a saved custom voice. If mouths and voices mismatch in wides, cut to singles or lay a single consistent VO in post. Level audio across clips, add speaker tags, and don't script personal-use lines for AI hosts ("I finished it four times today"): calling the show scripted does not make an invented experience true.
