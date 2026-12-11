from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

options = UiAutomator2Options()

options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.udid = "fcb44016"
options.app_package = "com.wdiodemoapp"
options.app_activity = "com.wdiodemoapp.MainActivity"
options.no_reset = True

driver = webdriver.Remote(
    "http://127.0.0.1:4723",
    options=options
)

wait = WebDriverWait(driver, 10)

login_menu = (
    AppiumBy.XPATH,
    '//*[@text="Login"]'
)

home_menu = (
    AppiumBy.XPATH,
    '//*[@text="Home"]'
)

email_input = (
    AppiumBy.ACCESSIBILITY_ID,
    "input-email"
)
try:
    wait.until(
            EC.element_to_be_clickable(login_menu)
        ).click()

    email = wait.until(
            EC.visibility_of_element_located(email_input)
        )

    print("Email element located")

    wait.until(
            EC.element_to_be_clickable(home_menu)
        ).click()

    wait.until(
            EC.element_to_be_clickable(login_menu)
        ).click()

    email.clear()
    email.send_keys("deepak@gmail.com")

    print("Old element reference still working")

except StaleElementReferenceException:

    print("Stale element exception occurred")

            # Locate the element again
    email = wait.until(
                EC.visibility_of_element_located(email_input)
            )

    email.clear()
    email.send_keys("deepak@gmail.com")

    print("Stale element handled successfully")

    driver.close();