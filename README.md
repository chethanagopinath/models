# Model Experiments

This repo holds my experiments with open AI models.
Each experiment is small and runs on its own.
The goal is to learn how apps use models and how to serve them at scale.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Experiments

| # | Folder | Model type | What it does |
|---|--------|-----------|--------------|
| 01 | `experiments/01-mood-detector` | Text classification | Reads typed text and labels the mood. |
| 02 | `experiments/02-serve-mood-api` | Text classification | Serves the mood model behind a FastAPI endpoint. |

## How to add an experiment

1. Copy `experiments/_template` to a new folder, like `experiments/03-my-idea`.
2. Write the code in `main.py`.
3. Fill in the notes in the folder's `README.md`.
4. Add a row to the table above.

## Ideas for next experiments

- Embeddings: find similar sentences by meaning.
- Speech to text: transcribe a short audio file with Whisper.
- Image tagging: label photos with a vision model.
- Serving: run a model with vLLM and load test it.
- Quantization: compare speed and quality of a full model and a smaller version.
