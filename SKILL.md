---
name: yt-storytelling
description: >-
  Bilingual (Indonesian & English) YouTube storytelling pre-production, scriptwriting,
  and growth workflow. Auto-adapts across Dark Science/Engineering Docs (Depth Theory /
  Lemmino), Horror/Mystery/True Crime, History/Biography/Mythology, Original Fiction/
  Philosophy, and Modern & Authority Creator Storytelling (`creator_story`). Covers
  primary-source research & independent fact-checking, 5-hook scoring, Authority & Modern
  Storytelling mechanics (One Sentence Authority Message Statement, Spiral Writing intake,
  3C Conflict Bridge, Human Intonation Filter, Edit-to-Kill, Value Documentation, 3-Second
  Rule, What-Why Combo, Rollercoaster rehooking, Hero vs Villain, Easy-to-Share Ending),
  teleprompter-ready .md script generation (for talking-head recording or
  create-video-content faceless AI production), title/thumbnail packaging, plus
  post-record/post-publish tools (dead-air cut lists, chapters, Shorts extraction, SEO,
  retention diagnostics, channel audit). Use when the user asks to research, outline, write,
  hook-test, package, or optimize a storytelling YouTube video or script.
---

# YouTube Storytelling Studio (`yt-storytelling`)

A unified, bilingual (Indonesian & English) storytelling workflow adapted for Antigravity from `utillayer/youtube-agent-skill` and integrated with your local `create-video-content` and `editor-film-pro` skills.

`SKILL_DIR` = `~/.gemini/config/skills/yt-storytelling` (use the real path in every command; keep project files inside your active project folder, not `$SKILL_DIR`).

## Core Principles

1. **Voice First (`voice.md` & [references/voice-and-humor.md](references/voice-and-humor.md))**: Always read `$SKILL_DIR/voice.md` before writing a single line. Write like a sharp, charismatic human talking over coffee—never like a stiff blog article, Wikipedia entry, or translated essay. Calibrate character and natural humor to the genre.
2. **Zero Fabrication**: Never invent numbers, dates, studies, quotes, or sources. If a factual story needs a figure you do not have, search/verify it or leave it out.
3. **Auto-Genre Intelligence**: Automatically classify the user's topic into the right narrative playbook in [references/genre-playbooks.md](references/genre-playbooks.md) (`dark_doc`, `horror_mystery`, `history_myth`, `fiction_philosophy`, or `creator_story`) and apply the 5 retention mechanics in [references/modern-storytelling.md](references/modern-storytelling.md). State which genre you chose and why in 1 line.
4. **Deliverable First**: Output a clean, copy-ready **`.md` script file** using [templates/script-output.md](templates/script-output.md) — formatted for **talking-head recording** (readable aloud, one breath per paragraph, `[ON SCREEN: ...]` visual directions) AND including a ready-to-copy `script.txt` block compatible with `create-video-content` if the user wants full AI research/faceless visuals.

## Pre-Production & Script Workflow

### 1. Intake & Auto-Setup (Keep it fast)
If the user only gave a topic/idea, confirm or infer cleanly:
- **Language**: Indonesian, English, or requested language.
- **Genre Auto-Pick**: Select `dark_doc` / `horror_mystery` / `history_myth` / `fiction_philosophy` / `creator_story` per [references/genre-playbooks.md](references/genre-playbooks.md) and state which one you chose and why in 1 line.
- **Audience Centric Map (`creator_story` only)**: Before drafting, map the 5 Zero-to-Hero questions (**Siapa**, **Kenapa** [Zero pain], **Mau Apa** [Hero goal], **Biar Apa** [emotional angle], **Problem** [blocker]) per [references/modern-storytelling.md](references/modern-storytelling.md).
- **Target Format**: `short` (~45–60 s, 100–240 words), `mini` (~5–8 min, 750–1,300 words), or `deep` (~10–20+ min, 1,500–3,500 words).
- **One Sentence Authority (`Message Statement`)**: Lock 1 clear sentence defining what the video delivers and why viewers should care (`Problem -> Solution` or `Before -> After`) before drafting.
- **Spiral Writing Intake (Optional)**: If the creator gives an unedited brain-dump or raw voice note, preserve their authentic lived details and personal voice while shaping the structure rather than flattening it into generic AI prose.

### 2. Research & Primary Source Gate
Follow [references/research-and-factcheck.md](references/research-and-factcheck.md):
- **Factual / Retelling (`dark_doc`, `history_myth`, true crime)**:
  - Gather primary sources via `search_web` or user-provided texts/transcripts (`sourcekit.py` for indexing/line citations).
  - Write `brief.md` with chronological events, verifiable figures/quotes, and ambiguities/myths to avoid. Nothing enters a factual script that isn't grounded in `brief.md` or verified search results.
- **Creative / Original (`fiction_philosophy`, original horror)**:
  - Skip the external source gate; build a brief internal story bible (setting, rules, character/motif, central turn) so tension stays coherent.

### 3. Hook Lab (5 Candidates -> Top 2)
Draft **5 distinct opening hooks** using [scripts/hooks.json](scripts/hooks.json) (which combines the 21 YouTube formulas + 8 storytelling narrative formulas: *In Media Res*, *Sensory Cold Open*, *Dramatic Paradox*, *Countdown to Disaster*, *The Anomaly*, *Human Anchor*, *Scale Shock*, *Forbidden Record*).
Score them with `hookscore.py` in story mode:

```bash
python3 $SKILL_DIR/scripts/hookscore.py hooks.txt --mode story
```

Keep the **top 2**, and pick the one that makes the sharpest, most accurate promise for the story (never clickbait a promise the story doesn't pay off).

### 4. Write & Lint the Spoken Script
Write the narration paragraph by paragraph:
- **30–75 words per paragraph**: one breath for talking-head delivery, one clean beat for TTS/teleprompter.
- **Written for the ear (Anti-Artikel & Human Character)**: Follow [references/voice-and-humor.md](references/voice-and-humor.md). Mix medium sentences with crisp 2–6 word punches (`"Nol besar."`, `"Serius."`, `"Literally zero."`) so rhythm never feels robotic. Never use stiff article glue (`merupakan`, `hal tersebut`, `oleh sebab itu`, `selain itu`, `furthermore`, `moreover`, `in conclusion`). Inject real personality, spoken reaction bridges (`jujur`, `masalahnya`, `lucunya`, `turns out`), and genre-calibrated wit (self-deprecation, Rule of Three, dry irony, vivid everyday analogies—restrained understatement in `dark_doc`/`horror_mystery`). Spell out numbers as words (`lima puluh meter`, `twenty-four hours`) and avoid em-dashes, brackets, semicolons, or double quotes inside spoken text so teleprompters, voice models, and captions never trip.
- **Visual & Delivery Direction**: attach `[ON SCREEN: ...]` after each paragraph describing what the viewer sees (real footage, `anim2d` diagram, archival document, or presenter beat), plus optional `[DELIVERY: ...]` vocal pacing cues (*Human Intonation Filter*: slow down for stakes, speed up for momentum) for talking-head recording—kept outside spoken text.
- **Narrative Spine** (follow [references/modern-storytelling.md](references/modern-storytelling.md)):
  - **0–3 s (The 3-Second Rule) + What-Why Combo**: Open immediately with a scroll-stopping hook (question, contrarian statement, specific number, earned superlative, or unexpected `[ON SCREEN: ...]` visual) + **What & Why** (what happens and why it matters to the viewer). Never open with `"Halo guys"`, subscribe begging, or boring *When & Where* setups (*"Kemarin aku di kantor..."*).
  - **3C Conflict Bridge & Rollercoaster Arc (Rehooking, Not *Kora-Kora*)**: Structure beats via **Context → Conflict → Conclusion** and never write a single rise-and-fall arc. Replace flat linear connectors (`lalu`, `kemudian`, `and then`) with causal/reversal **rehook turns** (`tapi`, `namun`, `ternyata`, `oleh karena itu`, `but`, `turns out`, `therefore`) every 1–2 beats, including a sharp **~45% Midpoint Turn**.
  - **Hero vs "Villain" & Value Documentation**: Anchor the tension against a clear obstacle ("Villain"). For `creator_story`, frame **Audience = Hero**, **Obstacle = Villain** (*rasa malas*, *perfeksionis*, broken habit), and **Creator = Guide** sharing authentic failures and active struggles (**Value Documentation**) to build real trust.
  - **Edit-to-Kill & Anti-Artikel Polish**: Before linting, test every beat with *"If I cut this, does the story still connect?"* (delete fluff) and read aloud to ensure natural human cadence, personality, and earned humor.
  - **Climax & Easy-to-Share Ending**: Explicitly pay off the opening promise, then close on **one crisp, screenshot-worthy takeaway sentence** viewers can repost or retell to a friend over coffee (no multi-point recap or drawn-out outro).

Validate with `scriptcheck.py` before delivering:

```bash
python3 $SKILL_DIR/scripts/scriptcheck.py script.json --format mini --mode story
# Add --no-sources for original fiction / non-sourced creative essays
```

Fix every error before finalizing. For factual/sourced scripts, run the independent fact-check pass described in [references/research-and-factcheck.md](references/research-and-factcheck.md) (`factcheck.md`).

### 5. Title & Thumbnail Packaging
Draft **10 titles** paired with a **<= 3-word thumbnail concept** (different words from the title—no repetition). For `creator_story`, derive the 10 candidates by combining **Problem** angles and **Biar Apa** angles from the Audience Centric map. Lint and rank them:

```bash
python3 $SKILL_DIR/scripts/title.py titles.txt --thumb "THREE WORDS"
```

Keep the **top 3** titles (checking that the core subject survives the ~40-char mobile feed cut) and specify the visual frame for the winning thumbnail.

### 6. Deliver the Final `.md` Script
Write the final output to a `.md` file in the user's project directory using [templates/script-output.md](templates/script-output.md):
- Includes Packaging (top 3 titles + thumbnail plan), Top 2 Hooks + scores, Full Spoken Script + `[ON SCREEN: ...]` / optional `[DELIVERY: ...]` cues, an optional collapsed/ready **`create-video-content` `script.txt` export** (with `[pause X]` / `[mood ...]` tags), and Verified Sources.
- For talking-head recording, remind the creator to run the **Voice Memo Self-Test** (record & listen back once for flat delivery) before filming.
- End by asking: **ready to record / pass to `create-video-content`, or want another pass?**

## Post-Record & Post-Publish Toolkit

When the user brings raw footage transcripts, published links, or YouTube Studio analytics, read [references/post-publish-and-growth.md](references/post-publish-and-growth.md) and run the corresponding script in `$SKILL_DIR/scripts/`:

| Task | Tool | Command |
|---|---|---|
| Dead-air / filler / retake cut list | `deadair.py` | `python3 $SKILL_DIR/scripts/deadair.py transcript.srt --floor 0.45` |
| YouTube chapters (00:00, 3+, >=10s) | `chapters.py` | `python3 $SKILL_DIR/scripts/chapters.py transcript.srt --target 7` |
| Shorts candidates from long video | `shorts.py` | `python3 $SKILL_DIR/scripts/shorts.py transcript.srt --top 5` |
| Retention drop diagnosis (Studio CSV) | `retention.py` | `python3 $SKILL_DIR/scripts/retention.py retention.csv --duration 600 --transcript transcript.srt` |
| Competitor outlier analysis | `swipe.py` | `python3 $SKILL_DIR/scripts/swipe.py channel.json --min 2.0` |
| Content planning, SEO, Comments, Audit | Reference playbooks | See [references/post-publish-and-growth.md](references/post-publish-and-growth.md) |
