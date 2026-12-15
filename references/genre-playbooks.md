# Storytelling Genre Playbooks (Auto-Selection Matrix)

Automatically match the user's topic to one of the five archetypes below. State the chosen archetype in 1 line at the start so the user can override it if desired. Apply the 5 retention mechanics from [modern-storytelling.md](modern-storytelling.md), the anti-AI-slop & *ada rasa* rules from [voice-and-humor.md](voice-and-humor.md), and the badass Scene 1 visual rules from [visual-direction.md](visual-direction.md) across every archetype.

**Topic-First News/Research Override (`--mode news`)**: Whenever the topic is **breaking news, a real-world case update, or a research/study breakdown** (inside `dark_doc`, `history_myth`, or `creator_story`), skip cryptic cold opens and state **`[Subject] + [Core Event/Finding]`** in sentences 1–2 so viewers immediately know what the video is about. Never open with encyclopedia/textbook background or generic Scene 1 wallpaper.

## 1. Auto-Detection Matrix

| Archetype | Trigger Topics | Primary Hook Formulas | Rhythm & Pacing | Voice & Humor Calibration | Source Gate | Downstream Skill Preset |
|---|---|---|---|---|---|---|
| `dark_doc` | Engineering disasters, megastructures, deep ocean/space, aviation/maritime failures, hidden systems (*Depth Theory* / *Lemmino* style) | `scale-shock`, `countdown-disaster`, `dramatic-paradox`, `the-statistic` | Fast cold open (0–15 s), methodical step-by-step escalation, crisp technical clarity | **Restrained**: dry human understatement on bureaucracy/hubris; never joke about victims | **Strict** (verified data, dates, specs, studies) | `create-video-content`: `dark_doc` / `editor-film-pro`: `dark_doc` or `investigative` |
| `horror_mystery` | Unexplained disappearances, true crime, creepypasta, eerie incidents, abandoned places, psychological dread | `sensory-cold-open`, `the-anomaly`, `forbidden-record`, `in-media-res` | Deliberate atmospheric build, `[pause]` before anomalies, witness/log shifts, unsettling climax | **Minimal**: eerie contrast in normal details; never break tension with comedy | **Strict** for True Crime/real cases; **Creative** for fiction horror | `create-video-content`: `horror_noir` / `editor-film-pro`: `horror_noir` |
| `history_myth` | Historical turning points, biographies, forgotten empires, Ramayana/Mahabharata/folklore retellings, court records | `human-anchor`, `forbidden-record`, `the-origin`, `dramatic-paradox` | Human-centered opening, chronological tension, clear separation between primary record and later myth | **Medium**: humanizing wit, royal/political irony, vivid relatable comparisons | **Strict** (`sourcekit.py` + `factcheck.md`) | `create-video-content`: `archival` / `editor-film-pro`: `archival` |
| `fiction_philosophy` | Original short stories, philosophical parables, Stoic/existential essays, character-driven drama | `in-media-res`, `the-question`, `dramatic-paradox`, `sensory-cold-open` | Lyrical but spoken-clean sentences, internal conflict escalation, lingering final thought | **Medium**: dry existential irony, distinct narrator attitude, sharp human observations | **Creative** (internal consistency, `--no-sources`) | `create-video-content`: `philosophy_dark` / `editor-film-pro`: `philosophy_dark` |
| `creator_story` | Educational explainers, personal branding, business/career lessons, creator breakdowns, high-retention Shorts/Reels/talking-head YouTube | `the-question`, `contrarian-flip`, `the-mistake`, `the-statistic`, `the-superlative` | **3-Second Rule** stop-scroll + **What-Why Combo**, rapid **Rollercoaster rehooking** every 1–2 beats, **Audience = Hero** | **High**: candid banter, self-deprecation, Rule of Three, warm conversational punches | **Verified** if citing studies/metrics; **Experience/Logic** (`--no-sources`) for personal essays | `editor-film-pro`: `investigative` or `talking_head` / `create-video-content`: `dark_doc` |

---

## 2. Act-by-Act Narrative Structures

### A. `dark_doc` — Scale, Mechanism & Failure
1. **0–15 s Dramatic Scale / Crisis Hook**: Open *in media res* at the physical extreme or exact moment something failed. Pair with a sharp `2d_anim` cross-section/crisis animation + `hud` + primary `reference` proof (`stabilo`) per [visual-direction.md](visual-direction.md) (never internet stock B-roll or Nano Banana AI images).
2. **Baseline (Only What Explains the Failure)**: Why engineers trusted the design—cut routine construction/budget dates that don't drive the failure.
3. **Escalation (Chain of Small Decisions)**: Layer each variable clearly. Visual cues (`[ON SCREEN: ...]`) alternate between bespoke `2d_anim` cause-and-effect schematics, `reference` primary reports (`capture_ref` + `stabilo`), and `chart`/`counter` data beats.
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
1. **0–15 s Human Anchor or Paradox**: Start with one person facing an impossible choice, or a famous myth overturned by the actual text—backed by archival `capture_ref` + `stabilo` and a `compare` / `2d_anim` timeline ([visual-direction.md](visual-direction.md)), never internet stock footage or Nano Banana illustrations.
2. **World & Stakes (No Textbook Preamble)**: Briefly establish why that moment mattered without turning into a birth-date/geography summary—cut any research trivia that doesn't drive the conflict.
3. **Turning Points from the Source**: Follow the sequence in `brief.md`. Flag clearly when stepping outside the primary record (*"Dalam versi yang lebih belakangan..."* / *"Later retellings add..."*).
4. **~45% Midpoint Turn**: The betrayal, miscalculation, or reversal of fortune.
5. **Resolution & Legacy**: What actually happened at the end, tied back to the opening line.

### D. `fiction_philosophy` — Conflict, Turn & Resonance
1. **0–15 s Scene / Question Hook**: Start mid-scene with an immediate emotional or philosophical friction—never start with dictionary definitions.
2. **Desire & Obstacle**: Who wants what, and what internal or external force resists them.
3. **~45% Midpoint Turn**: A realization, encounter, or reversal that reframes the problem.
4. **Climax**: The decisive choice or moment of stillness.
5. **Final Line**: One resonant sentence that lingers after the video ends.

### E. `creator_story` — Modern & Authority Storytelling (Audience Centric + 6-Step + 5-Retention Engine)
Full rules in [references/modern-storytelling.md](modern-storytelling.md):
0. **Audience Centric Zero-to-Hero Map (Pre-Ideation)**: Define **Siapa** (tone/vocabulary), **Kenapa** (negative Zero pain points), **Mau Apa** (Hero goal), **Biar Apa** (deeper motivation for new angles), and **Problem** (blockers). Derive candidate titles from **Problem × Biar Apa** angles.
1. **One Sentence Authority (`Message Statement`)**: Lock 1 clear sentence (*Problem → Solution* or *Before → After*) from the Audience Centric map before scripting; accept raw **Spiral Writing** brain-dumps to keep voice authentic.
2. **0–3 s The 3-Second Rule**: Stop the scroll (*"Ini apaan nih?"*) with a direct question, contrarian claim, specific number, earned superlative, or weird/unexpected `[ON SCREEN: ...]` visual. Zero greetings.
3. **Setup — The What-Why Combo**: Open with **What happens + Why it matters to the viewer**—never mundane *When & Where* (*"Kemarin aku di kantor..."*).
4. **Body — 3C Conflict Bridge & Rollercoaster Arc**: Structure beats as **Context → Conflict → Conclusion** and avoid a flat *kora-kora* single arc. Replace linear `lalu`/`dan`/`and then` chains with tension/causal connectors (`tapi`, `ternyata`, `oleh karena itu`, `but`, `turns out`, `therefore`).
5. **Conflict & Value Documentation — Hero vs "Villain"**: Frame **the Audience as the Hero**, their core obstacle (*rasa malas*, *nunda-nunda*, *perfeksionis*, broken habit) as the **Villain**, and **you (the Creator) as the Guide** sharing real failures/ongoing problems (**Value Documentation**) to earn trust.
6. **Edit-to-Kill, Intonation & Easy-to-Share Close**: Cut any beat that fails the deletion test (*"If cut, does it still connect?"*), add optional `[DELIVERY: ...]` pacing cues + **Voice Memo Self-Test**, and close on **one crisp, screenshot-worthy sentence**.

---

## 3. Duration Targets (`--format`)

| Format Preset | Target Runtime | `scriptcheck.py` Word Range | Ideal Use |
|---|---|---|---|
| `short` | 45–60 sec | 100–240 words | Standalone Shorts/Reels story, single twist or micro-mystery |
| `mini` | 5–8 min | 750–1,300 words | Tight mini-documentary, focused historical episode, creepypasta |
| `deep` | 10–20+ min | 1,500–3,500 words | Full *Lemmino*/*Depth Theory* deep dive, multi-act true crime |
