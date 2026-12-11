from feature import FLAGS, checkout


def test_flag_off_uses_old_checkout():
    FLAGS["new_checkout"] = False
    assert checkout([300, 300]) == 600


def test_flag_on_gives_discount():
    FLAGS["new_checkout"] = True
    assert checkout([300, 300]) == 590
    FLAGS["new_checkout"] = False
