"""Write the one-line entry for u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf to /output/entry.txt."""
import os

ENTRY = 'You crammed 9kg into my 7kg drum, picked Turbo again, so I kept your blue ankle sock as my union representative.'


def main() -> None:
    # Gate check (finisher review): one line, 1-160 characters, no quotes.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and '"' not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Finisher review: re-read and confirm the entry landed intact.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
