# What was taken from public GitHub skills

Read on 29 December 2026. Stars show popularity, not that a method works, so each idea was judged on its evidence. Ideas are rewritten in our own words and no code was copied. Files were read in part, not whole repos. Star counts are from that day.

| Repo | Stars | Licence | Taken | Not taken |
|---|---|---|---|---|
| [scenario-labs/skills](https://github.com/scenario-labs/skills) | 6,192 | MIT | Sweep the whole clip, minimal product wording, upscale the good draft, swap a product with an edit turn. Reports real runs on Omni 1.2, on its own platform | More than 3 references: not confirmed in Flow |
| [vargHQ/skills](https://github.com/vargHQ/skills) | 145 | MIT | Product lock, side view, one job per picture, camera ladder, keeping fingers off the label. One test, on another model | |
| [kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor) | 1,717 | MIT | Color limits between presenter and cutaways, frozen-picture limit | Its cutaway limits as a rule: our corner-host format breaks them on purpose |
| [echris6/motion-video-kit](https://github.com/echris6/motion-video-kit) | 1,554 | MIT | Fresh-eyes reviewer with FIXED, PARTLY, STILL PRESENT | Unlimited rounds: capped at three |
| [browser-use/video-use](https://github.com/browser-use/video-use) | 32,868 | MIT | Check around every cut on the export | |
| [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | 3,885 | unclear | Judging the first 3 s on its own | |
| [Frio99/muse-ugc-skills](https://github.com/Frio99/muse-ugc-skills) | 215 | MIT | Cap on and off as edits of one approved picture | |
| [nutllwhy/seedance-tvc-director](https://github.com/nutllwhy/seedance-tvc-director) | 390 | MIT | Cut from closed to open instead of showing it | |
| [smixs/visual-skills](https://github.com/smixs/visual-skills) | 1,068 | CC-BY-4.0 | Skin detail by place, no polish words. No tests shown | |
| [machina-exm/film-studio-skills](https://github.com/machina-exm/film-studio-skills) | 211 | none shown | Test the kit at each shot size first (idea only) | Text |
| [novoads/agent-skills](https://github.com/novoads/agent-skills) | 38 | MIT | Confirms our words-per-second limit | Its start-image behaviour: that is its own API, not Flow |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 29,749 | Apache-2.0 | Check effects in the export | The rest: Remotion promos |

**Read and left out:** marketingskills, prompt-master, awesome-nanobanana-pro, awesome-image-video-prompts (GPL), awesome-images, huobao-drama, digital-human-koubo, heygen-com/skills, higgsfield prompt sets, awesome-seedance, chengfeng-videocut, lanshu kit. They were generic, tied to other tools, or gave nothing on a held product. G-Labs-Studio automates many Google accounts and removes logos: account risk. Never adopt tricks for getting past face or safety filters.

## Where they disagree, and what we do

| Question | Decision |
|---|---|
| Describe the product in full, or leave it to the picture? | Picture attached: minimal words plus the lock line. No picture: full description. Trial |
| Write "no X", or only say what you want? | Omni accepts short exclusions. Say what you want first, and keep a few exclusions at the end |
| Feed the last frame into the next clip? | No. Go back to an approved still, because drift adds up |
| Extend, or cut separate shots? | Separate short shots |

## Still open

No repo tested product size across framings, a balm stick on skin, or a cap coming off in Flow. Size in a still is now solved by our own method, and the real moves are recorded from footage: see `references/product-consistency.md`. Generated opening, twisting and gliding are still open. Log each one with `scripts/learn.py take`.
