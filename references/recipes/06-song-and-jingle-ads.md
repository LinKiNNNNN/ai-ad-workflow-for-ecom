### 4.6 Song and jingle ads

**What and when.** The product line is sung: a couple breaks into a jingle, a mascot raps, or a full music-video spot. Popeyes' "Wrap Battle" diss track was made with Veo 3 and Suno in under three days and went viral, although some customers objected to AI replacing actors and musicians ([TechRadar](https://www.techradar.com/computing/artificial-intelligence/popeyes-drops-ai-powered-diss-track-against-mcdonalds-and-the-results-are-hilarious); [Mashed](https://www.mashed.com/2095619/popeyes-ai-commercial-clowns)). Omni can sync visuals to a beat ([DeepMind](https://deepmind.google/models/gemini-omni/)), but Flow's ability to take your finished song as an audio input is unconfirmed, so plan both routes.

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Visual hook on the downbeat | 4 s | Omni Text to Video or Ingredients |
| 2-4 | One short lyric phrase per clip | 6-8 s each | Omni Ingredients (singer refs, @Voice) |
| 5 | Product and sung tagline | 6-8 s | Omni Ingredients plus real packshot in post |

```text
JINGLE PAYOFF (Omni Ingredients, 8 s, 9:16; refs @Maya, @James, @HeroProduct)
No subtitles, no captions, no on-screen text.
Small modern kitchen at night with a pink music-video backlight. @Maya and @James grin, lean together over @HeroProduct and, in unison, upbeat bubblegum-pop melody, on the beat, sing: [BRAND], you had me at blend!
Music: bright pop backing track at about 110 BPM starts on their first word. Medium close-up, gentle camera sway. [PRODUCT LOCK] No on-screen text.
```

**Consistency, post, pitfalls.** Keep each sung phrase short and spell the brand phonetically if the model mispronounces it (for example "BLEN-dee"). Route A uses Flow's generated singing. Route B, the safer default for anything that will run at scale, produces the track first (composer, or Suno on an active paid plan), then generates "singing along, on beat" or dancing visuals and replaces the audio in post, accepting approximate mouth sync. Never imitate a real song, melody or artist voice; Meta requires promoted reels to be free of third-party copyrighted music ([Meta for Developers](https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads)).
