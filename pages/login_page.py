from pages.base_page import BasePage
from locators.login_locators import LoginLocators
import allure

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.locators = LoginLocators()
    
    @allure.step("Login with username: {username}")
    def login(self, username, password):
        """Login to application"""
        self.fill(self.locators.USERNAME_INPUT, username)
        self.fill(self.locators.PASSWORD_INPUT, password)
        self.click(self.locators.LOGIN_BUTTON)
        return self
    
    @allure.step("Check if login was successful")
    def is_login_successful(self):
        """Check if login was successful"""
        try:
            self.page.wait_for_selector("//button[text()='Log out']", timeout=5000)
            return True
        except:
            return False
    
    @allure.step("Check if login error is visible")
    def get_login_error(self):
        """Get login error message"""
        if self.page.locator(self.locators.LOGIN_ERROR).is_visible():
            return self.get_text(self.locators.LOGIN_ERROR)
        return None