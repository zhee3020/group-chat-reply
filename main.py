import os

ENTRY = "Locking this thread with love: decision made, screenshots saved, we reconvene when someone brings facts instead of vibes."


def validate(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert len(text.split()) <= 25, "entry must be at most 25 words"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
