import csv
from pathlib import Path

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


def read_login_data():
    file_path = Path(__file__).parents[1] / "data" / "login_data.csv"
    with file_path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


@pytest.mark.parametrize("row", read_login_data())
def test_login_data_sets(driver, app_url, row):
    login = LoginPage(driver).open(app_url)
    login.login(row["username"], row["password"])

    if row["expected"] == "valid":
        dashboard = DashboardPage(driver)
        assert dashboard.is_visible(dashboard.USER_DROPDOWN), "Valid credentials did not open the dashboard"
        dashboard.logout()
        assert login.is_visible(login.USERNAME), "Logout did not return to the login page"
    else:
        # OrangeHRM uses an alert for invalid credentials, but empty fields can
        # instead display field-level required validation messages.
        error_locators = [
            login.ALERT,
            (By.CSS_SELECTOR, ".oxd-input-field-error-message"),
            (By.XPATH, "//*[contains(@class,'oxd-input-group')]//*[normalize-space()='Required']"),
        ]
        found_error = False
        for locator in error_locators:
            try:
                WebDriverWait(driver, 5).until(EC.visibility_of_element_located(locator))
                found_error = True
                break
            except Exception:
                continue
        assert found_error, "Invalid or empty credentials should show an error or required-field message"


@pytest.mark.smoke
def test_login_fields_are_visible_and_enabled(driver, app_url):
    page = LoginPage(driver).open(app_url)
    assert page.waits.visible(page.USERNAME).is_enabled()
    assert page.waits.visible(page.PASSWORD).is_enabled()
