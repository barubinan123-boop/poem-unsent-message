"""Write one poem about the last message never sent.

Reads nothing, needs no network, writes exactly one file:
``/output/entry.txt`` — the poem, plain UTF-8 text, 300 characters.

The poem is written verbatim from a single constant, so every run
produces byte-identical output: no timestamps, no randomness, no input.

Run it with:

    python3 main.py
"""

from pathlib import Path

# The poem itself, "Delivered": eight lines about a message sent to a
# dead sister's number and answered only by a delivery receipt.
# The text below is the entry verbatim — do not alter a single character.
POEM = """Three years after Ana's funeral,
I typed happy birthday, sis on her number
and watched the tick turn blue.
Delivered, it said. Delivered.
I have sent her forty-one messages since —
the dog, the rent, the rain in March —
and every one arrives somewhere
where somebody, maybe Ana, reads them twice."""

# Fixed output location expected by the runner. The parent directory is
# created on demand, and the write is a single deterministic UTF-8 write.
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
