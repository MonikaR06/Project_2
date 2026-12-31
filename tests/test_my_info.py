import logging

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

logger = logging.getLogger("orangehrm")


@pytest.mark.smoke
def test_my_info_sections(driver, app_url, credentials):
    LoginPage(driver).open(app_url).login(*credentials)
    DashboardPage(driver).open_menu("My Info")

    # OrangeHRM renders the My Info sections as tabs. Do not assume that each
    # tab contains a traditional HTML <form>; some sections use other layouts.
    tab_locator = (By.CSS_SELECTOR, "a.orangehrm-tabs-item")
    tabs = WebDriverWait(driver, 20).until(EC.presence_of_all_elements_located(tab_locator))
    visible_names = [tab.text.strip() for tab in tabs if tab.is_displayed() and tab.text.strip()]

    required = ["Personal Details", "Contact Details", "Emergency Contacts"]
    missing = [name for name in required if name not in visible_names]
    assert not missing, (
        f"Required My Info tabs not found. Visible tabs: {visible_names}; missing: {missing}"
    )

    # Re-find each tab before clicking because the SPA may re-render the tab bar.
    for name in required:
        locator = (By.XPATH, f"//a[contains(@class,'orangehrm-tabs-item') and normalize-space()='{name}']")
        tab = WebDriverWait(driver, 15).until(EC.element_to_be_clickable(locator))
        tab.click()
        # Confirm the selected tab is still present and the My Info page remains
        # rendered. Avoid waiting for a <form>, which is not used by every tab.
        WebDriverWait(driver, 15).until(EC.visibility_of_element_located(locator))
        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "div.orangehrm-card-container"))
        )
        logger.info("Opened My Info section: %s", name)
