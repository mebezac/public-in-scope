"""Summarize apples for Orchard Log."""

SAMPLE = {"Gala": 12, "Fuji": 8, "Honeycrisp": 14}


def total(counts):
    return sum(counts.values())


def leader(counts):
    """Return the first entry with the highest count, or None for empty input."""
    return max(counts, key=counts.get, default=None)


if __name__ == "__main__":
    print(f"Orchard Log - {total(SAMPLE)} apples")
    print(f"Top entry - {leader(SAMPLE)}")
