from average import average
from tally import SAMPLE


def test_average():
    assert average(SAMPLE) == 34 / 3
    assert average({"Gala": 0, "Fuji": 5}) == 2.5
    assert average({}) == 0.0


if __name__ == "__main__":
    test_average()
