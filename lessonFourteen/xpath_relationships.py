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

#Parent XPath

parent_element = wait.until(
        EC.presence_of_element_located((
            AppiumBy.XPATH,
            '//android.widget.TextView[@text="Login"]/parent::*'
        ))
    )

child_element = wait.until(
        EC.presence_of_element_located((
            AppiumBy.XPATH,
            '//android.widget.TextView[@text="Login"]/parent::*/child::android.widget.TextView[@text="Login"]'
        ))
    )
print("print class : ",parent_element.get_attribute("class"));
print("print class : ",child_element.get_attribute("class"));
print("print class : ",parent_element.get_attribute("clickable"));
parent_element.click();