from config.config import Config
from appium import webdriver
from appium.options.android import UiAutomator2Options

class DriverFactory:

    @staticmethod
    def create_driver():
        options = UiAutomator2Options()
        options.platform_name = Config.PLATFORM_NAME
        options.automation_name = Config.AUTOMATION_NAME
        options.udid = Config.UDID
        options.app_package = Config.APP_PACKAGE
        options.app_activity = Config.APP_ACTIVITY
        options.no_reset = Config.NO_RESET


        driver = webdriver.Remote(Config.SERVER_URL,options=options);

        return driver;

