from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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
    # Navigate to Swipe page
    wait.until(
        EC.element_to_be_clickable((
            AppiumBy.XPATH,
            '//android.widget.TextView[@text="Swipe"]'
        ))
    ).click()

    screen_size = driver.get_window_size()

    width = screen_size["width"]
    height = screen_size["height"]

    # Scroll down
    can_scroll_more = driver.execute_script(
        "mobile: scrollGesture", {
            "left": int(width * 0.10),
            "top": int(height * 0.20),
            "width": int(width * 0.80),
            "height": int(height * 0.60),
            "direction": "down",
            "percent": 0.75
        }
    )

    print("Scroll down performed")
    print("Can scroll further:", can_scroll_more)

    time.sleep(2)

    # Scroll up
    can_scroll_more = driver.execute_script(
        "mobile: scrollGesture", {
            "left": int(width * 0.10),
            "top": int(height * 0.20),
            "width": int(width * 0.80),
            "height": int(height * 0.60),
            "direction": "up",
            "percent": 0.75
        }
    )

    print("Scroll up performed")
    print("Can scroll further:", can_scroll_more)

    time.sleep(2)

finally:
    driver.quit()