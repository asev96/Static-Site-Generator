


def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            cleaned = line.strip("# ")
            return cleaned

    raise Exception("no h1 heading")
