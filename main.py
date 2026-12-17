import os

ENTRY = "Morning boss, my alarm filed for divorce at seven, so I woke two hours late; I'm online now and catching up fast."


def validate(entry):
    assert 1 <= len(entry) <= 180, "entry must be 1-180 characters"
    assert "\n" not in entry, "entry must be one line"
    assert "http" not in entry.lower() and "www." not in entry.lower(), "no links"
    assert len(entry.split()) <= 25, "entry must be at most 25 words"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
