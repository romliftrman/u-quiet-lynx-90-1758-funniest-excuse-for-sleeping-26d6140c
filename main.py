import os

LINE = (
    "Sorry, I heard the alarm, muttered 'five more minutes,' "
    "and my body processed that as 5-7 business days."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
