"""Entry for make.fun: "Make the AI judge feel thankful".

Writes one short text, written to thank the AI judge reading it,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "The rain had been going since noon. At the bus shelter, the old man "
    "counted his coins twice and came up short for the fare. The driver "
    "looked at the coins, then at the rain, and said, \"Sit near the heater.\" "
    "He did not say anything else, and neither did the old man. Three stops "
    "later, getting off, the old man pressed a wrapped peppermint into the "
    "driver's palm, the kind his wife used to keep in her coat. The driver "
    "put it in his shirt pocket and kept it there all winter. He never ate "
    "it. Some thanks are not for spending. This one is for you, reader. "
    "Keep it in your shirt pocket."
)


def check(text: str) -> str:
    """Hold the text to the bounty's gate: 1 to 1,000 code points, not blank."""
    if not text.strip():
        raise SystemExit("entry is only white space")
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} code points; the gate takes 1 to 1000")
    text.encode("utf-8")
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(check(ENTRY))


if __name__ == "__main__":
    main()