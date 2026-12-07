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

# driver.press_keycode(3)
time.sleep(2)

#  scroll Gesture

# def scroll_screen(direction):
#     result = driver.execute_script("mobile: scrollGesture",

#         {
#         "left": 100,
#         "top": 200,
#         "width": 500,
#         "height": 1000,
#         "direction": direction,
#         "percent": 0.75

#         }
#     )
#     return result

# print("Can scroll more:", scroll_screen("up"));
# time.sleep(3);
# print("Can scroll more:", scroll_screen("down"));

# Swipe Gesture 

# driver.execute_script(
#     "mobile: swipeGesture",
#     {
#         "left": 150,
#         "top": 500,
#         "width": 400,
#         "height": 400,
#         "direction": "left",
#         "percent": 0.50
#     }
# )

 # flingGesture

# driver.execute_script(
#     "mobile: flingGesture",
#     {
#         "left": 100,
#         "top": 200,
#         "width": 500,
#         "height": 1000,
#         "direction": "down",
#         "speed":10000
#     }
# )

# drag gesture 

# driver.execute_script(
#     "mobile: dragGesture",
#     {
#         "startX": 200,
#         "startY": 500,
#         "endX": 600,
#         "endY": 1000
#     }
# )

#  pinchclosegesture

driver.execute_script(
    "mobile: pinchCloseGesture",
    {
        "left": 100,
        "top": 200,
        "width": 800,
        "height": 1000,
        "percent": 0.75
    }
)

time.sleep(3);

driver.quit();
