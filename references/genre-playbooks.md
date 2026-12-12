# Storytelling Genre Playbooks (Auto-Selection Matrix)

Automatically match the user's topic to one of the five archetypes below. State the chosen archetype in 1 line at the start so the user can override it if desired. Apply the 5 retention mechanics from [modern-storytelling.md](modern-storytelling.md) across every archetype (3-Second Rule, What-Why Combo, Rollercoaster rehooking, Hero vs Villain, Easy-to-Share Ending).

## 1. Auto-Detection Matrix

| Archetype | Trigger Topics | Primary Hook Formulas | Rhythm & Pacing | Source Gate | Downstream Skill Preset |
|---|---|---|---|---|---|
| `dark_doc` | Engineering disasters, megastructures, deep ocean/space, aviation/maritime failures, hidden systems (*Depth Theory* / *Lemmino* style) | `scale-shock`, `countdown-disaster`, `dramatic-paradox`, `the-statistic` | Fast cold open (0–15 s), methodical step-by-step escalation, crisp technical clarity | **Strict** (verified data, dates, specs, studies) | `create-video-content`: `dark_doc` / `editor-film-pro`: `dark_doc` or `investigative` |
| `horror_mystery` | Unexplained disappearances, true crime, creepypasta, eerie incidents, abandoned places, psychological dread | `sensory-cold-open`, `the-anomaly`, `forbidden-record`, `in-media-res` | Deliberate atmospheric build, `[pause]` before anomalies, witness/log shifts, unsettling climax | **Strict** for True Crime/real cases; **Creative** for fiction horror | `create-video-content`: `horror_noir` / `editor-film-pro`: `horror_noir` |
| `history_myth` | Historical turning points, biographies, forgotten empires, Ramayana/Mahabharata/folklore retellings, court records | `human-anchor`, `forbidden-record`, `the-origin`, `dramatic-paradox` | Human-centered opening, chronological tension, clear separation between primary record and later myth | **Strict** (`sourcekit.py` + `factcheck.md`) | `create-video-content`: `archival` / `editor-film-pro`: `archival` |
| `fiction_philosophy` | Original short stories, philosophical parables, Stoic/existential essays, character-driven drama | `in-media-res`, `the-question`, `dramatic-paradox`, `sensory-cold-open` | Lyrical but spoken-clean sentences, internal conflict escalation, lingering final thought | **Creative** (internal consistency, `--no-sources`) | `create-video-content`: `philosophy_dark` / `editor-film-pro`: `philosophy_dark` |
| `creator_story` | Educational explainers, personal branding, business/career lessons, creator breakdowns, high-retention Shorts/Reels/talking-head YouTube | `the-question`, `contrarian-flip`, `the-mistake`, `the-statistic`, `the-superlative` | **3-Second Rule** stop-scroll + **What-Why Combo**, rapid **Rollercoaster rehooking** every 1–2 beats, **Audience = Hero** | **Verified** if citing studies/metrics; **Experience/Logic** (`--no-sources`) for personal essays | `editor-film-pro`: `investigative` or `talking_head` / `create-video-content`: `dark_doc` |

---

## 2. Act-by-Act Narrative Structures

### A. `dark_doc` — Scale, Mechanism & Failure
1. **0–15 s Dramatic Scale / Crisis Hook**: Open *in media res* at the physical extreme or exact moment something failed. State the stakes or scale immediately.
2. **Baseline (The Promise / Design)**: Why this machine, expedition, or system existed and why engineers/people trusted it.
3. **Escalation (Chain of Small Decisions)**: Layer each variable clearly. Visual cues (`[ON SCREEN: ...]`) alternate between real motion footage and schematic diagrams (`anim2d` cross-sections, depth counters, timelines).
4. **~45% Midpoint Turn**: The overlooked flaw, hidden physics, or fatal assumption surfaces.
5. **Climax & Aftermath**: Moment-by-moment breakdown of the failure/discovery, then what changed afterward.
6. **Payoff**: Explicitly answer the opening tension in 1–2 crisp sentences.

### B. `horror_mystery` — Normalcy, Anomaly & Dread
1. **0–12 s Cold Open**: Anchor exact time, weather, isolation, or sensory detail (`"Pukul tiga empat belas pagi..."` / `"At 3:14 AM..."`).
2. **Normalcy**: Ground the protagonist or location in ordinary routine so the contrast hits harder.
3. **First Anomaly**: Introduce the one small detail that refuses to fit (a log entry, a sound, a missing object).
4. **~45% Midpoint Turn**: Investigation deepens; an official explanation collapses or a second witness contradicts the first.
5. **Climax / Unresolved Sting**: The peak confrontation or disturbing record. Use silence (`[pause 1.0]`) instead of adjectives.
6. **Close**: Leave the viewer with the exact unanswered question or chilling confirmed fact.

### C. `history_myth` — Human Anchor & Primary Record
1. **0–15 s Human Anchor or Paradox**: Start with one person facing an impossible choice, or a famous myth overturned by the actual text.
2. **World & Stakes**: Briefly establish why that moment mattered without turning into a textbook summary.
3. **Turning Points from the Source**: Follow the sequence in `brief.md`. Flag clearly when stepping outside the primary record (*"Dalam versi yang lebih belakangan..."* / *"Later retellings add..."*).
4. **~45% Midpoint Turn**: The betrayal, miscalculation, or reversal of fortune.
5. **Resolution & Legacy**: What actually happened at the end, tied back to the opening line.

### D. `fiction_philosophy` — Conflict, Turn & Resonance
1. **0–15 s Scene / Question Hook**: Start mid-scene with an immediate emotional or philosophical friction—never start with dictionary definitions.
2. **Desire & Obstacle**: Who wants what, and what internal or external force resists them.
3. **~45% Midpoint Turn**: A realization, encounter, or reversal that reframes the problem.
4. **Climax**: The decisive choice or moment of stillness.
5. **Final Line**: One resonant sentence that lingers after the video ends.

### E. `creator_story` — Modern Storytelling (5-Part Retention Engine)
Full rules in [references/modern-storytelling.md](modern-storytelling.md):
1. **0–3 s The 3-Second Rule**: Stop the scroll (*"Ini apaan nih?"*) with a direct question, contrarian claim, specific number, earned superlative, or weird/unexpected `[ON SCREEN: ...]` visual. Zero greetings.
2. **Setup — The What-Why Combo**: Open with **What happens + Why it matters to the viewer**—never mundane *When & Where* (*"Kemarin aku di kantor..."*).
3. **Body — The Rollercoaster Arc (Rehooking)**: Avoid a flat *kora-kora* single arc. After every resolved tip or beat, trigger a new open loop using pivot words (`tapi`, `ternyata`, `namun`, `meskipun`, `but`, `turns out`).
4. **Conflict — Hero vs "Villain"**: Frame **the Audience as the Hero**, their core obstacle (*rasa malas*, *nunda-nunda*, *perfeksionis*, broken habit) as the **Villain**, and **you (the Creator) as the Guide** handing them concrete tools to win.
5. **Close — The Easy-to-Share Ending**: Close on **one crisp, screenshot-worthy sentence** a viewer can repost or repeat to a friend over coffee (no multi-point recap).

---

## 3. Duration Targets (`--format`)

| Format Preset | Target Runtime | `scriptcheck.py` Word Range | Ideal Use |
|---|---|---|---|
| `short` | 45–60 sec | 100–240 words | Standalone Shorts/Reels story, single twist or micro-mystery |
| `mini` | 5–8 min | 750–1,300 words | Tight mini-documentary, focused historical episode, creepypasta |
| `deep` | 10–20+ min | 1,500–3,500 words | Full *Lemmino*/*Depth Theory* deep dive, multi-act true crime |
