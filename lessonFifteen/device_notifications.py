from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
import time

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

try:

    # Open notification panel
    driver.open_notifications()

    print("Notification panel opened")

    time.sleep(3)

    # Get visible notification panel text elements
    elements = driver.find_elements(
        AppiumBy.CLASS_NAME,
        "android.widget.TextView"
    )

    for element in elements:
        if element.text:
            print(element.text)

    # Close notification panel
    driver.back()

    print("Notification panel closed")

finally:
    driver.quit()