import time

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

wait = WebDriverWait(driver, 10);

swipe_nav = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.TextView[@text="Swipe"]')))
swipe_nav.click();

screen_size = driver.get_window_size();
width = screen_size["width"]
height = screen_size["height"]

print("Screen width : ",width);
print("Screen height : ",height);

driver.execute_script("mobile:swipeGesture",{
        "left": int(width * 0.10),
        "top": int(height * 0.25),
        "width": int(width * 0.80),
        "height": int(height * 0.50),
        "direction": "left",
        "percent": 0.75
})

print("Swipe right performed")

time.sleep(2)

driver.quit();