"""List the Orchard Log counts alphabetically."""

from tally import SAMPLE


def breakdown(counts):
    return [f"{name} - {counts[name]} apples" for name in sorted(counts, key=str.casefold)]


if __name__ == "__main__":
    for line in breakdown(SAMPLE):
        print(line)
