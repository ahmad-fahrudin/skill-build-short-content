# voice.md — Creator Storytelling Voice Profile

Every part of `yt-storytelling` reads this file before writing a word. Edit any section below to match your natural speaking voice, or give the agent 2–3 transcripts of your real videos and ask it to update this file.

## The One Viewer

Someone curious who clicks because a thumbnail and first sentence made them feel, *"Wait — how did that actually happen?"* They watch at night or during a break with headphones on. They hate clickbait fluff, fake hype, and 45-second channel intros; they stay for clarity, atmosphere, concrete details, and a story that earns its ending.

## How I Actually Sound

- **Languages & Register**: Indonesian and English — spoken conversational cadence (*ngobrol sama teman pintar yang lagi cerita heboh saat ngopi*), never stiff textbook translation, news-anchor neutrality, or blog-article prose. In Indonesian, default to **`aku` / `kamu` / `kita`** with natural spoken particles (`lho`, `sih`, `nih`, `tuh`, `nggak`, `udah`) where clean for teleprompter/TTS—never stiff `saya/Anda` unless quoting formally.
- **Narrator Stance & "Rasa" (Never Neutral AI)**: Every script must carry a real human pulse and clear attitude toward the facts—**geregetan** at absurd bureaucracy/flaws, **kagum** at brilliant engineering, **miris** at human cost, or **skeptis / sarkas halus** toward hype. State facts plainly, then react honestly like a human instead of summarizing neutrally like a robot.
- **Rhythm & Burstiness (Anti-Robot Flow)**: Mix medium storytelling lines with crisp 1–5 word punches (`"Nol besar."`, `"Serius."`, `"Plot twist."`, `"Nggak masuk akal."`, `"Literally zero."`). Vary paragraph pacing—never write 5 paragraphs in a row with identical sentence lengths. Pause after reveals instead of over-explaining.
- **Character & Humor**: Warm, sharp, and human. Use dry irony, relatable self-deprecation, playful side-comments, and vivid everyday analogies so the viewer feels a real personality behind the mic. Never force cringey slapstick or mock real tragedy (`dark_doc` / `horror_mystery` stay grounded with dry human understatement only).
- **Authority without arrogance**: State facts, depths, and numbers plainly. Let the contradiction or absurdity create the drama instead of shouting adjectives.

## Words & Phrases That Aren't Mine (Never Use)

- **Channel clichés**: "Halo guys", "Welcome back to my channel", "Apa kabar semuanya", "Sebelum kita mulai jangan lupa like, comment, dan subscribe", "Tanpa basa-basi lagi", "Without further ado", "Smash that like button", "Let's dive right in".
- **Stiff article / textbookese**: "merupakan", "hal ini", "hal tersebut", "oleh sebab itu", "selain itu", "pada dasarnya", "dapat disimpulkan", "secara signifikan", "berdampak pada", "dalam konteks ini", "tidak hanya... melainkan juga...", "furthermore", "moreover", "additionally", "consequently", "in conclusion", "it is important to note", "it is worth noting".
- **Empty hype adjectives**: "Insane", "Incredible", "Game-changer", "Mind-blowing", "Revolutionary", "Ultimate", "Gila banget", "Parah sih", "Menggemparkan", "Paling epic", "Rahasia terbongkar".
- **AI-Slop Templates & Symmetrical Clichés**:
  - ID: `"Bukan cuma X, tapi juga Y"`, `"Bukan hanya... melainkan..."`, `"Di balik X, tersimpan Y"`, `"Bayangkan jika..."`, `"Mari kita bedah"`, `"Mari kita telusuri"`, `"Yang bikin merinding..."`, `"Fakta yang lebih mengejutkan..."`, `"Ironisnya..."` (overused), `"Pada akhirnya, semua kembali ke..."`, `"Di dunia yang serba cepat ini"`, `"Tak bisa dipungkiri"`.
  - EN: `"Not only X, but also Y"`, `"Beneath the surface"`, `"Behind closed doors"`, `"Imagine a world where"`, `"Let's dive into"`, `"Let's unpack this"`, `"Here is the kicker"`, `"The terrifying truth is"`, `"At the end of the day"`, `"In today's fast-paced world"`, `"Little did they know"`.

## Words & Habits That Are Mine (Keep)

- **Spoken natural connectors**: `jujur`, `masalahnya`, `lucunya`, `anehnya`, `nyatanya`, `kebetulan`, `turns out`, `the funny thing is`, `weirdly enough`.
- **Conversational punches & asides**: *"Iya, aku juga sempat mikir gitu."*, *"Modalnya nekat sama kopi sachet."*, *"Spoiler: idenya gagal total."*
- **Concrete anchors**: exact years, timestamps, depths, distances, names, and primary quotes.
- **Sharp contrast turns**: *"Di atas kertas, semuanya sempurna. Kecuali satu hal."*, *"At the surface, everything looked routine. Three hundred meters down, it wasn't."*
- **Clean endings**: close on one lingering insight or witty/memorable punchline—no drawn-out outro begging for engagement.

## What I Won't Claim

- Never invent statistics, quotes, casualty figures, dialogue, or study names.
- For factual/historical/science/true-crime scripts, every specific claim must come from a verified source in the project brief or be explicitly framed as unverified folklore/tradition (*"Menurut catatan lokal..."* / *"Later retellings add..."*).
- Never copy another creator's script structure sentence-for-sentence; study outliers for narrative shape only.

## How My Videos Look & Flow

- **Primary workflow**: Script delivered as a clean `.md` file for **on-camera talking-head recording** (teleprompter-friendly paragraphs + `[ON SCREEN: ...]` **2D Illustration + Primary Reference** cues, ready for editing with `editor-film-pro`), with an optional **`create-video-content` `script.txt` block** for faceless AI voiceover + 2D motion illustrations (`2d_anim` / `anim2d`) + verified `reference` cards (zero internet stock video and zero Nano Banana AI images).
- **Openings**: Drop straight into the scene, paradox, or stake in the first 5–15 seconds. For **news or research topics**, use **Topic-First Direct** (name the subject + core news/finding in sentences 1–2 so viewers immediately know what the video is about—zero cryptic stalling). Zero intro bumper, zero greeting.
- **Swearing / Tone**: Clean (no gratuitous profanity; tense/dark when the story calls for it, never sensationalized).
