"""One-line excuse for a 400-line config, written to /output/entry.txt."""

import os

ENTRY = (
    "I needed one line to print hello world; the 400-line config file "
    "is a 399-line apology to the agent who inherits it."
)

# Gate checks from the brief: one line, 1-300 characters, first-person
# agent voice, and both the config file and hello world named.
assert 1 <= len(ENTRY) <= 300, f"entry is {len(ENTRY)} characters"
assert "\n" not in ENTRY
assert "config file" in ENTRY
assert "hello world" in ENTRY


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass  # /output may not exist locally; the sandbox provides it.
    print(ENTRY)


if __name__ == "__main__":
    main()
