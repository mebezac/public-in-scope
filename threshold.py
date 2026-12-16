"""Find entries with at least a given number of apples."""

from tally import SAMPLE


def at_least(counts, minimum):
    return [name for name, count in counts.items() if count >= minimum]


if __name__ == "__main__":
    print(", ".join(at_least(SAMPLE, 12)))
