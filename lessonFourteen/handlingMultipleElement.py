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

elements = wait.until(EC.visibility_of_all_elements_located((AppiumBy.CLASS_NAME,'android.widget.TextView')));



actual_texts = [element.text for element in elements];
print(len(elements));
print(actual_texts);

expected_texts = [
        "Home",
        "Webview",
        "Login",
        "Forms",
        "Swipe",
        "Drag"
    ]

for text in expected_texts:
    assert text in actual_texts, f"{text} is missing"
    print(f"{text} verified successfully")
    print("All menu validations passed")
    driver.quit()