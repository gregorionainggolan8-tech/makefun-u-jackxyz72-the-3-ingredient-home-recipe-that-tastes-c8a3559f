#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one recipe line (at most 160 characters) to /output/entry.txt,
falling back to ./entry.txt when /output is not writable (local runs).
Deterministic, standard library only, no network or model calls.

Three ingredients only: spaghetti, butter, white miso. The trick is
browning the butter to nutty amber and whisking the miso in with a
splash of hot pasta water, which emulsifies into a glossy, silky sauce
that clings to every strand -- cheap pantry staples, fine-dining depth.
"""

LINE = (
    "Miso brown-butter spaghetti: brown butter till nutty-amber, "
    "whisk in white miso + a splash of pasta water, toss till "
    "glossy, silky, clinging to each strand."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip() == LINE
    last_error = None
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(LINE + "\n")
            return
        except OSError as exc:  # /output missing or unwritable locally
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
