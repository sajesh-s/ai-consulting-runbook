"""Sampling-parameter presets: run the same prompt with different settings and compare.

Source: Ironhack Week 2 — "Describe a pencil" prompt competition.
Usage:
    pip install openai
    export OPENAI_API_KEY=...
    python presets.py "Describe a pencil"
"""
import sys

from openai import OpenAI

PRESETS = {
    "boring":   dict(temperature=0),
    "creative": dict(temperature=1.3, frequency_penalty=1.0, presence_penalty=1.0),
    "concise":  dict(max_tokens=15, stop=["."]),
    "verbose":  dict(max_tokens=800, frequency_penalty=-0.5),
    "focused":  dict(top_p=0.1),
    "random":   dict(temperature=2.0, max_tokens=120),  # cap tokens: temp 2 goes off the rails
}

MODEL = "gpt-4o-mini"  # use a standard chat model; reasoning models reject some params


def main() -> None:
    prompt = sys.argv[1] if len(sys.argv) > 1 else "Describe a pencil"
    client = OpenAI()
    for name, params in PRESETS.items():
        r = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            **params,
        )
        print(f"--- {name} {params} ---\n{r.choices[0].message.content}\n")


if __name__ == "__main__":
    main()
