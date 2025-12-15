import os

import pytest
from utilities.driver import DriverManager
from utilities.logger import Loggen
from utilities.Screenshots import Screenshot

logger = Loggen().log_gen()


@pytest.fixture(scope='class')
def setup():
    print("[Setup] launch browser")
    driver=DriverManager().getdriver()
    yield driver
    print("[Tear down] Quit browser")
    driver.quit()

# Hook: called before each test
def pytest_runtest_setup(item):
    logger.info(f"===== START TEST: {item.name} =====")

# Hook: called after each test
def pytest_runtest_teardown(item):
    logger.info(f"===== END TEST: {item.name} =====")

# This hook runs after every test and gives test result
def pytest_runtest_makereport(item, call):
    # only run this for the main test execution phase
    if call.when == "call":
        driver = item.funcargs.get("setup")   # get driver from fixture

        if call.excinfo is None:   # no error -> test passed
            logger.info(f"PASSED: {item.name}")

        else:                      # error -> test failed
            logger.error(f"FAILED: {item.name}")

            # take screenshot
            if driver:
                screenshot = Screenshot(driver)
                path = screenshot.get_screenshot(item.name)
                logger.info(f"Screenshot saved: {path}")

def pytest_sessionstart(session):
    os.makedirs("reports/html",exist_ok=True)
    os.makedirs("reports/allure/results",exist_ok=True)


