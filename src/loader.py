def load_documents():
    with open("data/docs.txt", "r", encoding="utf-8") as file:
        text = file.read()

    return text