from tally import SAMPLE, total


def test_total():
    assert total(SAMPLE) == 34
    assert total({}) == 0
    assert total({"Gala": 0}) == 0


if __name__ == "__main__":
    test_total()
