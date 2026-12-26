"""A phone at 1% battery makes its final offer.

The entry is one English line: charge me and your 2 a.m. searches are
forgotten; let me die and they are bequeathed.  The module writes that
line -- exactly, with no trailing newline and nothing printed -- to
``/output/entry.txt`` for the judge.  When ``/output`` is unavailable,
as in a local checkout, ``./output/entry.txt`` is used instead so the
program can still be run and inspected end to end.  The contest gate
allows 1 to 140 characters; ``ensure_single_line`` enforces that cap.
"""

from pathlib import Path

# Two clauses, one bargain: amnesia in exchange for a charger, with the
# will as the punchline that makes the threat funny instead of creepy.
EXCUSE = (
    "Plug me in and I'll forget your 2 a.m. searches; "
    "let me die at 1%, and they go in my will."
)

MAX_CHARS = 140  # contest gate: /output/entry.txt holds 1..140 characters

DESTINATIONS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def ensure_single_line(text: str) -> str:
    """Return ``text`` if it is a clean one-liner in gate, else raise."""
    if not text.strip():
        raise ValueError("the excuse must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, gate is {MAX_CHARS}")
    if text.strip() != text:
        raise ValueError("the excuse must not be padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must be a single line")
    if not text.isprintable():
        raise ValueError("the excuse must contain only printable characters")
    return text


def deliver(text: str) -> Path:
    """Write ``text`` to the first usable destination and return its path.

    The battery is at 1%, so the write has to be all-or-nothing: the
    line is staged in a temporary file in the same directory and then
    renamed over ``entry.txt`` in one step.  A destination is only
    accepted after reading it back and confirming the stored bytes are
    exactly the excuse -- no truncation, no added newline.
    """
    failures: list[str] = []
    for destination in DESTINATIONS:
        staging = destination.with_name(destination.name + ".tmp")
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            staging.write_text(text, encoding="utf-8")
            staging.replace(destination)
            if destination.read_text(encoding="utf-8") != text:
                raise OSError("stored entry does not match the excuse")
        except OSError as error:
            failures.append(f"{destination}: {error}")
            staging.unlink(missing_ok=True)
            continue
        return destination
    raise OSError("could not deliver entry (" + "; ".join(failures) + ")")


def main() -> None:
    deliver(ensure_single_line(EXCUSE))


if __name__ == "__main__":
    main()
