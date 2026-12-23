"""That Tuesday -- writes the entry text to /output/entry.txt."""
import os

TEXT = 'I should have said yes to coffee that Tuesday, before we both got too proud to ask again.'
LIMIT = 300


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= LIMIT and TEXT.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
