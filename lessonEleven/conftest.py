import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options


@pytest.fixture()
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.udid = "fcb44016"
    options.app_package = "com.wdiodemoapp"
    options.app_activity = "com.wdiodemoapp.MainActivity"
    options.no_reset = True

    serverUrl = "http://127.0.0.1:4723"
    driver = webdriver.Remote(serverUrl, options=options)

    yield driver

    driver.quit()