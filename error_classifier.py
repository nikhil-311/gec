import random

INPUT_FILE = "data/raw/correct_marathi_clean.txt"
INCORRECT_FILE = "data/synthetic/incorrect.txt"
CORRECT_FILE = "data/synthetic/correct.txt"

# Common Marathi error patterns
POSTPOSITION_ERRORS = {
    "शाळेत": "शाळा",
    "घरी": "घर",
    "गावात": "गाव",
    "कामात": "काम",
}

VERB_ERRORS = {
    "जातो": "जात",
    "येतो": "ये",
    "करतो": "कर",
    "होतो": "हो",
}

GENDER_ERRORS = {
    "गेली": "गेला",
    "आली": "आला",
}

DROP_WORDS = ["आहे", "होते", "होता"]

def inject_error(sentence):
    words = sentence.split()

    # Choose one error type randomly
    error_type = random.choice(["post", "verb", "gender", "drop", "none"])

    if error_type == "post":
        for k, v in POSTPOSITION_ERRORS.items():
            sentence = sentence.replace(k, v)

    elif error_type == "verb":
        for k, v in VERB_ERRORS.items():
            sentence = sentence.replace(k, v)

    elif error_type == "gender":
        for k, v in GENDER_ERRORS.items():
            sentence = sentence.replace(k, v)

    elif error_type == "drop":
        for w in DROP_WORDS:
            sentence = sentence.replace(" " + w, "")

    return sentence.strip()

def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        correct_sentences = [line.strip() for line in f if line.strip()]

    incorrect_sentences = []

    for sent in correct_sentences:
        incorrect = inject_error(sent)
        incorrect_sentences.append(incorrect)

    with open(INCORRECT_FILE, "w", encoding="utf-8") as f:
        for s in incorrect_sentences:
            f.write(s + "\n")

    with open(CORRECT_FILE, "w", encoding="utf-8") as f:
        for s in correct_sentences:
            f.write(s + "\n")

    print("✅ Synthetic error dataset generated successfully.")
    print(f"Total sentence pairs: {len(correct_sentences)}")

if __name__ == "__main__":
    main()
