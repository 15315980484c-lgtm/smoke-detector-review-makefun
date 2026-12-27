from main import LINE


def test_length():
    assert 1 <= len(LINE) <= 180


def test_single_line():
    assert "\n" not in LINE
    assert "\r" not in LINE
    assert LINE.strip() == LINE


if __name__ == "__main__":
    test_length()
    test_single_line()
    print(f"ok: {len(LINE)} chars, single line")
