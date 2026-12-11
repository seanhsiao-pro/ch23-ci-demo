from price import discount_price


def test_student_gets_20_percent_off():
    assert discount_price(100, is_student=True) == 80


def test_non_student_pays_full_price():
    assert discount_price(100, is_student=False) == 100
