import time
import os
import json


SENTENCE_LIMIT = 30
MODEL_PATH = os.path.join("models", "trained_data.json")


def load_dataset():
    with open(MODEL_PATH, "r", encoding="utf8") as file:
        return json.load(file)


model = load_dataset()


def predict_next_word(model, word: str):
    if word not in model:
        return None
    options = model[word]
    return max(options, key=options.get)


while True:
    inp = input(">>> ").strip().lower()
    currentWord = inp

    for _ in range(SENTENCE_LIMIT):
        next_word = predict_next_word(model, currentWord)
        if not next_word:
            break

        print(next_word, end=" ", flush=True)
        time.sleep(0.2)

        currentWord = next_word

    print()
