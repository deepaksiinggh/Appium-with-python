import pytest

@pytest.fixture()
def setup():
    print("\nSetup: Application Started")

    yield

    print("Teardown: Application Closed")

def test_signup(setup):
    print("test : signup test");


def test_login(setup):
    print("test : login test");

def test_signout(setup):
    print("Test : logout test");