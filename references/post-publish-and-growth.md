# Post-Record, Packaging & Channel Growth Playbooks

All tools live in `$SKILL_DIR/scripts/`. Always read `$SKILL_DIR/voice.md` before drafting titles, chapters, descriptions, or comment replies so everything stays in the creator's voice.

---

## 1. Content Planning (`yt-plan`)
Before planning a week or month, ask two questions: **how many hours do you actually have**, and **what is already half-done**?
- **Storytelling cadence**: One strong standalone main story per week beats a rushed daily schedule or a multi-part numbered series (standalone stories allow any viewer to enter cold).
- **Build Shorts from the main video**, not from scratch, using `shorts.py`.
- For sourced topics, budget a dedicated research day (`sourcekit.py` + `brief.md`) before scripting.

## 2. Outlier & Niche Research (`swipe.py`)
Raw view counts measure channel size, not story ideas. Score videos against **their own channel's median** (minimum 4 videos per channel; Shorts and long-form are medianed separately):

```bash
yt-dlp --flat-playlist -J "https://www.youtube.com/@channel/videos" > channel.json
python3 $SKILL_DIR/scripts/swipe.py channel.json --min 2.0
```

- Public listings only (never logged-in cookies or credentials).
- Study outliers for **packaging shape and narrative angle**, never to clone someone else's script with names swapped.

## 3. Title & Thumbnail Packaging (`title.py`)
Title and thumbnail are read in one glance; never spend both surfaces repeating the exact same words.

```bash
python3 $SKILL_DIR/scripts/title.py titles.txt --thumb "THREE WORDS"
```

- Write 10 candidate titles, lint all 10, present the top 3 with their mobile (~40 char) and desktop (~60 char) cutoffs.
- Thumbnail text: **max 3 words**, high contrast at mobile feed size, carrying the tension/emotion/visual contrast that the title leaves unsaid.
- When the top two options are close, recommend YouTube Studio's native Title/Thumbnail A/B test instead of trusting a heuristic score alone.

## 4. Raw Transcript Cut List (`deadair.py`)
Turn any `.srt`, `.vtt` (including YouTube auto-captions), or Whisper `.json` into a timeline cut list before editing (or pass straight to `editor-film-pro`'s `rough_cut.py` for automated talking-head cutting):

```bash
python3 $SKILL_DIR/scripts/deadair.py transcript.srt --floor 0.45
```

Finds `DEAD` (silences trimmed from the middle so speakers keep a natural breath), `FILLER` (supports Indonesian, English, Spanish, Hindi, Nepali), and `REPEAT` (abandoned false starts, keeping the complete take).

## 5. YouTube Chapters (`chapters.py`)
Draft chapters from pause + topic-shift boundaries and verify YouTube's strict rules (`00:00` first entry, >= 3 chapters, each >= 10 seconds, ascending order):

```bash
python3 $SKILL_DIR/scripts/chapters.py transcript.srt --target 7
```

Always rewrite `draft_title` into crisp 3–5 word story beat titles in the creator's voice (avoid spoilers in chapter names).

## 6. Shorts Extraction (`shorts.py`)
Find self-contained 20–55 s spans inside a long storytelling video:

```bash
python3 $SKILL_DIR/scripts/shorts.py transcript.srt --top 5
```

- Every extracted Short needs a **brand-new opening line** (scored with `hookscore.py --mode story`) because a Shorts viewer lacks the prior 5 minutes of context.
- Keep Shorts under 60 s when using licensed/BGM music to avoid Content ID blocks.
- Add 2-second on-screen hook text (different from the spoken line) and note how a `9:16` crop affects framing.

## 7. SEO & Description (`yt-seo`)
- **First 2 lines** (visible above `...more`): state the story's core search query and intrigue cleanly without spoiling the twist.
- Include chapters, primary source citations (for sourced docs/history), and 1–3 relevant hashtags.
- Tags: max ~15 spelling variants / proper names / topic terms (tags play a minimal discovery role—never stuff unrelated keywords).

## 8. Audience Retention Diagnosis (`retention.py`)
Diagnose a Studio Audience Retention CSV export (seconds, `m:ss`, percent, or `0..1` ratio):

```bash
python3 $SKILL_DIR/scripts/retention.py retention.csv --duration 600 --transcript transcript.srt
```

- **HOOK LEAK (>25% lost in first 30 s)**: Rewrite and re-test the first 15 seconds.
- **CLIFFS (sharp single drops)**: Inspect `--transcript` quote at that second; cut the tangent or sluggish transition there.
- **SLIDE (steady middle decay)**: Pacing problem, not topic problem—tighten paragraph transitions and visual changes rather than adding more exposition.

## 9. Comment Triage (`yt-comment`) & Channel Audit (`yt-audit`)
- **Comments**: Group into *Questions* (answer & mine for next story ideas), *Corrections* (verify and thank plainly if right), *Praise* (reply specifically, <30 words), and *Bait* (ignore). Pick 1 question or thoughtful viewer theory to pin.
- **Channel Audit**: Inspect the last 10 titles (`title.py`), feed-size thumbnail legibility, first 15 s of the last 3 videos (`hookscore.py --mode story`), upload consistency, and retention CSV — then deliver **one** highest-leverage fix for this week rather than a 20-item checklist.
