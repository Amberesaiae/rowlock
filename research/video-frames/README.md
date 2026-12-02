# Video frames

Five 16:9 frames (PNG, 3840×2160) to cut into the screen recording, in the order of `research/VIDEO-SCRIPT.md`:

| Frame | Use it for |
|---|---|
| `f1-title.png` | opening title |
| `f2-who-decides.png` | the trap: stock vs the kit's losing triage team vs Rowlock |
| `f3-pipeline.png` | what `team.yml` does, stage by stage |
| `f4-results.png` | the submission card's headline and per-column repair |
| `f5-decisions.png` | three measured decisions (the architecture story) |

Every number is from a fight card in `research/cards/`. Source: `frames.html` (hand-drawn SVG, Inter + JetBrains Mono).
Re-render after an edit: `node research/video-frames/render.js` (needs Playwright). Colours: Rowlock blue `#338ced`,
stock orange `#e76624`, checked for colour-blind separation and contrast on the `#0f1216` background.
