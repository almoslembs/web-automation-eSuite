from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Navigate to URL: {url}")
    def navigate_to(self, url):
        self.driver.get(url)

    @allure.step("Find element by locator: {locator}")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Find elements by locator: {locator}")
    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Click element: {locator}")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Enter text '{text}' into element: {locator}")
    def enter_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Select dropdown option '{option}' from element: {locator}")
    def select_dropdown_by_text(self, locator, option):
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_visible_text(option)

    @allure.step("Get text from element: {locator}")
    def get_text(self, locator):
        element = self.find_element(locator)
        return element.text

    @allure.step("Wait for element to be visible: {locator} (timeout={timeout})")
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Check if element is present: {locator}")
    def is_element_present(self, locator):
        try:
            self.find_element(locator)
            return True
        except:
            return False

    @allure.step("Get current page title")
    def get_page_title(self):
        return self.driver.title

    @allure.step("Get current URL")
    def get_current_url(self):
        return self.driver.current_url

