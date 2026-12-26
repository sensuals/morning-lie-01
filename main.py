import os

TEXT = (
    "I can still catch the 7:12 if I skip breakfast, I tell "
    "myself at 7:09, holding one shoe."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
