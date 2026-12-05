# 01: Mood detector

**Model:** `j-hartmann/emotion-english-distilroberta-base`
**Type:** Text classification, single-label (7 emotions: anger, disgust, fear, joy, neutral, sadness, surprise)

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python experiments/01-mood-detector/main.py
```

## Results (2026-12-05)

| Input | Top 1 | Top 2 | Top 3 | Note |
|-------|-------|-------|-------|------|
| This is nice | joy 0.92 | neutral 0.06 | surprise 0.01 | Clear sentence, high confidence. |
| ugh | disgust 0.53 | neutral 0.21 | anger 0.11 | One word, little context, scores spread out. |
| Why is the world in a constantly changing state | surprise 0.58 | neutral 0.30 | anger 0.05 | "Why" questions map to surprise. No label for curious or tired. |
| Oh great, another Monday | joy 0.92 | neutral 0.04 | surprise 0.03 | Sarcasm fails. The model reads "great", not the tone. |
| I got the job but I will miss my team | sadness 0.99 | neutral 0.00 | joy 0.00 | Mixed feelings collapse to one label. "But" moves weight to the second half. |

## What I learned

- The model only knows its 7 labels and its training data. It does not understand meaning.
- Sarcasm needs context and tone. This model does not have that.
- Single-label models force scores to add up to 1, so emotions compete. Mixed feelings need a multi-label model.
- Non-English words (like "laya") get cut into subword pieces, and the model guesses. This model is English only.

## Setup notes (macOS)

- macOS uses `python3`, not `python`. Inside the venv, `python` and `pip` work.
- The warning "You are sending unauthenticated requests to the HF Hub" is safe to ignore. Run `hf auth login` with a free Read token to remove it.
- The first run downloads about 330 MB. Later runs load from the cache.

## Next idea

Experiment 03: compare models on the same hard sentences (sarcasm, mixed feelings, Hinglish, "laya"):
- `SamLowe/roberta-base-go_emotions` (multi-label, 28 emotions)
- `cardiffnlp/twitter-xlm-roberta-base-sentiment` (multilingual sentiment)
- `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` (multilingual zero-shot, my own labels)
