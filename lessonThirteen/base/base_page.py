from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config.config import Config
from utils.logger import get_logger
import os

logger = get_logger()

class BasePage:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,Config.EXPLICIT_WAIT);

    def find_element(self,locator):
        logger.info(f"Finding element: {locator}")
        return self.wait.until(EC.visibility_of_element_located(locator));

    def click(self,locator):
        logger.info(f"Finding element: {locator}")
        return self.wait.until(EC.element_to_be_clickable(locator)).click();

    def enter_text(self,locator,text):
        logger.info(f"Finding element: {locator}")
        element =  self.find_element(locator)
        element.clear()
        element.send_keys(text);

    def get_text(self,locator):
        logger.info(f"Finding element: {locator}")
        return self.find_element(locator).text


    def is_displayed(self,locator):
        try:
            return self.find_element(locator).is_displayed();
        except TimeoutException :
            logger.warning(f"Element not displayed: {locator}")
            return False

    def take_screenshot(self, screenshot_name):

        os.makedirs("screenshots", exist_ok=True)

        file_path = f"screenshots/{screenshot_name}.png"

        self.driver.save_screenshot(file_path)

        logger.info(f"Screenshot saved: {file_path}")