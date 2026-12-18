"""The Umbrella's Excuse entry.

Umbrella voice, named owner, two train times, and the conductor's
already-done act of hanging it beside 14 identical umbrellas.
The entry text below is printed verbatim.
"""

ENTRY = "Marcus, you left me dripping on the 8:15 train; by 9:02 the conductor had already hung me in lost property beside 14 identical black umbrellas."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
