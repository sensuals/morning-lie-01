import os

TEXT = (
    "Tomorrow I'll be a morning person, I tell myself while "
    "hitting snooze with my eyes still closed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
