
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

    print("Server started successfully")

    wait = WebDriverWait(driver, 10)

    try:
        # Open Forms screen
        formbtn = wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.XPATH, '//android.widget.TextView[@text="Forms"]')
            )
        )
        formbtn.click()

        # Find and click Dropdown
        dropdownopt = wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ACCESSIBILITY_ID, "Dropdown")
            )
        )
        dropdownopt.click()

        # Select dropdown option
        selectopt = wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.XPATH,
                 '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Appium is awesome"]')
            )
        )
        selectopt.click()

        print("Dropdown option selected successfully")

    finally:
        driver.quit()
