import pytest
from pages.login_page import LoginPage
from utils.config_reader import ConfigReader
from utils.json_reader import JsonReader
import allure

@allure.feature("Login")
@allure.story("User Login")
class TestLogin:
    
    @pytest.fixture(autouse=True)
    def setup(self, page):
        """Setup test data"""
        self.config = ConfigReader.get_config()
        self.base_url = ConfigReader.get_base_url()
        self.login_page = LoginPage(page)
        
        # Load test data
        login_data = JsonReader.load_json("testdata/login_data.json")
        self.valid_user = login_data["valid_user"]
        self.invalid_user = login_data["invalid_user"]
    
    @allure.title("Test valid login")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_valid_login(self):
        """Test login with valid credentials"""
        # Navigate to login page
        self.login_page.navigate_to(f"{self.base_url}/login")
        self.login_page.take_screenshot("login_page")
        
        # Login with valid credentials
        self.login_page.login(
            self.valid_user["username"],
            self.valid_user["password"]
        )
        
        # Verify login success
        assert self.login_page.is_login_successful(), "Login should be successful"
        self.login_page.take_screenshot("login_successful")
    
    @allure.title("Test invalid login")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_invalid_login(self):
        """Test login with invalid credentials"""
        # Navigate to login page
        self.login_page.navigate_to(f"{self.base_url}/login")
        
        # Login with invalid credentials
        self.login_page.login(
            self.invalid_user["username"],
            self.invalid_user["password"]
        )
        
        # Verify error message
        error_message = self.login_page.get_login_error()
        assert error_message is not None, "Error message should be displayed"
        self.login_page.take_screenshot("login_failed")