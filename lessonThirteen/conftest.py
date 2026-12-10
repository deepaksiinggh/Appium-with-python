import pytest
import os
from datetime import datetime
from drivers.driver_factory import DriverFactory
from utils.logger import get_logger
import pytest_html

logger = get_logger()


@pytest.fixture(scope="function")
def driver():
    driver = DriverFactory.create_driver()

    yield driver

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver is not None:

            os.makedirs("screenshots", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            file_path = f"screenshots/{item.name}_{timestamp}.png"

            try:
                if driver.save_screenshot(file_path):

                    logger.error(f"Test failed: {item.name}")
                    logger.info(f"Screenshot saved: {file_path}")

                    screenshot = driver.get_screenshot_as_base64()

                    extras = getattr(report, "extras", [])

                    extras.append(
                        pytest_html.extras.png(screenshot)
                    )

                    report.extras = extras

            except Exception:
                logger.exception("Screenshot capture failed")