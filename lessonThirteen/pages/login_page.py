from base.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy

class LoginPage(BasePage):
    LOGIN_MENU = (AppiumBy.XPATH,'//android.widget.TextView[@text="Login"]');
    EMAIL_INPUT = (AppiumBy.ACCESSIBILITY_ID,'input-email');
    PASSWORD_INPUT =(AppiumBy.ACCESSIBILITY_ID,'input-password');
    LOGIN_BUTTON = (AppiumBy.XPATH,'//android.widget.TextView[@text="LOGIN"]');
    EMAIL_ERROR = (AppiumBy.XPATH,'//android.widget.TextView[@text="Please enter a valid email address"]');
    PASSWORD_ERROR = (AppiumBy.XPATH,'//android.widget.TextView[@text="Please enter at least 8 characters"]')
    SUCCESS_MESSAGE = (
    AppiumBy.XPATH,
    '//android.widget.TextView[@text="You are logged in!"]'
)
    def navigate_to_login(self):
     self.click(self.LOGIN_MENU);

    def enter_email(self):
       self.enter_text(self.EMAIL_INPUT,"deepak@gmail.com");

    def enter_password(self):
       self.enter_text(self.PASSWORD_INPUT,"Test@1234");

    def click_login(self):
       self.click(self.LOGIN_BUTTON);

    def login(self):
        self.enter_email()
        self.enter_password()
        self.click_login()

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)