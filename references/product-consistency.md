# Keeping a product real and the same in every shot

Read this whenever a product is held, used or shown. Researched 29 December 2026 from Google's pages, public GitHub skills and this skill's own takes. **Own** = seen in our takes. **Tested elsewhere** = a source reports running it. **Trial** = sensible, not yet proven here.

Size is set in the still, checked, and never left to the video model.

## The method

1. **Build a product kit once** (below).
2. **Real-looking people: attach the real photo.** Use P15 in `learning/proven-prompts.md`: presenter picture, one straight sharp product photo, label lines in order, size in finger widths. (Own: five pictures, seven clips)
3. **3D ads, or a second try that is still wrong: paste it.** Make the still with an empty hand, lay the real product on with `scripts/place_product.py`, close the hand with one edit, then lay the label back with `scripts/fixlabel.py`. (Own)
4. **Check the still:** compare the product with the width of four fingers, or run `scripts/product_check.py --product`. Over 10% off: fix it before animating.
5. **Make each shot size as its own still.** Never ask the video model to zoom from wide to close.
6. **Animate from that still**, one small action. Talking: P17, Ingredients with only the approved still. Silent: Frames, start frame. (Own)
7. **Sweep the whole clip** with `scripts/product_check.py`, not just the first and last frame.
8. **Label drifted in a clip:** `scripts/labellock.py`, only where the product is held still. (Own)
9. **Cut in real footage** for any result, and for a move the model gets wrong.

**What does not work:** centimetres alone, a share of the picture, a percentage, or asking an edit to shrink the product.

## Learn the product's moves from real footage first

Do this before writing any prompt where the product opens, turns or touches skin. The model has never seen this product move, and neither have you.

1. Ask for one slow, close take of each move: opening, turning, using, closing.
2. Look at 2 frames a second for the whole take, then 8 to 10 a second for the moment itself.
3. Write a **motion card** in the brand file: what moves, what stays still, which hand holds where, how far, how long, what is left on the skin.
4. Save one sharp frame of each state to the product kit. They are the best start pictures and size guides.
5. Check old notes against it. One real take proved that rings we had described on a cap belong to the neck under it.

**Motion card for a twist-up stick** (one real product, five takes. Check yours before copying)

| Move | What really happens | What a model gets wrong |
|---|---|---|
| Cap off | Pulled straight up by thumb and fingers, not unscrewed. Clear of the neck in about 0.3 s, then tips slightly. Label does not turn. The ringed neck and balm stay behind | Unscrewing, a ringed cap, an empty neck |
| Twist up | One hand holds the body by its sides. The other turns only the bottom band, in short turns, letting go and gripping again about every 0.8 s. The balm rises straight and does not spin. About 2 cm in 12 s, so 5 to 7 mm in a 4 s clip | Balm shooting up, label spinning, whole stick turning |
| Glide | Stick tipped on its side, balm end square on the skin, short slow strokes. The label is then sideways | Upright stick, balm hovering, thick yellow paste |
| After | A thin clear shine, no color and no visible layer | White cream, drips |

## Product kit

One picture per state, because a model given a capped product will invent the uncapped one: capped front, uncapped front, twisted up, side, back, and the angle seen when it is tipped onto skin. Add one photo of the real product in a real hand: it carries size, shape and label together.

- Plain background, even light, no glare on the label. Google asks for "plain or segmented" backgrounds ([Flow Help](https://support.google.com/flow/answer/16353334?hl=en)).
- Attach only the state and angle the shot shows. Front-only pictures keep the camera near the front.
- Give each picture one job and say it in the prompt: front for the label, side for the shape, hand for the size only. With three slots, drop the label close-up before the side view.
- Make a new state by editing the approved picture: "Keep the same hand, camera, product size and proportions. Change only this: the cap is off."
- Separate pictures, never a grid or turnaround sheet in a video slot: the model may animate the grid.
- Measure the real product with a ruler. Write down height, width, and how it compares with the hand in the photo.
- A size guide must match the style of the ad. A cartoon hand is no guide for a human one.

**Product lock.** Write these four lines once and keep them in the brand file. vargHQ's version fixed a drifting product in the one test they show, on another video model ([product lock](https://github.com/vargHQ/skills/blob/HEAD/varg-product-lock/SKILL.md)). (Trial here)

1. Fixed shape: height, width, number of parts, cap shape
2. Fixed surface: colors, clear or solid, label layout
3. Allowed movement: held still, small tilt, slow raise
4. Never: taller, wider, glossier, second cap, new text, mirrored label

Paste line 3, plus "same shape, size and label from first frame to last", into the clip prompt. Use the full four lines for making and checking stills.

**Attach the product picture to every shot that shows it**, even in the background. In one reported test a prop detail came out right 0 times in 22 when only the person's sheet was attached ([props](https://github.com/vargHQ/skills/blob/HEAD/character-passport/references/props.md)).

## True size in every framing

Share of the frame = product height divided by the real height the frame shows, when the product is as far from the lens as the scene. These are sums, not test results. Example for a product 8 cm tall:

| Framing, 9:16 | Real height shown | Product height in frame | Label |
|---|---|---|---|
| Macro, product and fingers | about 16 cm | 50% | Readable: use real footage or a locked label |
| Hand close-up | about 25 cm | 32% | Brand name readable |
| Heel or skin application | about 40 cm | 20% | Large words only |
| Selfie, chest up | about 60 cm | 13%, up to about 20% if held toward the lens | Large words at best |
| Waist up | about 90 cm | 9% | Colors and shape only |
| Full body | about 190 cm | 4% | Don't rely on it being recognised |

- Describe size against the hand that holds it, in finger widths.
- Reaching a little toward the lens is fine and keeps the label sharp, because the hand grows with it. Keep that distance the same through the clip; a push toward the lens looks like a size error.
- To check a still, draw one line along the product and one along the holding hand:
  `python scripts/product_check.py still.jpg --product x1,y1,x2,y2 --cm 8 --guide x1,y1,x2,y2=8.5`
  Use a length on the same hand that you know, such as the width across four fingers. Over 10% off: scale it before animating.

## Prompt wording

With the product attached, call it "the product" and spend the words on the hand, the action and the camera. Describing the look again can fight the picture ([Scenario](https://github.com/scenario-labs/skills/blob/HEAD/skills/scenario-gemini-omni/SKILL.md)). This is the exception to "describe everything in full": people, clothes and rooms still get their full block. (Trial)

**Empty-hand still (Nano Banana 3).** Attach the approved presenter picture. (Own: same face, hair and room came back on the first try)

```text
Her hand is empty: an open, relaxed hand raised beside her cheek, palm toward the lens, four fingers together. The palm and all four fingers are fully visible with natural lines, knuckles and skin texture, and nothing is in the hand. Keep her face, expression, hair, clothes, room, light and framing exactly the same. Ordinary sharp phone photo. No objects, no text.
```

Then place the product where people really hold it: over the fingers, base level with the thumb.

`python scripts/place_product.py empty.jpg out.jpg --product photo.jpg --box x0,y0,x1,y1 --cm 8 --guide x1,y1,x2,y2=7.6 --at X,Y --angle 4`

7.6 cm is a usual width across an adult woman's palm below the fingers, 8.4 a man's. The product photo should be upright and lit like the scene.

**Close the hand (Nano Banana 3).** (Own: worked on the first try. Size stayed at 462 px, exactly as pasted, but the small print was scrambled again)

```text
Change only her thumb and fingertips so she is really holding the product. Her thumb folds across the front of the clear bottom band and presses it gently against her fingers. Her four fingers stay behind the product and curl forward very slightly. The thumb covers only the clear band, never the label. The product does not change at all: same small size, same place, same height and width, same clear cap, same label. Her fingertips still reach well above the top of the cap. Add soft natural contact shadows. Keep her face, hair, hand size, clothes, room, light and framing exactly the same. Do not add or change any text.
```

**Clip with the product held:** P17 when she talks, P14 when she is silent.

## Hands and camera

- Choose the grip a real person uses, usually light fingertips at the sides, like a lip balm. Not a flat open palm and not a fist (L41). Fingers never cross the label. Once something covers the label, the model redraws it afterwards, so cut before that.
- Give it weight: the hand settles, then stops. A product that starts and stops without effort looks like it floats.
- Camera, safest first: locked, slow push-in, small slide, 15 degree arc. Move up one step only when the step below held. No spins, whips or fast zooms with a labelled product.
- Never ask for a readable label, two hands working and a talking face in one shot. Split it.

## Test the kit before a full ad

Make the product still at each size the ad needs: hand close-up, chest up, applying. Record pass or miss for shape, size, label, color and number of parts. Don't average a miss away: fix that picture first. Stills are free, clips are not.

## Actions: safest first

| Action | How |
|---|---|
| Held still, small head movement | Generate |
| Raised slowly into frame | Generate, at most a 10 to 25 degree turn |
| Glide on skin | Real footage first. If generated: start picture with contact already made, stick on its side, "slides sideways along the heel, like a glue stick on paper" |
| Cap coming off | Real footage first. If generated: start picture with fingers already on the cap, prompt below |
| Twisting up | P18, after studying real footage. Start picture with both hands in place, 5 to 7 mm of rise in 4 s |
| Fingers crossing the label, fast turns, walking while handling it | Avoid. Do one or the other |

A generated clip may show how to hold or place the product. It may not show a result.

**One move per clip.** Start each from a real frame of that move, or a still built from one. (Trial, written from the real footage, not yet run in Flow)

```text
No subtitles, no captions, no on-screen text.
One continuous 3-second vertical 9:16 shot, real phone video, close on two hands, daylight.
Begin exactly on the attached picture. One hand holds the product still by its lower half. The other hand's thumb and fingers lift the smooth clear cap straight up in one easy pull, without turning it, and move it out of frame to the right. The clear ringed neck and the golden balm inside it stay where they are. The label stays still and faces the lens.
Camera locked off. SFX: a soft plastic pop. Ambient: quiet room. Music: none. Nobody speaks. No cuts. The product keeps the same shape, size and label from first frame to last.
```

Twist: use P18.

```text
No subtitles, no captions, no on-screen text.
One continuous 4-second vertical 9:16 shot, real phone video, close on an open palm, daylight.
Begin exactly on the attached picture, with the balm already touching the skin. The product lies on its side, its rounded balm end flat on the palm. The hand slides it a few centimetres across the palm in one slow, light stroke and back. It leaves only a thin clear shine, no color and no thick layer.
Camera locked off. SFX: none. Ambient: quiet room. Music: none. Nobody speaks. No cuts. The product keeps the same shape and size from first frame to last.
```

## When a clip comes back wrong

1. Size, shape or label wrong in the still: fix the still first (L07), free. Never hope the clip corrects it.
2. Good clip, wrong product: one edit turn, naming what stays, then "Replace the product with the one in the attached picture, present from the very first frame. Keep everything else the same." Costs normal credits. (Trial)
3. Label only: `scripts/labellock.py`, free.
4. Two failed takes: use the still with a slow zoom, or real footage.

**Draft and keeper.** A new run at a higher resolution is a new take, not the same clip sharper. If a 360p draft is good, upscale that draft. Check first that the label survived; where it is large in frame, start at 720p. 360p drafts elsewhere had thin black bars, so look at the top and bottom edges.

## Reading the checker

`python scripts/product_check.py clip.mp4 --label approved-still.jpg --box x0 y0 x1 y1 --sheet sheet.jpg`

Use the clip's own approved still as the label picture. A different photo of the same product gives low scores and misses small labels. (Own) "Not found" means blur, a covered or a changed label: look at that frame. A size change can be a real move toward the lens: compare it with the hand.

`python scripts/color_check.py host.mp4 product.mp4` compares a cutaway's color with the presenter's.
