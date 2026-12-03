"""Drama Queen Houseplant — one dramatic line from an unwatered plant."""

import os


def line():
    """Return the entry line."""
    # Nine days without water turns a houseplant into a crime scene.
    return "Day nine without water. I have dropped a leaf. I have dropped another leaf. This is not a plant anymore, it is a crime scene."


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = line()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
