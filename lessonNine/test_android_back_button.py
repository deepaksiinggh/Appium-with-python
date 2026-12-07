from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_login_sucess():

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "My Android Phone"
    options.udid = "fcb44016"
    options.automation_name = "UiAutomator2"
    options.app_package = "com.wdiodemoapp"
    options.app_activity = "com.wdiodemoapp.MainActivity"
    options.no_reset = True

    server_url = "http://127.0.0.1:4723"

    driver = webdriver.Remote(
        server_url,
        options=options
    )

    print("Server started sucessfully")

    wait = WebDriverWait(driver, 10)
    loginbtn1 = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.XPATH, '//android.widget.TextView[@text="Login"]')
    )
)
    loginbtn1.click()
    
    driver.back();


    loginbtn2 = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.XPATH, '//android.widget.TextView[@text="Login"]')
    )
)
    loginbtn2.click();
  
    driver.press_keycode(4);

    driver.quit();
    print("Closed sucessfully");