import pytest
import allure
from pages.login_page import LoginPage
from pages.company_page import CompanyPage


@allure.feature("Company Management")
@allure.story("Company Creation and Verification")
@allure.severity(allure.severity_level.CRITICAL)
class TestCompany:
    
    @pytest.mark.company
    @allure.title("TC-WEB-002: As a IT QA, I am able to create a new company with valid data")
    @allure.description("Verify that user can successfully login to eSuite with valid credentials")
    def test_create_company(self, driver, login_credentials, company_test_data):
        """Test successful login to eSuite application"""
        
        login_page = LoginPage(driver)
        company_page = CompanyPage(driver)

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
        
        with allure.step("Navigates to Add Company creation form"):
            company_page.navigate_to_companies_section()
            company_page.click_add_company_button()
            assert company_page.is_click_add_company_successful(), "Login failed. Home screen menu not found."

        with allure.step("User fills in company creation form"):
            company_page.fill_company_basic_info(company_test_data)

            allure.attach(
                driver.get_screenshot_as_png(),
                name="after_company_creation",
                attachment_type=allure.attachment_type.PNG
            )

        with allure.step("User submits the company creation form"):
            company_page.submit_company_form()
            assert company_page.is_submit_successful(), "Login failed. Home screen menu not found."
            current_url = company_page.get_current_url()
            assert "login" not in current_url.lower(), f"Should be redirected away from login page. Current URL: {current_url}"
                   
            allure.attach(
                driver.get_screenshot_as_png(),
                name="company_created",
                attachment_type=allure.attachment_type.PNG
            )

        company_data_str = "\n".join([f"{k}: {v}" for k, v in company_test_data.items()])
        allure.attach(company_data_str, name="Company Data Used", attachment_type=allure.attachment_type.TEXT)
    
    @pytest.mark.company
    @allure.title("TC-WEB-003: As a IT QA, I am able to veriify the created company's data matches the input in detail view")
    @allure.description("Verify that created company data matches input in detail view")
    def test_verify_company_data(self, driver, login_credentials, company_test_data):
        """Test verifying company data in detail view"""
        
        # Initialize page objects
        login_page = LoginPage(driver)
        company_page = CompanyPage(driver)
        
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
        
        with allure.step("Navigates to Company section detail"):
            company_page.navigate_to_companies_section()
            company_page.navigate_to_company_detail(company_test_data['company_name'])

            allure.attach(
                    driver.get_screenshot_as_png(),
                    name="company_detail_page",
                    attachment_type=allure.attachment_type.PNG
                )
                
        with allure.step("Verify company data matches the input in detail view"):
            expected_name = company_test_data['company_name']
            expected_industrytype = company_test_data['industry_type']
            expected_companytype = company_test_data['company_type']
            expected_email = company_test_data['email']
            expected_country = company_test_data['country']
            expected_province = company_test_data['province']
            expected_city = company_test_data['city']
            expected_district = company_test_data['district']
            # Check if company name is present in the page
            page_source = driver.page_source.lower()
            assert expected_name.lower() in page_source, f"Company name '{expected_name}' should be present on the page"
            assert expected_industrytype.lower() in page_source, f"Industry type '{expected_industrytype}' should be present on the page"
            assert expected_companytype.lower() in page_source, f"Company type '{expected_companytype}' should be present on the page"
            assert expected_email.lower() in page_source, f"Email '{expected_email}' should be present on the page"
            assert expected_country.lower() in page_source, f"Country '{expected_country}' should be present on the page"
            assert expected_province.lower() in page_source, f"Province '{expected_province}' should be present on the page"
            assert expected_city.lower() in page_source, f"City '{expected_city}' should be present on the page"
            assert expected_district.lower() in page_source, f"District '{expected_district}' should be present on the page"