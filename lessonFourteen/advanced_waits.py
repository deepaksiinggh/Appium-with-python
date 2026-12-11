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

wait = WebDriverWait(driver, 10)

# Locators

login_menu = (
    AppiumBy.XPATH,
    '//*[@text="Login"]'
)

home_menu = (
    AppiumBy.XPATH,
    '//*[@text="Home"]'
)

email_input = (
    AppiumBy.ACCESSIBILITY_ID,
    "input-email"
)

password_input = (
    AppiumBy.ACCESSIBILITY_ID,
    "input-password"
)

login_button = (
    AppiumBy.XPATH,
    '//*[@text="LOGIN"]'
)

success_message = (
    AppiumBy.XPATH,
    '//*[@text="You are logged in!"]'
)

email_error = (
    AppiumBy.XPATH,
    '//*[@text="Please enter a valid email address"]'
)

ok_button = (
    AppiumBy.XPATH,
    '//*[@text="OK"]'
)

text_views = (
    AppiumBy.CLASS_NAME,
    "android.widget.TextView"
)

navigation_menus = (
    AppiumBy.XPATH,
    '//android.widget.TextView[@text="Home" or @text="Login"]'
)

try:

    # 1. Presence of element

    element = wait.until(
        EC.presence_of_element_located(login_menu)
    )

    print("1. Login menu is present")


    # 2. Visibility of element

    element = wait.until(
        EC.visibility_of_element_located(login_menu)
    )

    print("2. Login menu is visible")


    # 3. Element to be clickable

    wait.until(
        EC.element_to_be_clickable(login_menu)
    ).click()

    print("3. Login menu clicked")


    # 4. Presence of all elements

    elements = wait.until(
        EC.presence_of_all_elements_located(text_views)
    )

    print("4. Total elements present:", len(elements))


    # 5. Visibility of all elements

    visible_elements = wait.until(
        EC.visibility_of_all_elements_located(
            navigation_menus
        )
    )

    print("5. Matching elements visible:",
          len(visible_elements))


    # 6. all_of()

    fields = wait.until(
        EC.all_of(
            EC.visibility_of_element_located(email_input),
            EC.visibility_of_element_located(password_input),
            EC.element_to_be_clickable(login_button)
        )
    )

    print("6. All conditions satisfied")


    # Enter credentials

    fields[0].clear()
    fields[0].send_keys("deepak@gmail.com")

    fields[1].clear()
    fields[1].send_keys("Test@1234")

    if driver.is_keyboard_shown():
        driver.hide_keyboard()


    # 7. Text to be present in element

    status = wait.until(
        EC.text_to_be_present_in_element(
            email_input,
            "deepak@gmail.com"
        )
    )

    print("7. Email text verified:", status)


    # Click Login button

    wait.until(
        EC.element_to_be_clickable(login_button)
    ).click()


    # 8. any_of()

    result = wait.until(
        EC.any_of(
            EC.visibility_of_element_located(success_message),
            EC.visibility_of_element_located(email_error)
        )
    )

    print("8. Actual message:", result.text)

    assert result.text == "You are logged in!"


    # Close success popup

    wait.until(
        EC.element_to_be_clickable(ok_button)
    ).click()


    # 9. Invisibility of element

    wait.until(
        EC.invisibility_of_element_located(success_message)
    )

    print("9. Success popup disappeared")


    # Navigate to Home

    wait.until(
        EC.element_to_be_clickable(home_menu)
    ).click()


    # 10. none_of()

    status = wait.until(
        EC.none_of(
            EC.visibility_of_element_located(email_input),
            EC.visibility_of_element_located(password_input)
        )
    )

    print("10. None of the conditions satisfied:", status)

    print("All practical wait conditions passed")

finally:
    driver.quit()