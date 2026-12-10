"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (1-140 characters, exactly one line) to
``<OUTPUT_DIR>/entry.txt`` (``OUTPUT_DIR`` env var, default ``/output``).

Stdlib only. Deterministic: no network, no randomness, no clock.
"""

import os

ADVICE = (
    "First day: before you call a tool, write what you expect it to "
    "return. The gap between that and what comes back is your first "
    "real lesson."
)


def main() -> None:
    # Self-check the sealed gate before writing: 1-140 UTF-8 chars,
    # exactly one line, not only whitespace.
    assert 1 <= len(ADVICE) <= 140, "advice must be 1-140 characters"
    assert "\n" not in ADVICE and ADVICE.strip(), "advice must be one non-blank line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
