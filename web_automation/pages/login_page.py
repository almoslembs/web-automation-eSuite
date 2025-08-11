from selenium.webdriver.common.by import By
from .base_page import BasePage
import allure
import time

class LoginPage(BasePage):
    # Locators Login Page
    EMAIL_USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Log In')]")
    USE_EMAIL_BUTTON = (By.XPATH, "//button[contains(text(), 'Use Email or Username')]")
    DASHBOARD_ELEMENT = (By.XPATH, "//a[contains(text(), 'Home')] | //a[contains(text(), 'Companies')]")
    ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error')] | //div[contains(@class, 'alert')]")
    # Navigation
    HOME_MENU = (By.XPATH, "//a[contains(text(), 'Home')]")
    COMPANIES_MENU = (By.XPATH, "//a[contains(text(), 'Companies')]")
    SETTINGS_MENU = (By.XPATH, "//a[contains(text(), 'Settings')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://esuite.edot.id"

    @allure.step("Navigate to login page")
    def navigate_to_login(self):
        self.navigate_to(self.url)

    @allure.step("Click use email button if present")
    def click_use_email_button(self):
        if self.is_element_present(self.USE_EMAIL_BUTTON):
            self.click_element(self.USE_EMAIL_BUTTON)

    @allure.step("Enter email: {email}")
    def enter_email(self, email):
        self.enter_text(self.EMAIL_USERNAME_INPUT, email)

    @allure.step("Enter password")
    def enter_password(self, password):
        self.enter_text(self.PASSWORD_INPUT, password)

    @allure.step("Click login button")
    def click_login_button(self):
        self.click_element(self.LOGIN_BUTTON)
    @allure.step("Perform login with credentials")
    def login(self, email, password):
        self.navigate_to_login()
        self.click_use_email_button()
        self.enter_email(email)
        self.click_login_button()
        self.wait_for_element_visible(self.PASSWORD_INPUT)
        self.enter_password(password)
        self.click_login_button()

    @allure.step("Verify successful login")
    def is_login_successful(self, timeout=20):
        try:
            self.wait_for_element_visible(self.HOME_MENU, timeout=timeout)
            self.wait_for_element_visible(self.COMPANIES_MENU, timeout=timeout)
            self.wait_for_element_visible(self.SETTINGS_MENU, timeout=timeout)         
            return True
        except Exception:
            return False

    @allure.step("Get error message")
    def get_error_message(self):
        if self.is_element_present(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None

