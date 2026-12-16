from progress import remaining
from tally import SAMPLE


def test_progress():
    assert remaining(SAMPLE, 40) == 6
    assert remaining(SAMPLE, 34) == 0
    assert remaining(SAMPLE, 30) == 0
    assert remaining({}, 40) == 40


if __name__ == "__main__":
    test_progress()
