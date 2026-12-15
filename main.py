"""Print one 3 AM text message from a fridge to its owner."""

LINE = (
    "3:06 AM: That's your fourth visit tonight and you've taken nothing. "
    "At this point I think you just like me for my lighting."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as entry:
            entry.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
