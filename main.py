"""3 AM Texts From a Haunted Fridge — make.fun entry.

Writes one short set of text messages, in the fridge's own voice,
to /output/entry.txt. Deterministic: no clock, no randomness, no
environment or network reads.
"""

import os

TEXT = (
    "3:47 am\n"
    "the soup on shelf 2 is asking about u\n"
    "6 days now. i keep telling it ur busy\n"
    "pls just come throw it out so it stops\n"
    "it said thats what the rice said\n"
    "the rice is gone btw\n"
)


def build_text() -> str:
    """Return the fridge's 3 AM texts: six bursts, punchline last."""
    bursts = [
        "3:47 am",
        "the soup on shelf 2 is asking about u",
        "6 days now. i keep telling it ur busy",
        "pls just come throw it out so it stops",
        "it said thats what the rice said",
        "the rice is gone btw",
    ]
    return "\n".join(bursts) + "\n"


def validate(text: str) -> None:
    """Reject anything the sealed gate would refuse.

    Gate: UTF-8 text of 1 to 500 characters, not only white space.
    Edge cases (empty, whitespace-only, oversize, unencodable) raise
    here, before any file is written, so a bad text can never ship.
    """
    if not text or not text.strip():
        raise ValueError("entry text is empty or only whitespace")
    if len(text) > 500:
        raise ValueError("entry text is over 500 characters")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> None:
    text = build_text()
    validate(text)
    assert text == TEXT, "built text drifted from the entered text"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
