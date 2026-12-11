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

#contains X-Path

wait = WebDriverWait(driver, 10)
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.TextView[contains(@text,"Log")]'))).click();


wait.until(EC.visibility_of_element_located((
        AppiumBy.XPATH,
        '//android.widget.EditText[contains(@content-desc,"email")]'
    ))).send_keys("deepak@gmail.com")

wait.until(EC.visibility_of_element_located((
    AppiumBy.XPATH,
    '//android.widget.EditText[starts-with(@content-desc,"input-pass")]'
))).send_keys("Test@1234")

wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.EditText[starts-with(@content-desc,"input-pass")]')));

