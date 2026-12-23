"""Empty-mug text entry: one text message, at most 160 characters.

The mug texts its owner at 3 PM in lowercase texting voice: empty
since 11, the coffee ring on the desk is the evidence, and one refill
makes the evidence stop. Begging, specific, no wasted characters.
"""

from pathlib import Path

ENTRY = (
    "hey. it's me, your mug. empty since 11, coffee ring on your desk "
    "getting darker. kettle's right there — one refill and i stop "
    "leaving evidence."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 160
REQUIRED_TERMS = ("mug", "empty", "refill")


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks a brief rule."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    lowered = text.lower()
    for term in REQUIRED_TERMS:
        if term not in lowered:
            raise ValueError(f"entry must mention {term!r}")
    if "http" in lowered or "#" in text:
        raise ValueError("no URLs or hashtags")
    if text != text.strip():
        raise ValueError("no padding whitespace")
    if not text.endswith("."):
        raise ValueError("entry should end as a complete sentence")
    if "  " in text:
        raise ValueError("single spaces only, it is one text message")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"empty-mug ready ({len(final)}/{MAX_CHARS} chars): {final}")


if __name__ == "__main__":
    main()
