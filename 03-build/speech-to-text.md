# Speech-to-text (STT) with Whisper

`Status: tested` · **Source:** Ironhack Week 1, Day 5 — STT-TTS (4 Dec 2026); Lab M1.07 · **Last updated:** 2026-12-08

## Problem it solves
Turning recordings (meetings, calls, interviews) into searchable, timestamped text — the input for summaries, search, analytics or a voice agent.

## Basics worth knowing
- Digital audio = a sound wave sampled into an array of numbers; the **sample rate** is how often it's sampled.
- Two model families: **CTC / encoder-only** (Wav2Vec2, HuBERT — predicts characters, hands-on, fine-tunable) and **seq2seq encoder-decoder** (Whisper — log-mel spectrogram in, text tokens out).

| Model (per course slides) | Company | WER | Special feature |
|---|---|---|---|
| Whisper | OpenAI | 4–8% | 680k hours of training audio |
| Conformer | Google | 3–6% | Real-time capable |
| Wav2Vec2 | Meta | 5–8% | Self-supervised |
| SpeechT5 | Microsoft | 4–7% | Unified model |

Whisper sizes: tiny 39M (mobile/edge) · base 74M · small 244M (good balance) · medium 769M · large 1.55B (best accuracy, slowest).

## What breaks speech recognition (ask about these in discovery)
Multiple / overlapping speakers · code-switching between languages · domain jargon (medical, legal) · children's speech · emotional speech (crying, shouting) · non-standard speech (stutters, disabilities) · old or noisy recordings.

## Measuring quality
- **WER** = (Substitutions + Deletions + Insertions) / words in the reference. Lower is better. **Word accuracy** = 1 − WER.
- **CER** = same at character level; WER > CER, because one wrong letter makes a whole word wrong.
- Always compare against a **human reference transcript** of a sample.

## Steps
1. **Load and inspect** the audio (pydub): duration, channels, sample rate.
2. **Transcribe a short clip without a prompt**, then **with a prompt** (glossary of names and jargon). Compare both to a human reference with WER.
3. **Chunk long recordings** (API file-size limit): cut **at pauses**, not at fixed times, so words aren't split.
4. **Transcribe each chunk with `response_format="verbose_json"`** to get segment timestamps; pass the end of the previous chunk's text as the next chunk's prompt for continuity.
5. **Add each chunk's start offset** so timestamps are relative to the whole recording.
6. **Export** TXT (read/search), SRT (subtitles), JSON (for other programs).
7. **Spot-check** a few timestamps by playing the audio with the SRT.

## Code
- Lab M1.07 — prompted vs unprompted, WER, silence-based chunking, timestamp offsets, TXT/SRT/JSON export: [`whisper_stt.ipynb`](https://github.com/sajesh-s/ironhack-day5-lab-whisper-stt/blob/lab-m1-07-whisper-stt/whisper_stt.ipynb) — key functions `find_cut_point`, `split_audio`, `transcribe_with_timestamps`, `word_error_rate`, `export_srt`
- Example outputs: [`outputs/`](https://github.com/sajesh-s/ironhack-day5-lab-whisper-stt/tree/lab-m1-07-whisper-stt/outputs)

## Gotchas
- **Silence thresholds depend on the recording.** "16 dB below average" found no pauses on a hissy 1967 tape; 12 dB did. Measure, don't assume.
- **Prompts fix names, not hearing errors.** "lead" → "lid", "shore" → "show" survived prompting.
- **No speaker labels** in whisper-1 — use a diarization model/service if the client needs "who said what".
- Segment timestamps are coarse (~1 s).
- The glossary only reaches chunk 1 if later chunks get the previous text as prompt — consider glossary + previous text.

## Cost & scale notes
Billed per audio minute. A 2-hour meeting ≈ 12 ten-minute chunks; same offset logic, but test at full length before quoting.

## Related
- [Text-to-speech](text-to-speech.md)
