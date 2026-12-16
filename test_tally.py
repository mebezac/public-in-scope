from tally import SAMPLE, leader, total


def test_total():
    assert total(SAMPLE) == 34
    assert total({}) == 0
    assert total({"Gala": 0}) == 0


def test_leader():
    assert leader(SAMPLE) == "Honeycrisp"
    assert leader({}) is None
    assert leader({"Fuji": 5, "Gala": 5}) == "Fuji"


if __name__ == "__main__":
    test_total()
    test_leader()
