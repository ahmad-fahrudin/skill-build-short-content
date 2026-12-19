#!/usr/bin/env python3
"""generate_vo.py - Standalone full-GPU Indonesian TTS preview for create-script-short.

Helps you hear the exact tone, pacing (~170 WPM Bang David cadence), and beat pauses
directly from a finished `.md`, `.txt`, or `.json` script.

100% standalone inside create-script-short (zero imports from other skills).

Usage:
    ~/.editorial-raea/venv/bin/python scripts/generate_vo.py --check-gpu
    ~/.editorial-raea/venv/bin/python scripts/generate_vo.py --list-presets
    ~/.editorial-raea/venv/bin/python scripts/generate_vo.py \
        --script path/to/naskah.md \
        --out path/to/vo_preview.wav \
        --preset id-david \
        --engine piper

Engines:
  - piper (default, 100% offline NVIDIA GPU):
      Requires onnxruntime-gpu (CUDAExecutionProvider) + piper_tts (`use_cuda=True`)
      + local `.onnx` voice model in ~/.editorial-raea/voices/ (e.g. id_ID-news_tts-medium.onnx).
      Word-level alignment uses faster-whisper (`device="cuda"`, `compute_type="int8"`).
      Strictly NO CPU fallback — fails loudly if CUDA or the model is unavailable.
  - edge-tts (optional free Microsoft cloud neural TTS):
      More expressive Indonesian inflection (`id-ID-ArdiNeural`) with native WordBoundary
      timestamps. Note: synthesis runs remotely on Microsoft servers (not local GPU).
"""
import argparse
import asyncio
import json
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

try:
    import numpy as np
except ImportError:
    np = None  # allows pure-stdlib unit tests of parse_script / PRESETS

SR = 48000
VOICES_DIR = Path.home() / ".editorial-raea/voices"

PRESETS = {
    "id-david": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+14%",
        "pitch": "-1Hz",
        "length_scale": 0.76,
        "pause_after": 0.28,
        "lang": "id",
        "desc": "Tempo cepat ~170 WPM ala Bang David (tegas, ngalir, padat)",
    },
    "id-david-rant": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+18%",
        "pitch": "+0Hz",
        "length_scale": 0.70,
        "pause_after": 0.22,
        "lang": "id",
        "desc": "Mode geregetan / anti-gimmick ala Bang David (lebih ngebut)",
    },
    "id-david-story": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+10%",
        "pitch": "-2Hz",
        "length_scale": 0.84,
        "pause_after": 0.34,
        "lang": "id",
        "desc": "Mode cerita fakta & analogi santai ala Bang David",
    },
}

MOODS = {
    "tegas":  ("+14%", "-1Hz", 0.76),
    "sarkas": ("+10%", "-2Hz", 0.82),
    "kaget":  ("+16%", "+1Hz", 0.73),
    "santai": ("+6%",  "-1Hz", 0.86),
    "urgent": ("+20%", "+2Hz", 0.68),
}


def strip_markdown_wrapper(raw: str) -> str:
    """Keep only the spoken script body from templates/script-output.md files."""
    # Drop everything from `## Sumber` (or `## Sources`) onward
    raw = re.split(r"(?im)^\s*##\s*(?:sumber|sources)\b.*$", raw, maxsplit=1)[0]
    cleaned_lines = []
    for line in raw.splitlines():
        st = line.strip()
        # Skip markdown headings, Caption line, and horizontal rules used as wrappers
        if st.startswith("#"):
            continue
        if re.match(r"^[-_*]{3,}$", st):
            continue
        if re.match(r"^\*\*\s*caption\s*:\s*\*\*", st, re.I):
            continue
        if re.match(r"^caption\s*:", st, re.I):
            continue
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines).strip()


def parse_script(path: Path, default_pause: float = 0.28):
    """Parse `.md`, `.txt`, or `.json` script into spoken narration beats."""
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        beats = data if isinstance(data, list) else data.get("beats", [])
        out = []
        for idx, b in enumerate(beats, 1):
            txt = str(b.get("text", "")).strip()
            if not txt:
                continue
            out.append({
                "id": b.get("id") or f"b{idx:02d}",
                "text": txt,
                "pause_after": float(b.get("pause_after", default_pause)),
                "rate": b.get("rate"),
                "pitch": b.get("pitch"),
                "length_scale": b.get("length_scale"),
                "voice": b.get("voice"),
            })
        return out

    raw = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".md":
        raw = strip_markdown_wrapper(raw)

    blocks = re.split(r"(?:\r?\n\s*---\s*\r?\n|\r?\n\s*\r?\n)", raw.strip())
    beats = []
    for blk in blocks:
        lines = [ln.strip() for ln in blk.splitlines() if ln.strip() and not ln.strip().startswith("#")]
        if not lines:
            continue
        txt = " ".join(lines)
        pause = default_pause
        rate = None
        pitch = None
        length_scale = None
        voice = None

        m_pause = re.search(r"\[pause\s+([0-9.]+)\s*(ms|s)?\]", txt, re.I)
        if m_pause:
            val = float(m_pause.group(1))
            unit = (m_pause.group(2) or "s").lower()
            pause = val / 1000.0 if unit == "ms" else val
            txt = re.sub(r"\[pause\s+[0-9.]+\s*(?:ms|s)?\]", "", txt, flags=re.I).strip()

        m_voice = re.search(r"\[voice\s+([^\]]+)\]", txt, re.I)
        if m_voice:
            voice = m_voice.group(1).strip()
            txt = re.sub(r"\[voice\s+[^\]]+\]", "", txt, flags=re.I).strip()

        m_mood = re.search(r"\[mood\s+([a-zA-Z_-]+)\]", txt, re.I)
        if m_mood:
            md = m_mood.group(1).lower()
            if md in MOODS:
                rate, pitch, length_scale = MOODS[md]
            txt = re.sub(r"\[mood\s+[a-zA-Z_-]+\]", "", txt, flags=re.I).strip()

        m_rate = re.search(r"\[rate\s+([+-]?\d+%)\]", txt, re.I)
        if m_rate:
            rate = m_rate.group(1)
            txt = re.sub(r"\[rate\s+[+-]?\d+%\]", "", txt, flags=re.I).strip()

        m_pitch = re.search(r"\[pitch\s+([+-]?\d+Hz)\]", txt, re.I)
        if m_pitch:
            pitch = m_pitch.group(1)
            txt = re.sub(r"\[pitch\s+[+-]?\d+Hz\]", "", txt, flags=re.I).strip()

        # Strip leftover markdown emphasis markers so TTS never reads asterisks aloud
        txt = txt.replace("*", "").replace("`", "")
        txt = re.sub(r"\s+", " ", txt).strip()
        if txt and not re.fullmatch(r"[-_=*\s]+", txt):
            beats.append({
                "id": f"b{len(beats) + 1:02d}",
                "text": txt,
                "pause_after": pause,
                "rate": rate,
                "pitch": pitch,
                "length_scale": length_scale,
                "voice": voice,
            })
    return beats


def require_cuda_provider():
    """Preload NVIDIA CUDA libraries and enforce CUDAExecutionProvider (no CPU fallback)."""
    try:
        import onnxruntime as ort
    except ImportError as exc:
        sys.exit(f"GPU TTS ERROR: onnxruntime-gpu is not installed in this Python env ({exc}).")
    if hasattr(ort, "preload_dlls"):
        try:
            ort.preload_dlls()
        except Exception:
            pass
    providers = ort.get_available_providers()
    if "CUDAExecutionProvider" not in providers:
        sys.exit(
            f"GPU TTS ERROR: CUDAExecutionProvider not available (found: {providers}). "
            "CPU fallback is disabled by the Mandatory NVIDIA GPU Policy."
        )
    return ort.__version__, providers


def find_piper_model(lang: str, explicit_model: str | None) -> Path:
    if explicit_model:
        p = Path(explicit_model).expanduser().resolve()
        if not p.exists():
            sys.exit(f"Piper model not found: {p}")
        return p
    if not VOICES_DIR.exists():
        sys.exit(f"No offline Piper voices found in {VOICES_DIR}. Download id_ID-news_tts-medium.onnx there.")
    models = sorted(VOICES_DIR.glob("*.onnx"))
    if not models:
        sys.exit(f"No .onnx voice models found in {VOICES_DIR}.")
    lang_prefix = f"{lang}_"
    match = [m for m in models if m.name.lower().startswith(lang_prefix)]
    return match[0] if match else models[0]


def decode_to_pcm_stereo(src: Path) -> "np.ndarray":
    if np is None:
        sys.exit("numpy is required to synthesize audio. Run with ~/.editorial-raea/venv/bin/python")
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
        capture_output=True, check=True,
    ).stdout
    if not raw:
        return np.zeros((0, 2), dtype=np.float32)
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def estimate_words_proportional(text: str, t0: float, t1: float):
    tokens = [w for w in text.split() if w]
    if not tokens:
        return []
    weights = [max(len(re.sub(r"\W", "", w)), 1) for w in tokens]
    tot = sum(weights)
    dur = max(t1 - t0, 0.05)
    cur = t0
    words = []
    for w, wt in zip(tokens, weights):
        dt = dur * wt / tot
        words.append({"w": w, "t0": round(cur, 3), "t1": round(cur + dt, 3), "conf": 0.9})
        cur += dt
    return words


def align_words_whisper_cuda(wav_path: Path, lang: str, model_name: str = "small"):
    """Align spoken words strictly on NVIDIA CUDA (no CPU fallback)."""
    from faster_whisper import WhisperModel
    require_cuda_provider()
    model = WhisperModel(model_name, device="cuda", compute_type="int8")
    segs, _ = model.transcribe(str(wav_path), language=lang, word_timestamps=True)
    words = []
    for s in segs:
        for w in (s.words or []):
            txt = w.word.strip()
            if txt:
                words.append({
                    "w": txt,
                    "t0": round(float(w.start), 3),
                    "t1": round(float(w.end), 3),
                    "conf": round(float(w.probability), 3),
                })
    return words


def run_piper_gpu(beats, model_path: Path, default_length_scale: float, td: Path):
    """Synthesize every beat locally using Piper ONNX strictly on NVIDIA CUDA."""
    require_cuda_provider()
    try:
        from piper_tts.voice import PiperVoice
        from piper_tts import SynthesisConfig
    except ImportError:
        from piper.voice import PiperVoice
        from piper import SynthesisConfig

    voice = PiperVoice.load(str(model_path), use_cuda=True)

    audio_chunks = []
    words_out = []
    beats_out = []
    cur_t = 0.0
    for b in beats:
        wav_p = td / f"{b['id']}.wav"
        ls = float(b["length_scale"] if b["length_scale"] is not None else default_length_scale)
        syn_cfg = SynthesisConfig(length_scale=ls, normalize_audio=True)
        with wave.open(str(wav_p), "wb") as wf:
            voice.synthesize_wav(b["text"], wf, syn_config=syn_cfg)
        pcm = decode_to_pcm_stereo(wav_p)
        dur = len(pcm) / SR
        audio_chunks.append(pcm)
        wc = len(b["text"].split())
        beats_out.append({
            "id": b["id"],
            "t0": round(cur_t, 3),
            "t1": round(cur_t + dur, 3),
            "duration": round(dur, 3),
            "words": wc,
            "wpm": round(wc / max(dur / 60.0, 1e-3), 1),
            "pause_after": b["pause_after"],
            "text": b["text"],
        })
        words_out.extend(estimate_words_proportional(b["text"], cur_t, cur_t + dur))
        cur_t += dur
        if b["pause_after"] > 0:
            n_sil = int(round(b["pause_after"] * SR))
            audio_chunks.append(np.zeros((n_sil, 2), dtype=np.float32))
            cur_t += n_sil / SR

    full_pcm = np.concatenate(audio_chunks, axis=0) if audio_chunks else np.zeros((0, 2), dtype=np.float32)
    return full_pcm, words_out, beats_out


async def synth_edge_beat(text: str, voice: str, rate: str, pitch: str, mp3_path: Path):
    import edge_tts
    comm = edge_tts.Communicate(text, voice=voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    word_events = []
    with open(mp3_path, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                t0 = chunk["offset"] / 10_000_000.0
                dur = chunk["duration"] / 10_000_000.0
                w_txt = chunk["text"].strip()
                if w_txt:
                    word_events.append({"w": w_txt, "t0": t0, "t1": t0 + max(dur, 0.04), "conf": 1.0})
    return word_events


def reattach_punctuation(script_text: str, word_events: list) -> list:
    if not word_events:
        return []
    orig_tokens = [t for t in script_text.split() if t]
    if len(orig_tokens) == len(word_events):
        return [{"w": orig, "t0": ev["t0"], "t1": ev["t1"], "conf": ev["conf"]} for orig, ev in zip(orig_tokens, word_events)]
    return word_events


def run_edge_tts(beats, default_voice: str, default_rate: str, default_pitch: str, td: Path):
    async def _all():
        sem = asyncio.Semaphore(6)

        async def _one(b):
            mp3 = td / f"{b['id']}.mp3"
            async with sem:
                ev = await synth_edge_beat(
                    b["text"],
                    b["voice"] or default_voice,
                    b["rate"] or default_rate,
                    b["pitch"] or default_pitch,
                    mp3,
                )
            return (mp3, ev)

        return await asyncio.gather(*(_one(b) for b in beats))

    raw_res = asyncio.run(_all())
    audio_chunks = []
    words_out = []
    beats_out = []
    cur_t = 0.0
    for b, (mp3, ev) in zip(beats, raw_res):
        pcm = decode_to_pcm_stereo(mp3)
        dur = len(pcm) / SR
        ev_clean = reattach_punctuation(b["text"], ev)
        if ev_clean:
            for w in ev_clean:
                words_out.append({
                    "w": w["w"],
                    "t0": round(cur_t + w["t0"], 3),
                    "t1": round(cur_t + min(w["t1"], dur), 3),
                    "conf": w["conf"],
                })
        else:
            words_out.extend(estimate_words_proportional(b["text"], cur_t, cur_t + dur))

        audio_chunks.append(pcm)
        wc = len(b["text"].split())
        beats_out.append({
            "id": b["id"],
            "t0": round(cur_t, 3),
            "t1": round(cur_t + dur, 3),
            "duration": round(dur, 3),
            "words": wc,
            "wpm": round(wc / max(dur / 60.0, 1e-3), 1),
            "pause_after": b["pause_after"],
            "text": b["text"],
        })
        cur_t += dur
        if b["pause_after"] > 0:
            n_sil = int(round(b["pause_after"] * SR))
            audio_chunks.append(np.zeros((n_sil, 2), dtype=np.float32))
            cur_t += n_sil / SR

    full_pcm = np.concatenate(audio_chunks, axis=0) if audio_chunks else np.zeros((0, 2), dtype=np.float32)
    return full_pcm, words_out, beats_out


def write_wav_stereo(path: Path, audio: "np.ndarray"):
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = float(np.abs(audio).max()) if len(audio) else 0.0
    if peak > 0.95:
        audio = audio * (0.95 / peak)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(audio, -1.0, 1.0) * 32767).round().astype("<i2").tobytes())


def check_gpu_env():
    ort_ver, providers = require_cuda_provider()
    has_piper = False
    try:
        import piper_tts  # noqa: F401
        has_piper = True
    except ImportError:
        try:
            import piper  # noqa: F401
            has_piper = True
        except ImportError:
            pass
    has_whisper = False
    try:
        import faster_whisper  # noqa: F401
        has_whisper = True
    except ImportError:
        pass
    models = sorted(p.name for p in VOICES_DIR.glob("*.onnx")) if VOICES_DIR.exists() else []
    print(f"onnxruntime-gpu : {ort_ver} ({', '.join(providers)})")
    print(f"piper_tts       : {'OK' if has_piper else 'MISSING'}")
    print(f"faster-whisper  : {'OK' if has_whisper else 'MISSING'}")
    print(f"voices dir      : {VOICES_DIR} -> {models if models else 'EMPTY'}")
    if not (has_piper and models):
        sys.exit("GPU TTS NOT READY: install piper-tts and download an Indonesian .onnx voice model.")
    print("GPU TTS READY (strict CUDA mode, no CPU fallback)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--script", help="Path to finished script (.md, .txt, or .json)")
    ap.add_argument("--out", help="Output preview WAV path (default: <script_stem>.wav next to script)")
    ap.add_argument("--preset", choices=list(PRESETS), default="id-david")
    ap.add_argument("--engine", choices=["piper", "edge-tts"], default="piper",
                    help="piper (default, offline full-GPU CUDA) or edge-tts (cloud expressive neural)")
    ap.add_argument("--voice", help="Override edge-tts voice ID (default from preset)")
    ap.add_argument("--rate", help="Override edge-tts rate (e.g. +14%%)")
    ap.add_argument("--pitch", help="Override edge-tts pitch (e.g. -1Hz)")
    ap.add_argument("--length-scale", type=float, help="Override Piper length_scale (<1.0 faster, >1.0 slower)")
    ap.add_argument("--piper-model", help="Explicit path to local Piper .onnx voice model")
    ap.add_argument("--no-align", action="store_true", help="Skip faster-whisper CUDA word alignment on Piper output")
    ap.add_argument("--lead-silence", type=float, default=0.18)
    ap.add_argument("--tail-silence", type=float, default=0.45)
    ap.add_argument("--list-presets", action="store_true")
    ap.add_argument("--check-gpu", action="store_true")
    a = ap.parse_args()

    if a.list_presets:
        for k, v in PRESETS.items():
            print(f"{k:16} edge={v['voice']} ({v['rate']}, {v['pitch']}) | piper_ls={v['length_scale']} | {v['desc']}")
        return

    if a.check_gpu:
        check_gpu_env()
        return

    if not a.script:
        ap.error("--script is required (unless --list-presets or --check-gpu is passed)")

    script_path = Path(a.script).expanduser().resolve()
    if not script_path.exists():
        sys.exit(f"Script not found: {script_path}")

    preset = PRESETS[a.preset]
    beats = parse_script(script_path, default_pause=preset["pause_after"])
    if not beats:
        sys.exit(f"No spoken beats parsed from {script_path}")

    out_wav = Path(a.out).expanduser().resolve() if a.out else script_path.with_suffix(".wav")
    voice = a.voice or preset["voice"]
    rate = a.rate or preset["rate"]
    pitch = a.pitch or preset["pitch"]
    length_scale = a.length_scale if a.length_scale is not None else preset["length_scale"]
    lang = preset["lang"]
    used_voice = voice

    with tempfile.TemporaryDirectory() as td_str:
        td = Path(td_str)
        if a.engine == "piper":
            model_p = find_piper_model(lang, a.piper_model)
            used_voice = model_p.name
            pcm, words, beat_times = run_piper_gpu(beats, model_p, length_scale, td)
        else:
            print("NOTE: --engine edge-tts synthesizes on Microsoft's free cloud (not local GPU).", file=sys.stderr)
            pcm, words, beat_times = run_edge_tts(beats, voice, rate, pitch, td)

    lead_n = int(round(max(a.lead_silence, 0.0) * SR))
    tail_n = int(round(max(a.tail_silence, 0.0) * SR))
    lead_t = lead_n / SR
    full_pcm = np.concatenate([
        np.zeros((lead_n, 2), dtype=np.float32),
        pcm,
        np.zeros((tail_n, 2), dtype=np.float32),
    ], axis=0)

    for w in words:
        w["t0"] = round(w["t0"] + lead_t, 3)
        w["t1"] = round(w["t1"] + lead_t, 3)
    for bt in beat_times:
        bt["t0"] = round(bt["t0"] + lead_t, 3)
        bt["t1"] = round(bt["t1"] + lead_t, 3)

    write_wav_stereo(out_wav, full_pcm)

    if a.engine == "piper" and not a.no_align:
        words = align_words_whisper_cuda(out_wav, lang)

    dur_s = len(full_pcm) / SR
    total_words = sum(bt["words"] for bt in beat_times)
    spoken_s = sum(bt["duration"] for bt in beat_times)
    actual_wpm = round(total_words / max(spoken_s / 60.0, 1e-3), 1)

    beats_json = out_wav.with_suffix(".beats.json")
    words_json = out_wav.with_suffix(".words.json")
    beats_json.write_text(json.dumps({
        "engine": a.engine,
        "preset": a.preset,
        "voice": used_voice,
        "duration": round(dur_s, 3),
        "spoken_duration": round(spoken_s, 3),
        "total_words": total_words,
        "actual_wpm": actual_wpm,
        "beats": beat_times,
    }, indent=1, ensure_ascii=False), encoding="utf-8")
    words_json.write_text(json.dumps({
        "engine": a.engine,
        "preset": a.preset,
        "voice": used_voice,
        "language": lang,
        "words": words,
    }, indent=1, ensure_ascii=False), encoding="utf-8")

    print(
        f"wrote {out_wav} ({dur_s:.2f} s total, {spoken_s:.2f} s spoken, "
        f"{total_words} words, {actual_wpm} WPM, engine={a.engine}, voice={used_voice})"
    )
    print(f"wrote {beats_json} & {words_json}")


if __name__ == "__main__":
    main()
