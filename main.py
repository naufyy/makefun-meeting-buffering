import os

ENTRY = (
    "Sorry, I wasn't asleep — I was still buffering the Q3 chart, "
    "and Dave's monotone takes three hours to load."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
