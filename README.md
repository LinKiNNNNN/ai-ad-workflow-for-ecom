# AI Ad Workflow for Every Type of E-com Ad

A Google Flow AI video workflow, packed as a Claude skill. It takes a video ad from script to finished edit with Google Flow, ElevenLabs and CapCut, and corrects itself when something goes wrong.

## What it does

- Plans the ad shot by shot from your script, without changing your words
- Writes prompts for Google Flow, starting from ones that worked on real ads
- Checks every prompt against your script and against past mistakes
- Checks finished clips: words, trim points, pauses, frames
- Puts the real product into a presenter's hand at its true size, and checks that its size, shape and label hold through a clip
- Replaces the voice while keeping the lips matched
- Cuts a simple UGC video without CapCut, and checks lips, frames and color
- Times captions and builds the CapCut project
- Covers 31 ad formats, budgets, and US and EU ad rules

## How it improves

Each take is logged. When one fails, Claude finds the cause, corrects the exact prompt, rule or step behind it, and records the lesson in `learning/lessons.md`. A self-test makes sure a new rule never rejects a prompt that already worked. `python scripts/learn.py stats` shows whether first-take success is going up.

Learning is saved in files, so it happens where Claude can edit the installed skill, such as Claude Code. A copy uploaded to claude.ai uses the lessons but can't add new ones; replace it with a newer `.skill` file now and then.

## Install

**Claude Code:** put this folder at `~/.claude/skills/ai-ad-workflow-for-ecom`.

**Claude app:** upload the `.skill` file where you manage your skills.

Then say something like: "Here's my script. Plan the ad."

The clip and voice tools need Python 3.10 or newer, ffmpeg, and `pip install numpy faster-whisper opencv-python scipy`. The CapCut tool is for CapCut on Windows.

## Agents (optional, Claude Code only)

The `agents` folder on GitHub holds six specialists that use this skill. Install the skill first, then copy the six `.md` files into `~/.claude/agents`. Ask for one by name, for example: "Script agent, check this script." If Claude can't find it, start a new session.

| Agent | What it does |
|---|---|
| `ad-script` | Checks a script for claims, label, offer, ad rules and length, or writes hooks |
| `ad-planner` | Turns a script or reference ad into a shot list with credits |
| `ad-prompts` | Writes picture and clip prompts and runs the prompt check |
| `ad-checker` | Reviews clips or a finished ad: keep, trim, free fix or retake |
| `ad-editor` | Cuts a simple UGC video or builds the CapCut project |
| `ad-learner` | Logs takes and feedback, and updates the lessons |

None of them makes pictures, clips or voices. Those steps, and anything that costs credits, stay in the main chat, where you can say yes or no.

## Private information

Brand details, the take log and ad results are kept in `~/.claude/google-flow-ads-data`, outside this folder. `python scripts/learn.py sync` refuses to export if it finds a private word, email address or key.

## Status

Three formats finished for real with this workflow in December 2026: a realistic host over B-roll, 3D character stories, and simple UGC videos. The other formats come from research and are marked as unproven. Nothing here is legal advice.

Not affiliated with Google, ElevenLabs or CapCut.

## License

Free to use, change and share under the [MIT license](LICENSE).
