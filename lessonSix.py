import time
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = UiAutomator2Options();
options.platform_name = "Android"
options.device_name = "My Android Phone"
options.udid = "fcb44016"
options.automation_name = "UiAutomator2"

options.app_package = "com.android.settings"
options.app_activity = "com.android.settings.Settings"
options.no_reset =True

server_url = "http://127.0.0.1:4723"

driver = webdriver.Remote(server_url,options=options);

print("Appium session started sucessfully");

wifi = driver.find_element(AppiumBy.XPATH,"//android.widget.TextView[@text='Wi-Fi']");
driver.implicitly_wait(10);

wait = WebDriverWait(driver, 10)

wifi = wait.until(
    EC.visibility_of_element_located(
        (AppiumBy.XPATH, "//android.widget.TextView[@text='Wi-Fi']")
    )
);

wifi.click();
time.sleep(3);
driver.back();
driver.quit();

