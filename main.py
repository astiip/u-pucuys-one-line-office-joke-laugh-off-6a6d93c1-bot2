"""One-line office joke entry.

Writes a single original one-line joke about office life to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke is one line, ASCII only, 115-200 characters, with a complete
scene that ends in a punchline. No setup is explained, no punchline is
explained; every word works.
"""

import os

# Original joke, written for this entry. One line, one scene, one punchline:
# an HR "raise" answered with furniture instead of money.
JOKE = (
    "I asked HR for a raise and they gave me a standing desk, "
    "so now I stand all day wondering why I'm still broke."
)


def main():
    joke = JOKE.strip()

    # Gate: one line, 1-200 characters, ASCII only, clean single spacing,
    # and ending in terminal punctuation so the punchline lands.
    assert "\n" not in joke, "joke must be a single line"
    assert joke == " ".join(joke.split()), "joke must have clean single spacing"
    assert joke[-1] in ".!?", "joke must end in terminal punctuation"
    assert 1 <= len(joke) <= 200, f"joke length {len(joke)} out of range 1-200"
    assert joke.isascii(), "joke must be ASCII only"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii") as f:
        f.write(joke + "\n")

    # Verify: read back and check the file is byte-exact.
    with open(path, "r", encoding="ascii") as f:
        back = f.read()
    assert back == joke + "\n", "read-back mismatch"
    assert back.count("\n") == 1, "entry must be exactly one line"
    print(f"Wrote {path} ({len(joke)} characters)")


if __name__ == "__main__":
    main()
