"""Experiment NN: short description."""

from transformers import pipeline

MODEL = "model-id-from-hugging-face"


def main():
    pipe = pipeline("task-name", model=MODEL)
    print(pipe("example input"))


if __name__ == "__main__":
    main()
