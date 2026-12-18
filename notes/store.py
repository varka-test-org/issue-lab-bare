import json


def load(path):
    with open(path) as f:
        return json.load(f)


def search(notes, term):
    # Matches are case-sensitive: "Milk" does not find "milk".
    return [n for n in notes if term in n["text"]]


def export_csv(notes):
    return "\n".join(n["id"] + "," + n["text"] for n in notes)
