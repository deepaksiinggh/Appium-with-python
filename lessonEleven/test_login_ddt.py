import pytest
from login_page import LoginPage


@pytest.mark.parametrize(
    "user_name,password,expected_result,expected_messages",
    [
        pytest.param(
            "deepak@gmail.com", "Test@1234",
            "SUCCESS",
            ["You are logged in!"],
            id="TC01_Valid_Login"
        ),

        pytest.param(
            "", "Test@1234",
            "EMAIL_ERROR",
            ["Please enter a valid email address"],
            id="TC02_Empty_Email"
        ),

        pytest.param(
            "deepak@gmail.com", "",
            "PASSWORD_ERROR",
            ["Please enter at least 8 characters"],
            id="TC03_Empty_Password"
        ),

        pytest.param(
            "", "",
            "BOTH_ERRORS",
            [
                "Please enter a valid email address",
                "Please enter at least 8 characters"
            ],
            id="TC04_Empty_Both_Fields"
        ),

        pytest.param(
            "@gmail.com", "Test@1234",
            "EMAIL_ERROR",
            ["Please enter a valid email address"],
            id="TC05_Invalid_Email"
        ),

        pytest.param(
            "deepakgmail.com", "Test@1234",
            "EMAIL_ERROR",
            ["Please enter a valid email address"],
            id="TC06_Missing_At_Symbol"
        ),

        pytest.param(
            "deepak@gmail.com", "Test123",
            "PASSWORD_ERROR",
            ["Please enter at least 8 characters"],
            id="TC07_Password_7_Characters"
        ),

        pytest.param(
            "deepak@gmail.com", "Test1234",
            "SUCCESS",
            ["You are logged in!"],
            id="TC08_Password_8_Characters"
        ),

        pytest.param(
            "deepak@gmail.com", "Test12345",
            "SUCCESS",
            ["You are logged in!"],
            id="TC09_Password_9_Characters"
        ),

        pytest.param(
            "@gmail.com", "123",
            "BOTH_ERRORS",
            [
                "Please enter a valid email address",
                "Please enter at least 8 characters"
            ],
            id="TC10_Invalid_Both_Fields"
        ),
    ]
)


def test_login_validation(
    driver, user_name, password,
    expected_result, expected_messages
):
    login_page = LoginPage(driver)

    login_page.open_login_page()

    login_page.login(user_name, password)

    actual_messages = []

    if expected_result == "SUCCESS":
        actual_messages.append(
            login_page.get_success_message()
        )

    elif expected_result == "EMAIL_ERROR":
        actual_messages.append(
            login_page.get_email_error()
        )

    elif expected_result == "PASSWORD_ERROR":
        actual_messages.append(
            login_page.get_password_error()
        )

    elif expected_result == "BOTH_ERRORS":
        actual_messages.append(
            login_page.get_email_error()
        )
        actual_messages.append(
            login_page.get_password_error()
        )

    else:
        pytest.fail(f"Unknown expected result: {expected_result}")

    print("Expected messages:", expected_messages)
    print("Actual messages:", actual_messages)

    assert actual_messages == expected_messages

    if expected_result == "SUCCESS":
        login_page.click_ok_btn()

    print("Test case passed successfully")


