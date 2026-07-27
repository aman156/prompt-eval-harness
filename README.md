# Prompt Eval Harness

A reusable tool that scores prompt versions against a test set, so you can
choose prompts based on **data, not vibes**.

## What it does
- Maintains a registry of versioned prompts
- Runs each version against a shared test set
- Scores outputs with pluggable scorers (exact-match, contains)
- Reports a ranked comparison so the best-performing prompt is obvious

## Why it matters
Most LLM work treats prompts as guesswork. This harness treats them as
testable artifacts — the same way software is tested — letting you detect
regressions and prove which prompt version actually performs best.

## Example result
v2_strict 100% ████████████████████
v3_fewshots 100% ████████████████████
v1_basic 0%
The basic prompt scores 0% not because its answers are wrong, but because it
wraps them in unparseable markdown — exactly the kind of failure automated
scoring catches that eyeballing misses.

## Stack
Python 3 · Anthropic Claude API · python-dotenv

## Structure
- `prompts.py` — versioned prompt registry
- `test_cases.py` — the evaluation test set
- `scorers.py` — pluggable scoring functions
- `harness.py` — the evaluation engine
- `main.py` — CLI report with ranked results

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
Add your key to `.env`:

## Run
```bash
python3 main.py
```

## Extending
Add a new prompt version to `prompts.py` or a new case to `test_cases.py` —
the harness picks them up automatically with no code changes.