from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class LoginPage :

    def __init__(self,driver):
            self.driver=driver;
            self.wait = WebDriverWait(driver,10);

    LOGIN_TAB = (AppiumBy.XPATH,'//android.widget.Button[@content-desc="Login"]/android.widget.TextView[@text="Login"]');
    EMAIL_INPUT = (AppiumBy.ACCESSIBILITY_ID,'input-email');
    PASSWORD_INPUT = (AppiumBy.ACCESSIBILITY_ID,'input-password');
    LOGIN_BTN = (AppiumBy.XPATH,'//android.widget.TextView[@text="LOGIN"]');
    OK_BTN = (AppiumBy.ID,'android:id/button1');
    SUCCESS_MESSAGE = (AppiumBy.ID, "android:id/message")
    EMAIL_ERROR = (AppiumBy.XPATH, '//*[@text="Please enter a valid email address"]')
    PASSWORD_ERROR = (AppiumBy.XPATH, '//*[@text="Please enter at least 8 characters"]')

    def open_login_page(self):
        login_tab = self.wait.until(EC.element_to_be_clickable(self.LOGIN_TAB));
        login_tab.click();

    def enter_email(self,email):
        email_input = self.wait.until(EC.element_to_be_clickable(self.EMAIL_INPUT));
        email_input.clear();
        if email:
         email_input.send_keys(email);

    def enter_password(self,password):
        password_input = self.wait.until(EC.element_to_be_clickable(self.PASSWORD_INPUT));
        password_input.clear();
        if password:
         password_input.send_keys(password);
    
    def click_login_btn(self):
        loginbtn = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BTN));
        loginbtn.click();

    def click_ok_btn(self):
        ok_btn = self.wait.until(EC.element_to_be_clickable(self.OK_BTN));
        ok_btn.click();

    def get_success_message(self):
        success_message = self.wait.until(EC.visibility_of_element_located(self.SUCCESS_MESSAGE))
        return success_message.text

    def get_email_error(self):
        email_error = self.wait.until(EC.visibility_of_element_located(self.EMAIL_ERROR))
        return email_error.text

    def get_password_error(self):
        password_error = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_ERROR))
        return password_error.text

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_btn()