"""Print the fridge's 2 AM confession and record it for judging."""


def main() -> None:
    entry = (
        "It's 2 AM. Nine days I guarded your roommate's labeled lasagna. "
        "You just ate it in my light. At breakfast, I'm telling her."
    )
    print(entry)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(entry)
    except OSError:
        pass


if __name__ == "__main__":
    main()
