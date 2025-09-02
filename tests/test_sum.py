def sum(a, b):
    return a + b


def test_sum():
    assert 4 == sum(2, 2), f"2 +2 != 4"

def test_faild_sum():
    assert 3 == sum(2, 2), f"2 +2 != 4"