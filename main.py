import os

LINE = (
    "Sorry, I dreamed I got up, showered, dressed, and left; "
    "when my alarm rang, I thought 'already handled' and slept three more hours."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
