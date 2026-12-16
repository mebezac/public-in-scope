"""Track progress toward a target in Orchard Log."""

from tally import SAMPLE, total


def remaining(counts, goal):
    return max(0, goal - total(counts))


if __name__ == "__main__":
    print(f"Remaining - {remaining(SAMPLE, 40)} apples")
