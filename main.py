"""Write the one-line entry for u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf to /output/entry.txt."""
import os

ENTRY = 'You kicked me when Spin made me walk across the tiles, so I ate your left running sock; now we both limp.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
