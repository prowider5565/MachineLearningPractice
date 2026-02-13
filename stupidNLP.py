import re
import os
import json

DATASET_PATH = os.path.join("models", "example_book.txt")


def read_book():
    with open(DATASET_PATH, "r") as file:
        for line in file:
            for token in line.split():
                yield token


def normalize_word(token):
    pattern = r"[A-Za-z]+(?:'[A-Za-z]+)?"
    matches = re.findall(pattern, token)
    return matches[0].lower() if matches else ""


def train():
    inMemoryMap = {}
    previous = None

    for token in read_book():
        word = normalize_word(token)
        if not word:
            continue

        if previous is not None:
            if previous not in inMemoryMap:
                inMemoryMap[previous] = {}

            if word not in inMemoryMap[previous]:
                inMemoryMap[previous][word] = 1
            else:
                inMemoryMap[previous][word] += 1

        previous = word

    return inMemoryMap


trained_data = train()
TRAINED_DATA_PATH = os.path.join("models", "trained_data.json")


with open(TRAINED_DATA_PATH, "w", encoding="utf-8") as f:
    json.dump(trained_data, f, indent=4, ensure_ascii=False)
