"""Experiment 01: detect the mood of typed text with an open Hugging Face model."""

from transformers import pipeline

MODEL = "j-hartmann/emotion-english-distilroberta-base"


def main():
    print(f"Loading model: {MODEL}")
    classifier = pipeline("text-classification", model=MODEL, top_k=3)
    print("Type a sentence. Type 'quit' to stop.\n")

    while True:
        text = input("> ").strip()
        if text.lower() in {"quit", "exit"}:
            break
        if not text:
            continue
        for result in classifier(text)[0]:
            print(f"  {result['label']:<10} {result['score']:.2f}")


if __name__ == "__main__":
    main()
