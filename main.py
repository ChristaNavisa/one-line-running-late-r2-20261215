import os

LINE = (
    "At 7:15, my landlord repainted my door number, so I knocked on my "
    "own flat for ten minutes, politely, like a guest."
)


def main():
    assert len(LINE) == 115, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
