from playwright.sync_api import Page, expect
from utils.logger import Logger
import allure

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.logger = Logger.get_logger()
    
    def navigate_to(self, url):
        """Navigate to URL"""
        self.logger.info(f"Navigating to: {url}")
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle")
        return self
    
    def click(self, locator):
        """Click element"""
        self.logger.info(f"Clicking on: {locator}")
        self.page.locator(locator).click()
        return self
    
    def fill(self, locator, text):
        """Fill text in element"""
        self.logger.info(f"Filling '{text}' in: {locator}")
        self.page.locator(locator).fill(text)
        return self
    
    def get_text(self, locator):
        """Get text from element"""
        text = self.page.locator(locator).text_content()
        self.logger.info(f"Got text: {text} from: {locator}")
        return text
    
    def wait_for_element(self, locator, timeout=30000):
        """Wait for element to be visible"""
        self.logger.info(f"Waiting for element: {locator}")
        self.page.locator(locator).wait_for(state="visible", timeout=timeout)
        return self
    
    def take_screenshot(self, name="screenshot"):
        """Take screenshot"""
        screenshot_path = f"reports/screenshots/{name}.png"
        self.page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name=name, attachment_type=allure.attachment_type.PNG)
        return screenshot_path