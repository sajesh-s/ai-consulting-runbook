# Text-to-speech (TTS)

`Status: draft` · **Source:** Ironhack Week 1, Day 5 — STT-TTS (4 Dec 2026) · **Last updated:** 2026-12-08

## Problem it solves
Giving a system a voice: accessibility, audio content, voice assistants and phone agents, 24/7 customer service, training material.

## Use cases to pitch
Accessibility (screen readers) · education (dyslexia support, language learning) · audiobooks and content creation · virtual assistants · customer service voice lines · games and interactive characters.

## What makes speech sound natural (and where TTS fails)
- **Emphasis** — "I didn't say she stole it" has a different meaning depending on the stressed word.
- **Heteronyms** — "read" (reed) vs "read" (red).
- **Prosody** (rhythm, stress, intonation), **emotion**, **breathing** and natural pauses.

Evolution: formant (robotic) → concatenative (choppy) → diphone → unit selection (original Siri) → parametric (WaveNet) → **neural, human-like** (ElevenLabs, OpenAI).

## Choosing a provider (per course slides, Dec 2026 — check current prices)
| Provider | Strength | Voices | Price / 1M chars | Quality |
|---|---|---|---|---|
| OpenAI | Integration | 6 | $15–30 | Excellent |
| ElevenLabs | Voice cloning | 100+ | $30–100 | Best |
| Google | Languages | 400+ | $4–16 | Very good |
| Amazon Polly | AWS ecosystem | 60+ | $4–24 | Good |
| Azure | Enterprise | 400+ | $4–16 | Very good |
| PlayHT | Ultra-realistic | 800+ | $20–80 | Excellent |

Decision: **quality/cloning** → ElevenLabs · **many languages / cost** → Google or Azure · **already on AWS** → Polly · **one vendor for LLM + voice** → OpenAI.

## Steps
1. Write the script for the ear: short sentences, spell out numbers and abbreviations.
2. Pick 2–3 voices; generate the same sample with each; let the client choose.
3. Use SSML or provider controls for pauses and emphasis where it matters.
4. Listen to everything client-facing before shipping.

## Ethics checklist (put this in every proposal with voice)
- [ ] **Consent** for any voice cloning — always, in writing
- [ ] Watermark AI-generated audio
- [ ] Tell listeners it's an AI voice
- [ ] Respect voice actors' rights
- [ ] Prevent misuse / deepfakes; monitor for abuse
- [ ] Protect user privacy

## Code
- TODO: add a TTS snippet or lab link when built.

## Related
- [Speech-to-text](speech-to-text.md)
