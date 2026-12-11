from appium import webdriver
from appium.options.android import UiAutomator2Options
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


print("Current orientation:", driver.orientation)

# Change to Landscape
driver.orientation = "LANDSCAPE"

wait.until(lambda d: d.orientation == "LANDSCAPE")

print("Current orientation:", driver.orientation)

# Change to Portrait
driver.orientation = "PORTRAIT"

wait.until(lambda d: d.orientation == "PORTRAIT")

print("Current orientation:", driver.orientation)


driver.quit();