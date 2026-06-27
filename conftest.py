import os
from datetime import datetime

import allure
import pytest

from fixtures.browser_fixture import BrowserFixture
from utils.config_reader import ConfigReader
from utils.logger import Logger


@pytest.fixture(scope="session")
def config():
    """Load configuration"""
    return ConfigReader.get_config()


@pytest.fixture(scope="function")
def browser_fixture():
    """Create BrowserFixture instance"""
    browser = BrowserFixture()
    yield browser

    # Cleanup (if BrowserFixture has a close() method)
    if hasattr(browser, "close"):
        browser.close()


@pytest.fixture(scope="function")
def page(browser_fixture):
    """Return Playwright Page object"""
    return browser_fixture.get_page()


@pytest.fixture(scope="function")
def context(browser_fixture):
    """Return Playwright BrowserContext"""
    return browser_fixture.get_context()


@pytest.fixture(scope="function")
def logger():
    """Return logger instance"""
    return Logger.get_logger()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture screenshot on test failure and attach it to Allure report.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        if "page" in item.funcargs:
            page = item.funcargs["page"]

            # Create screenshots directory if it doesn't exist
            screenshot_dir = "reports/screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)

            # Generate timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            screenshot_path = os.path.join(
                screenshot_dir,
                f"{item.name}_{timestamp}.png"
            )

            try:
                page.screenshot(path=screenshot_path)

                allure.attach.file(
                    screenshot_path,
                    name=f"{item.name}_Failure",
                    attachment_type=allure.attachment_type.PNG,
                )

            except Exception as e:
                print(f"Failed to capture screenshot: {e}")