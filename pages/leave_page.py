from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage


class LeavePage(BasePage):
    EMPLOYEE_INPUT = (By.XPATH, "//label[normalize-space()='Employee Name']/following::input[1]")

    def open_assign_leave(self):
        self.click((By.XPATH, "//span[normalize-space()='Leave']"))
        self.click((By.XPATH, "//a[normalize-space()='Assign Leave']"))

    def _choose_employee(self, employee):
        self.type_text(self.EMPLOYEE_INPUT, employee)
        option = (By.XPATH,
                  f"//div[@role='option'][contains(normalize-space(.), \"{employee}\")]"
                  f" | //div[contains(@class,'oxd-autocomplete-option')][contains(normalize-space(.), \"{employee}\")]")
        try:
            WebDriverWait(self.driver, 12).until(EC.element_to_be_clickable(option)).click()
        except TimeoutException as exc:
            raise TimeoutException(
                f"No employee suggestion found for '{employee}'. Verify TEST_EMPLOYEE_NAME "
                "against an active employee in the demo application."
            ) from exc

    def assign_leave(self, employee, leave_type, from_date, to_date):
        self._choose_employee(employee)
        self.click((By.XPATH, "//label[normalize-space()='Leave Type']/following::div[contains(@class,'oxd-select-text')][1]"))
        self.click((By.XPATH, f"//div[@role='option']//*[normalize-space()='{leave_type}']"))
        self.type_text((By.XPATH, "//label[normalize-space()='From Date']/following::input[1]"), from_date)
        self.type_text((By.XPATH, "//label[normalize-space()='To Date']/following::input[1]"), to_date)
        self.click((By.XPATH, "//button[normalize-space()='Assign']"))
