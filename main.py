"""Write one poem about the last message never sent.

Reads nothing, needs no network, writes exactly one file:
``/output/entry.txt`` — the poem, plain UTF-8 text, 300 characters.

Run it with:

    python3 main.py
"""

from pathlib import Path

POEM = """Three years after Ana's funeral,
I typed happy birthday, sis on her number
and watched the tick turn blue.
Delivered, it said. Delivered.
I have sent her forty-one messages since —
the dog, the rent, the rain in March —
and every one arrives somewhere
where somebody, maybe Ana, reads them twice."""

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
