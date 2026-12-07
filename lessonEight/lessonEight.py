
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 1. Configure Android options
options = UiAutomator2Options()

options.platform_name = "Android"
options.device_name = "My Android Phone"
options.udid = "fcb44016"
options.automation_name = "UiAutomator2"

options.app_package = "com.wdiodemoapp"
options.app_activity = "com.wdiodemoapp.MainActivity"
options.no_reset = True

# 2. Start Appium session
server_url = "http://127.0.0.1:4723"

driver = webdriver.Remote(
    server_url,
    options=options
)

# Valid Login

# print(driver.current_activity)

# get_email_field = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'input-email')
# get_email_field.send_keys("deepak@gmail.com")

# get_password_field = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'input-password')
# get_password_field.send_keys("Deepak@1234")

# login_btn = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'button-LOGIN')
# login_btn.click()

# time.sleep(2)

# time.sleep(2)

# get_message = driver.find_element(AppiumBy.ID, 'android:id/message')
# print(get_message.text)

# get_login_btn = driver.find_element(AppiumBy.ID, 'android:id/button1')
# get_login_btn.click()

# Android Permission Dialog

menu = driver.find_element(AppiumBy.XPATH,"//android.widget.TextView[@text='Menu']");
menu.click();

wait = WebDriverWait(driver,20);

permission_opt = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.XPATH, "//android.widget.TextView[@text='Permissions']")
    )
)
permission_opt.click();

click_camera_toggle = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Switch[@content-desc="permission-switch-camera"]')));

click_camera_toggle.click();

accept_permission = wait.until(
    EC.visibility_of_element_located(
        (AppiumBy.ID,
         "com.android.permissioncontroller:id/permission_allow_foreground_only_button")
    )
)
accept_permission.click()
print("permission accept sucessfully")
driver.quit();

