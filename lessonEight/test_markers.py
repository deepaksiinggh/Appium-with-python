import pytest

# def test_login():
#     print("Login Test")

# @pytest.mark.skip(reason="Temporarily skipped")
# def test_payment():
#     print("Payment Test")

# @pytest.mark.skipif(10<5, reason ="beacuse 10 is grater than 5")
# def test_logout():
#     print("Logout Test")

# @pytest.mark.xfail(reason="Known issue")
# def test_payment():
#     assert 10 == 10


import pytest

@pytest.mark.smoke
def test_login():
    print("Smoke Login Test")


@pytest.mark.regression
def test_payment():
    print("Regression Payment Test")


@pytest.mark.smoke
def test_logout():
    print("Smoke Logout Test")