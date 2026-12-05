
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

# 1. Configure Android options
options = UiAutomator2Options()

options.platform_name = "Android"
options.device_name = "My Android Phone"
options.udid = "fcb44016"
options.automation_name = "UiAutomator2"

options.app_package = "com.android.settings"
options.app_activity = "com.android.settings.Settings"
options.no_reset = True

# 2. Start Appium session
server_url = "http://127.0.0.1:4723"

driver = webdriver.Remote(
    server_url,
    options=options
)

print("Appium session started successfully!")

# 3. Find Wi-Fi element
wifi = driver.find_element(
    AppiumBy.XPATH,
    "//android.widget.TextView[@text='Wi-Fi']"
)

# 4. Check element properties
print("Wi-Fi text:", wifi.text)
print("Wi-Fi displayed:", wifi.is_displayed())
print("Wi-Fi enabled:", wifi.is_enabled())
wifi.click()
time.sleep(3)
driver.back()
time.sleep(3)
search_icon = driver.find_element(
    AppiumBy.XPATH,
    "//android.widget.EditText[@text='Search']"
)
search_icon.click();
search_icon.send_keys("Devloper Option");
time.sleep(3)
search_icon.clear();
time.sleep(3)
driver.back();
driver.back();
time.sleep(3)
print(search_icon.get_attribute("text"));
driver.quit()
print("Appium session closed")
