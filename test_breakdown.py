from breakdown import breakdown
from tally import SAMPLE


def test_breakdown():
    assert len(breakdown(SAMPLE)) == 3
    assert "Fuji - 8 apples" in breakdown(SAMPLE)
    assert breakdown({"Z": 2, "a": 1}) == ["a - 1 apples", "Z - 2 apples"]
    assert breakdown({}) == []


if __name__ == "__main__":
    test_breakdown()
