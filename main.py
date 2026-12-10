"""Write the one-line late excuse entered for the make.fun bounty."""

import os
from pathlib import Path

EXCUSE = (
    "A pigeon stole my bus pass, looked me dead in the eye, "
    "and commuted without me."
)
MAX_CHARACTERS = 120


def output_directory():
    """Return MAKEFUN_OUTPUT_DIR when set, otherwise this script's folder."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def check_excuse(text):
    """Guard the two hard rules of the brief: one line, at most 120 chars."""
    if not text.strip():
        raise ValueError("The excuse must not be empty.")
    if "\n" in text or "\r" in text:
        raise ValueError("The excuse must be exactly one line.")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"The excuse is {len(text)} characters; the limit is "
            f"{MAX_CHARACTERS}."
        )
    return text


def main():
    # The joke is deliberately visual and specific: a petty theft, direct
    # eye contact, then the insult of the bird taking the commute instead.
    # It lands in one breath and needs no setup or explanation.
    excuse = check_excuse(EXCUSE)
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(excuse + "\n", encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    main()
