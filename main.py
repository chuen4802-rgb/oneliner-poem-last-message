"""Write one poem about the last message that was never sent.

Running this program produces /output/entry.txt: a short free-verse poem
about a draft typed at 2 a.m. and left unsent. The poem tries to make the
reader feel the message itself, rather than explain it.
"""

import os

POEM = """I typed it at 2 a.m., then watched the cursor blink,
three small words that never learned to swim.
The draft is still there, a small unlit room —
I miss you, folded, in the dark, unsent.
"""


def main() -> None:
    text = POEM.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"poem must be 1-1000 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
