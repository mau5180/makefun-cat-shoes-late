"""Cat Sat on Your Shoes - entry.

Prints the entry (109 characters).
"""

ENTRY = 'My cat is asleep on my shoes, and moving her would void the only peace treaty this household has ever signed.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
