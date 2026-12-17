# Entry polished after a first run.
"""A one-line umbrella excuse for make.fun."""

ENTRY = "Vanished? Please—I got adopted by a taxi, permanently lent to a cousin, then my ribs filed for divorce; when rain showed up, I exercised my right to remain retired."

assert len(ENTRY) <= 280

import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
