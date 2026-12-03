import os

# Entry reproducer: copies entry.txt to the grader output directory.
# The one-line entry is the whole submission; nothing else is generated.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        # One clean line: strip stray whitespace, keep exactly one newline.
        f.write(text.strip() + "\n")


if __name__ == "__main__":
    main()
