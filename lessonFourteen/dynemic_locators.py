from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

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


# Dynamic locator method
def get_menu_locator(menu):
    return (
        AppiumBy.XPATH,
        f'//android.widget.TextView[@text="{menu}"]'
    )


# Reusable navigation method
def navigate_to_menu(menu_name):
    wait.until(
        EC.element_to_be_clickable(get_menu_locator(menu_name))
    ).click()

    print(f"Navigate to {menu_name}")


# Calling methods
try:
    navigate_to_menu("Login")
    navigate_to_menu("Forms")
    navigate_to_menu("Swipe")
    navigate_to_menu("Home")

finally:
    driver.quit()