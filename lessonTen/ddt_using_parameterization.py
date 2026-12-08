import time
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = UiAutomator2Options()

options.platform_name = "Android"
options.device_name = "My Android Phone"
options.udid = "fcb44016"
options.automation_name = "UiAutomator2"

options.app_package = "com.wdiodemoapp"
options.app_activity = "com.wdiodemoapp.MainActivity"
options.no_reset = True

server_url = "http://127.0.0.1:4723"

driver = webdriver.Remote(
    command_executor=server_url,
    options=options
)

print("Appium session started successfully!")

wait = WebDriverWait(driver, 10)
loginbtn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.XPATH,
            '//android.widget.TextView[@text="Login"]')
        )
    )

loginbtn.click()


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

def test_login_test_validation(user_name, password, expected_result, expected_messages):
    email_input = wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "input-email")))
    email_input.clear()
    email_input.send_keys(user_name)

    password_input = wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "input-password")))
    password_input.clear()
    password_input.send_keys(password)

    login_btn = wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "button-LOGIN")))
    login_btn.click()

    for message in expected_messages :
        actual_message = wait.until(EC.visibility_of_element_located((AppiumBy.XPATH,f'//*[@text="{message}"]'))).text;
        assert actual_message == message;
        print("Expected message:", message)
        print("Actual message:", actual_message)

        
    if expected_result == "SUCCESS":
         ok_btn = wait.until(EC.element_to_be_clickable((AppiumBy.ID, "android:id/button1")));
         ok_btn.click();
         print("Test case passed successfully")

            
