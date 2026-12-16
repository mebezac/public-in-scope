"""Summarize apples for Orchard Log."""

SAMPLE = {"Gala": 12, "Fuji": 8, "Honeycrisp": 14}


def total(counts):
    return sum(counts.values())


if __name__ == "__main__":
    print(f"Orchard Log - {total(SAMPLE)} apples")
