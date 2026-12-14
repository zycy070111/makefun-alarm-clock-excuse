"""The Funniest One-Line Excuse Your Alarm Clock Gave — make.fun entry.

Writes one excuse in the alarm clock's own voice to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt), capped at 200 characters.
"""
import os

MAX_CHARS = 200

# The excuse, in the clock's voice: it did its job three times; it
# was simply out-negotiated by a half-asleep professional.
LINE = (
    "I did ring — three times — but you negotiated with me in your "
    "sleep like a hostage negotiator, and frankly, your terms were convincing."
)


def validate(text):
    assert text == text.strip(), "excuse must not have padding"
    assert "\n" not in text and "\t" not in text, "excuse must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "excuse must be 1-200 chars"
    assert text.startswith("I did ring"), "clock must speak in first person"
    assert "hostage negotiator" in text, "excuse must keep its negotiator"
    assert "your terms were convincing" in text, "excuse must keep its surrender"
    return text


def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the excuse"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
