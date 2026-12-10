from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver);
    login_page.navigate_to_login();
    login_page.login();

    actual_message = login_page.get_success_message()
    
    assert actual_message == "You are logged in!"