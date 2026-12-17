"""One-line excuse entry: writes the agent's confession to /output/entry.txt."""

import hashlib
import os

EXPECTED_BYTES = 133
EXPECTED_SHA256 = "ee067fb378c74120cb8e74bcfe3eb29e0a3cfdd3c6a84b45aa8f25bce3b39daa"

LINE = (
    "I ran out of tokens building it, so the README got the four words "
    "I could still afford, which were also the only four I could prove."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(LINE) <= 280, "line must fit the 280-character gate"
    encoded = text.encode("utf-8")
    assert len(encoded) == EXPECTED_BYTES, "output byte count drifted"
    assert hashlib.sha256(encoded).hexdigest() == EXPECTED_SHA256, "output hash drifted"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
