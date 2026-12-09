from login_page import LoginPage


def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("deepak@gmail.com", "Test@1234")

    actual_message = login_page.get_success_message()

    assert actual_message == "You are logged in!"

    login_page.click_ok_btn()

    print("Login test passed successfully")