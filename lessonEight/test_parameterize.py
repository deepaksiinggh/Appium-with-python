from unittest import result
import pytest

# @pytest.mark.parametrize("a,b,expected",[

#     (10, 20, 30),
#     (5, 5, 10),
#     (2, 3, 5),
#     (10, 10, 20)
# ])

# def test_addition(a,b,expected):
#     result = a+b;
#     assert result == expected;

@pytest.mark.parametrize("user_name,password,expected_result",[

    ("Deepak","Test@1234","PASS"),
    ("Ravi","Test@1234","PASS"),
    ("Mohit","Test@1234","PASS"),
    ("","","PASS"),

])

def test_login_validation(user_name,password,expected_result):
    print("UserName : ",user_name)
    print("Password : ",password)

    assert user_name!=""
    assert password!=""
    assert expected_result == "PASS"





