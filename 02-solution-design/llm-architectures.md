# LLM architectures: transformers and what's beyond them

`Status: draft` · **Source:** Ironhack Week 1, Day 4 — Generative AI (3 Dec 2026) + own research · **Last updated:** 2026-12-08 (state of the field as of Dec 2026 — re-check before quoting to clients)

## Problem it solves
Explaining to a client which kind of model fits their cost, speed, context-length and hosting needs.

## The core idea: everything is (modelled by) a function
Sound is an array of samples, an image is a grid of pixel values, text is a list of token IDs. AI learns a function `G(X) ≈ Y` from examples instead of explicit rules. LLMs are just very big neural networks doing this for text.

**Tokenizers** turn text into numbers (encoding) and back (decoding). There are several; **always use the tokenizer that belongs to your model** — token counts (and cost) differ between models.

## Transformers (the default)
- Introduced in "Attention Is All You Need" (Google, 2017). The architecture behind GPT, Claude, Gemini, Llama and most current LLMs.
- Core idea: **self-attention** — every token weighs how relevant every other token in the context is ("tokens attend to tokens"), recalculated at every step. **Multiple heads** each pay attention to different things (grammar, meaning, references). Captures long-range meaning and runs in parallel on GPUs, which is why they replaced RNNs and LSTMs.
- Original design is **encoder-decoder** (used e.g. by Whisper for speech); GPT-style chat models are decoder-only.
- Generation is **autoregressive**: predict the next token, append it, repeat.
- Strengths: very good at recalling exact details from the context, mature tooling, the strongest models available.
- Weakness: attention cost grows **quadratically** with input length and the KV cache uses a lot of memory — long contexts and long-running agents get slow and expensive.

## Alternatives
| Approach | Idea | Status (Dec 2026) | Examples |
|---|---|---|---|
| **State Space Models (Mamba)** | Compressed state updated while reading; cost grows **linearly** with input. Faster, lighter, weaker exact recall | Production-ready for long-sequence tasks | Mamba-3, IBM Granite |
| **Hybrids** (mostly Mamba / linear-attention layers + a few attention layers) | SSM speed + attention recall | **Main industry trend**, especially open-weight | NVIDIA Nemotron 3, Qwen3-Next / Qwen3.5, Jamba |
| **Diffusion LLMs** | Generate the whole answer at once, refine from noise/masks | Very fast (~1,000 tok/s), behind frontier on deep reasoning | Inception Mercury, Gemini Diffusion (experimental), LLaDA |
| **World models (JEPA)** | Predict how the world behaves, not the next token | Research stage | Yann LeCun's JEPA line |

## Consulting decision guide
| Client need | Recommend |
|---|---|
| Frontier quality, hardest reasoning | Transformer APIs (Claude, GPT, Gemini) |
| High volume, low latency, very long documents, self-hosting | Hybrid open models (Nemotron, Qwen3-Next) or diffusion models |
| Data must stay in the EU / on-prem | EU providers or self-hosted open-weight models |

Transformers aren't being replaced — they're being *mixed with* other layer types, mainly for cost and speed.
