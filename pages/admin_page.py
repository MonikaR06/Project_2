from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage


class AdminPage(BasePage):
    ADD_BUTTON = (By.XPATH, "//button[normalize-space()='Add']")
    USERNAME = (By.XPATH, "(//label[normalize-space()='Username']/following::input)[1]")
    PASSWORD = (By.XPATH, "(//label[normalize-space()='Password']/following::input)[1]")
    CONFIRM_PASSWORD = (By.XPATH, "(//label[contains(normalize-space(),'Confirm')]/following::input)[1]")
    EMPLOYEE_INPUT = (By.XPATH, "//label[normalize-space()='Employee Name']/following::input[1]")
    SAVE_BUTTON = (By.XPATH, "//button[normalize-space()='Save']")
    SEARCH_USERNAME = (By.XPATH, "//label[normalize-space()='Username']/following::input[1]")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    SUCCESS_TOAST = (By.CSS_SELECTOR, ".oxd-toast-content-text")

    def _choose_dropdown(self, label, option):
        dropdown = (By.XPATH, f"//label[normalize-space()='{label}']/following::div[contains(@class,'oxd-select-text')][1]")
        self.click(dropdown)
        option_locator = (By.XPATH, f"//div[@role='option']//*[normalize-space()='{option}']")
        self.click(option_locator)

    def _choose_employee(self, employee_name):
        self.type_text(self.EMPLOYEE_INPUT, employee_name)
        # OrangeHRM renders autocomplete results asynchronously. Match the whole
        # option container because the employee name is not always inside a span.
        option = (By.XPATH,
                  f"//div[@role='option'][contains(normalize-space(.), \"{employee_name}\")]"
                  f" | //div[contains(@class,'oxd-autocomplete-option')][contains(normalize-space(.), \"{employee_name}\")]")
        try:
            WebDriverWait(self.driver, 12).until(EC.element_to_be_clickable(option)).click()
        except TimeoutException as exc:
            raise TimeoutException(
                f"No selectable employee suggestion appeared for '{employee_name}'. "
                "Check TEST_EMPLOYEE_NAME in .env and use an exact active employee name from PIM."
            ) from exc

    def add_user(self, username, password, employee_name):
        self.click(self.ADD_BUTTON)
        self._choose_dropdown("User Role", "ESS")
        self._choose_dropdown("Status", "Enabled")
        self._choose_employee(employee_name)
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.type_text(self.CONFIRM_PASSWORD, password)
        self.click(self.SAVE_BUTTON)

    def search_user(self, username):
        self.type_text(self.SEARCH_USERNAME, username)
        self.click(self.SEARCH_BUTTON)
