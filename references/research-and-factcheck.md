# Research & Independent Fact-Checking (`sourcekit.py`)

A factual storytelling channel lives or dies on trust: what you say happened must match the record. When the topic belongs to `dark_doc`, `history_myth`, or real-world `horror_mystery` (true crime / historical disasters), run this two-pass discipline. For `fiction_philosophy` or openly fictional horror, skip the external source gate and pass `--no-sources` to `scriptcheck.py`.

## 1. Gather Primary Sources

Prefer primary records over secondary summaries or other YouTube videos:
- Official incident reports (NTSB, NOAA, court transcripts, black-box logs), peer-reviewed papers, museum/archive records, or public-domain translations (Project Gutenberg, sacred-texts.com, archive.org).
- Use `search_web` to verify exact dates, numbers, names, and official records.
- If working from a long plain-text book, transcript, or report (`source.txt`), index and cite it with `sourcekit.py`:

```bash
python3 $SKILL_DIR/scripts/sourcekit.py index source.txt
python3 $SKILL_DIR/scripts/sourcekit.py find source.txt "phrase"
python3 $SKILL_DIR/scripts/sourcekit.py show source.txt "BAB III > Pasal 2"
python3 $SKILL_DIR/scripts/sourcekit.py show source.txt 1200-1320
```

`sourcekit.py` recognizes both English headings (`BOOK`, `PART`, `CHAPTER`, `CANTO`, `SECTION`, `ACT`, `SCENE`) and Indonesian headings (`BAB`, `PASAL`, `BAGIAN`, `EPISODE`, `ADEGAN`, `SURAT`, `KITAB`, `AYAT`), or any custom regex via `--heading`.

## 2. Write the Research Brief (`brief.md`)

Before drafting the script, compile `brief.md` inside the project folder:
1. **Source Metadata**: Title, edition/translator/agency, year, URLs.
2. **Chronology / Events in Order**: Each key event with exact citation (line numbers, page, or URL).
3. **Verifiable Figures & Quotes**: Exact numbers, measurements, and short direct quotes worth using.
4. **The Careful List**:
   - What is disputed, missing, or uncertain in the record.
   - Popular myths or later retellings that contradict the primary source (if mentioned in the script, label them explicitly as popular myth or later tradition).

**Rule**: Nothing factual enters the script unless it is in `brief.md` or verified directly from a real source.

## 3. Independent Fact-Check Gate (`factcheck.md`)

Whoever drafted the script should not be the one grading it on memory. Launch a fresh `research` subagent (or a clean verification pass reading only the script and the sources) with this checklist:

1. Check every factual claim in the script (who, when, where, numbers, cause-and-effect, quotes, order of events).
2. Classify each claim:
   - `SUPPORTED` — directly backed by the cited source/line range.
   - `NOT IN SOURCE` — invented detail or unattributed popular lore.
   - `CONTRADICTED` — the source says otherwise.
   - `OVERSTATED` — true in spirit, but exaggerated or made more certain than the evidence supports.
   - `FLAGGED` — present in a source, but editors/investigators mark it disputed.
3. Write the verdict table and counts to `factcheck.md`. Do **not** silently edit the script without noting what changed.

**Gate**: Do not hand over a factual script as "recording-ready" while any `CONTRADICTED` claim remains, and resolve or transparently qualify every `NOT IN SOURCE` / `OVERSTATED` / `FLAGGED` line.
