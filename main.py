import os

LINE = (
    "New rule: whoever types next explains everyone's position fairly "
    "to Mom, via voice note, without saying 'basically.'"
)

assert 1 <= len(LINE) <= 280 and "\n" not in LINE
assert len(LINE.split()) <= 25


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
