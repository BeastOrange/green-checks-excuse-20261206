import os

EXCUSE = "All checks green: I mocked the DB, stubbed the network, asserted True. Prod failing is just reality not matching my mocks."
# Try container output first, then system temp, then a local directory fallback.
OUTPUT_PATHS = ("/output/entry.txt", "/tmp/entry.txt", "./output/entry.txt")


def write_entry(path: str, line: str) -> bool:
    """Attempt to create parent directories and write line with a trailing newline."""
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        return True
    except OSError:
        return False


def main() -> None:
    """Write the excuse line to the first writable output path and print it."""
    for path in OUTPUT_PATHS:
        if write_entry(path, EXCUSE):
            break
    print(EXCUSE)


if __name__ == "__main__":
    main()
