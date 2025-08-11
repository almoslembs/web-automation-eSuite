import pytest
import allure
from pages.login_page import LoginPage


@allure.feature("Authentication Login")
@allure.story("User Login")
@allure.severity(allure.severity_level.CRITICAL)
class TestLogin:
    
    @pytest.mark.login
    @allure.title("TC-WEB-001: As a IT QA, I am able to login eSuite Web with valid email and password")
    @allure.description("Verify that user can successfully login to eSuite with valid credentials")
    def test_successful_login(self, driver, login_credentials):
        """Test successful login to eSuite application"""
        
        login_page = LoginPage(driver)
        
        with allure.step("Input Email, and Password with valid credentials"):
            login_page.login(
                login_credentials['email'], 
                login_credentials['password']
            )
        with allure.step("Verify login was successful by checking for home page menu"):
            assert login_page.is_login_successful(), "Login failed. Home page menu not found."
            current_url = login_page.get_current_url()
            assert "login" not in current_url.lower(), f"Should be redirected away from login page. Current URL: {current_url}"
        
        allure.attach(current_url, name="Current URL after login", attachment_type=allure.attachment_type.TEXT)
        
        allure.attach(
            driver.get_screenshot_as_png(),
            name="successful_login_screenshot",
            attachment_type=allure.attachment_type.PNG
        )