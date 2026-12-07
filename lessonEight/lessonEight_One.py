def test_login_sucess():
    username = "Deepak"
    password ="Deepak@1234"

    assert username == "Deepak"
    assert password == "Deepak@1234"

    print("Test case pass")


def test_login_failure():
    username="ravi"
    password="Ravi@1234"

    assert username != "Ravi"
    assert password != "ravi@1234"

    print("test login fail")