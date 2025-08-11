from asyncio import wait
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import allure
import time

class CompanyPage(BasePage):
    # Navigation locators
    HOME_MENU = (By.XPATH, "//a[contains(text(), 'Home')]")
    COMPANIES_MENU = (By.XPATH, "//a[contains(text(), 'Companies')]")
    SETTINGS_MENU = (By.XPATH, "//a[contains(text(), 'Settings')]")
    ADD_COMPANY_BUTTON = (By.XPATH, "//button[contains(text(), '+ ')]")
    
    # Form locators
    COMPANY_NAME_INPUT = (By.XPATH, "//input[@placeholder='Input Company Name']")
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Input Email']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='Input Phone']")
    INDUSTRY_TYPE_BUTTON = (By.XPATH, "//button[.//span[contains(text(), 'Choose Industry Type')]]")
    COMPANY_TYPE_BUTTON = (By.XPATH, "//button[.//span[contains(text(), 'Choose Company Type')]]")
    LANGUAGE_BUTTON = (By.XPATH, "//button[.//span[contains(text(), 'Choose Language')]]")
    STREET_ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='Input Address']")
    COUNTRY_BUTTON = (By.XPATH, "//button[.//span[contains(text(), 'Choose Country')]]")

    # Dropdown options
    INDUSTRY_RETAIL = (By.XPATH, "//*[contains(text(), 'Retail')]")
    COMPANY_TYPE_IMPORTER = (By.XPATH, "//*[contains(text(), 'Importer/Exporter')]")
    LANGUAGE_ENGLISH = (By.XPATH, "//*[contains(text(), 'English')]")
    COUNTRY_INDONESIA = (By.XPATH, "//*[contains(text(), 'Indonesia')]")
    
    # Province dropdowns
    PROVINCE_BUTTON = (By.XPATH, "//button[.//span[contains(text(), 'Choose Province')]]")
    CITY_BUTTON = (By.XPATH, "//button[.//span[contains(text(), 'Choose City')]]")
    DISTRICT_BUTTON = (By.XPATH, "//button[.//span[contains(text(), 'Choose District')]]")
    SUB_DISTRICT_BUTTON = (By.XPATH, "//button[.//span[contains(text(), 'Choose Sub District')]]")
    POSTAL_CODE_INPUT = (By.XPATH, "//button[span[text()='98417']]")
    
    # Dropdown options
    PROVINCE_PAPUABARAT = (By.XPATH, "//*[contains(text(), 'PAPUA BARAT')]")
    CITY_KOTASORONG = (By.XPATH, "//*[contains(text(), 'KOTA SORONG')]")
    DISTRICT_KLAURUNG = (By.XPATH, "//*[contains(text(), 'KLAURUNG')]")
    SUB_DISTRICT_GIWU = (By.XPATH, "//*[contains(text(), 'GIWU')]")

    # Company creation
    NEXT_BUTTON = (By.XPATH, "//button[contains(text(), 'Next')]")
    BRANCH_NAME_INPUT = (By.XPATH, "//input[@placeholder='Input Branch Name']")
    SAME_COMPANY_BUTTON = (By.XPATH, "//button[contains(text(), 'Fill in with the same data from the Company records')]")
    TERM_CONDITION_BUTTON = (By.XPATH, "//button[@role='checkbox' and @aria-checked='false']")
    SUBMIT_BUTTON = (By.XPATH, "//button[contains(text(), 'Register')]")

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Navigate to companies section")
    def navigate_to_companies_section(self):
        wait = WebDriverWait(self.driver, 10)  
        wait.until(EC.visibility_of_element_located(self.COMPANIES_MENU))
        self.click_element(self.COMPANIES_MENU)

    @allure.step("Click +Add Company button")
    def click_add_company_button(self):
        wait = WebDriverWait(self.driver, 10)  
        wait.until(EC.visibility_of_element_located(self.ADD_COMPANY_BUTTON))
        self.click_element(self.ADD_COMPANY_BUTTON)

    @allure.step("Fill company basic information")
    def fill_company_basic_info(self, company_data):
        wait = WebDriverWait(self.driver, 10)  

        # Fill basic information
        wait.until(EC.visibility_of_element_located(self.COMPANY_NAME_INPUT))
        self.enter_text(self.COMPANY_NAME_INPUT, company_data['company_name'])
        wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))    
        self.enter_text(self.EMAIL_INPUT, company_data['email'])
        wait.until(EC.visibility_of_element_located(self.PHONE_INPUT))    
        self.enter_text(self.PHONE_INPUT, company_data['phone'])
        
        # Select Industry Type
        wait.until(EC.element_to_be_clickable(self.INDUSTRY_TYPE_BUTTON))    
        self.click_element(self.INDUSTRY_TYPE_BUTTON)
        wait.until(EC.element_to_be_clickable(self.INDUSTRY_RETAIL))    
        self.click_element(self.INDUSTRY_RETAIL)
        
        # Select Company Type
        wait.until(EC.element_to_be_clickable(self.COMPANY_TYPE_BUTTON))    
        self.click_element(self.COMPANY_TYPE_BUTTON)
        wait.until(EC.element_to_be_clickable(self.COMPANY_TYPE_IMPORTER))    
        self.click_element(self.COMPANY_TYPE_IMPORTER)
        
        # Select Language
        wait.until(EC.element_to_be_clickable(self.LANGUAGE_BUTTON))    
        self.click_element(self.LANGUAGE_BUTTON)
        wait.until(EC.element_to_be_clickable(self.LANGUAGE_ENGLISH))
        self.click_element(self.LANGUAGE_ENGLISH)
        
        # Fill address
        wait.until(EC.visibility_of_element_located(self.STREET_ADDRESS_INPUT))
        self.enter_text(self.STREET_ADDRESS_INPUT, company_data['street_address'])
        
        # Select Country
        wait.until(EC.element_to_be_clickable(self.COUNTRY_BUTTON))
        self.click_element(self.COUNTRY_BUTTON)
        wait.until(EC.element_to_be_clickable(self.COUNTRY_INDONESIA))
        time.sleep(5)
        self.click_element(self.COUNTRY_INDONESIA)

        wait.until(EC.element_to_be_clickable(self.PROVINCE_BUTTON))
            
        province_elem = wait.until(EC.presence_of_element_located(self.PROVINCE_BUTTON))

        is_visible_in_viewport = self.driver.execute_script("""
            var elem = arguments[0],
                box = elem.getBoundingClientRect();
            return (box.top >= 0 &&
                    box.left >= 0 &&
                    box.bottom <= window.innerHeight &&
                    box.right <= window.innerWidth);
        """, province_elem)

        if not is_visible_in_viewport:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", province_elem)
            time.sleep(0.5)

        # Select Province
        wait.until(EC.element_to_be_clickable(self.PROVINCE_BUTTON))
        self.click_element(self.PROVINCE_BUTTON)
        wait.until(EC.element_to_be_clickable(self.PROVINCE_PAPUABARAT))
        self.click_element(self.PROVINCE_PAPUABARAT)

        # Select City
        wait.until(EC.element_to_be_clickable(self.CITY_BUTTON))
        self.click_element(self.CITY_BUTTON)
        wait.until(EC.element_to_be_clickable(self.CITY_KOTASORONG))
        self.click_element(self.CITY_KOTASORONG)

        # Select District
        wait.until(EC.element_to_be_clickable(self.DISTRICT_BUTTON))
        self.click_element(self.DISTRICT_BUTTON)
        wait.until(EC.element_to_be_clickable(self.DISTRICT_KLAURUNG))
        self.click_element(self.DISTRICT_KLAURUNG)

        # Select Sub-District
        wait.until(EC.element_to_be_clickable(self.SUB_DISTRICT_BUTTON))
        self.click_element(self.SUB_DISTRICT_BUTTON)
        wait.until(EC.element_to_be_clickable(self.SUB_DISTRICT_GIWU))
        self.click_element(self.SUB_DISTRICT_GIWU)

        # Fill Postal Code
        wait.until(EC.visibility_of_element_located(self.POSTAL_CODE_INPUT))

        wait.until(EC.element_to_be_clickable(self.NEXT_BUTTON))
        self.click_element(self.NEXT_BUTTON)
        wait.until(EC.element_to_be_clickable(self.NEXT_BUTTON))
        self.click_element(self.NEXT_BUTTON)
        wait.until(EC.visibility_of_element_located(self.BRANCH_NAME_INPUT))
        self.enter_text(self.BRANCH_NAME_INPUT, company_data['branch_name'])
        wait.until(EC.element_to_be_clickable(self.SAME_COMPANY_BUTTON))
        self.click_element(self.SAME_COMPANY_BUTTON)     

    @allure.step("Verify Add Company creation form")
    def is_click_add_company_successful(self, timeout=30):
        try:
            self.wait_for_element_visible(self.COMPANY_NAME_INPUT, timeout=timeout)
            self.wait_for_element_visible(self.EMAIL_INPUT, timeout=timeout)
            self.wait_for_element_visible(self.PHONE_INPUT, timeout=timeout)         
            return True
        except Exception:
            return False  
            
    @allure.step("Submit company creation form")
    def submit_company_form(self):
        wait = WebDriverWait(self.driver, 10)        
        
        self.click_element(self.TERM_CONDITION_BUTTON)
        self.click_element(self.SUBMIT_BUTTON)
        time.sleep(10)
        wait.until(EC.visibility_of_element_located(self.COMPANIES_MENU))
        
        wait.until(EC.visibility_of_element_located(self.HOME_MENU))
        wait.until(EC.visibility_of_element_located(self.SETTINGS_MENU))

    @allure.step("Verify Submit Add Company creation form")
    def is_submit_successful(self, timeout=30):
        try:
            self.wait_for_element_visible(self.HOME_MENU, timeout=timeout)
            self.wait_for_element_visible(self.SETTINGS_MENU, timeout=timeout)         
            return True
        except Exception:
            return False  

    @allure.step("Get current URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Check if company creation was successful")
    def is_company_created_successfully(self):
        current_url = self.get_current_url()
        
        if "companies" in current_url and "registration" not in current_url:
            return True
            
        return self.is_element_present(self.SUCCESS_MESSAGE)

    @allure.step("Get success message")
    def get_success_message(self):
        if self.is_element_present(self.SUCCESS_MESSAGE):
            return self.get_text(self.SUCCESS_MESSAGE)
        return None

    @allure.step("Get error message")
    def get_error_message(self):
        if self.is_element_present(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None

    @allure.step("Navigate to company detail: {company_name}")
    def navigate_to_company_detail(self, company_name):
        wait = WebDriverWait(self.driver, 10)  
        wait.until(EC.visibility_of_element_located(self.COMPANIES_MENU))
        self.click_element(self.COMPANIES_MENU)

        company_locator = (By.XPATH, 
            f"//div[@class='text-lg font-bold' and normalize-space()='{company_name}']"
            "/following::button[contains(., 'Manage')][last()]"
        )

        element = wait.until(EC.presence_of_element_located(company_locator))

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
            element
        )

        wait.until(EC.visibility_of_element_located(company_locator))

        element.click()
        time.sleep(5)

    @allure.step("Create new company with provided data")
    def create_company(self, company_data):
        try:
            self.fill_company_basic_info(company_data)
            
            if self.is_element_present(self.NEXT_BUTTON):
                self.click_next_button()
                self.fill_location_details(company_data)
            
            self.click_save_button()
            return self.is_company_created_successfully()
        except Exception as e:
            print(f"Error creating company: {e}")
            return False

