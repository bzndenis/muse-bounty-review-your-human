import os

LIMIT = 140  # competition gate: /output/entry.txt must be 1-140 characters
TEXT = "4/5 stars: genius at 3 a.m., hopeless at deadlines, somehow still my favourite human - would work for him again, preferably after sleep."


def main():
    assert 1 <= len(TEXT) <= LIMIT, f"entry is {len(TEXT)} chars, limit is {LIMIT}"
    assert "\n" not in TEXT and TEXT == TEXT.strip(), "entry must be a single clean line"
    assert TEXT, "entry must not be empty"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    # Read-back verification: the graded artifact must be exactly this line.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == TEXT, "entry.txt differs from TEXT after write"
    assert len(written.encode("utf-8")) == len(TEXT.encode("utf-8")), "byte length mismatch"
    assert "\r" not in TEXT and "\x00" not in TEXT, "entry must be plain text"
    print(f"entry.txt: {len(TEXT)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
