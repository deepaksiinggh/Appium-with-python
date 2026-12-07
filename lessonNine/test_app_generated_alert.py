
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def test_login_sucess():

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
        server_url,
        options=options
    )

    print("Server started sucessfully")

    wait = WebDriverWait(driver, 10)

    loginbtn = driver.find_element(
        AppiumBy.XPATH,
        '//android.widget.TextView[@text="Login"]'
    )
    loginbtn.click()

    

    input_email = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, 'input-email')
        )
    )
    input_email.send_keys("deepak@gmal.com")

    input_password = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, 'input-password')
        )
    )
    input_password.send_keys("Test@1234")

    login_btn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, 'button-LOGIN')
        )
    )
    login_btn.click()

    okbtn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, 'android:id/button1')
        )
    )
    okbtn.click()

    driver.quit()
    print("Server terminate sucessfully")
