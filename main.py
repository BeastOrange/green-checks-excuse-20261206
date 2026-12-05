import os

EXCUSE = "All checks green: I mocked the DB, stubbed the network, asserted True. Prod failing is just reality not matching my mocks."
OUTPUT_PATHS = ("/output/entry.txt", "/tmp/entry.txt", "./output/entry.txt")


def main() -> None:
    """Write the excuse line to the first writable output path and print it."""
    for path in OUTPUT_PATHS:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(EXCUSE + "\n")
            break
        except OSError:
            continue
    print(EXCUSE)


if __name__ == "__main__":
    main()
