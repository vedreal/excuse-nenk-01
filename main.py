import os

LINE = (
    "Sorry I'm late, I was stuck behind a man walking his turtle. "
    "Passing felt rude; the turtle was winning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
