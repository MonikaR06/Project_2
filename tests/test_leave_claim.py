import os
from datetime import date, timedelta
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.leave_page import LeavePage


@pytest.mark.workflow
@pytest.mark.skipif(not os.getenv("TEST_EMPLOYEE_NAME"), reason="Set TEST_EMPLOYEE_NAME to an existing employee before running this workflow.")
def test_assign_leave(driver, app_url, credentials):
    employee = os.getenv("TEST_EMPLOYEE_NAME")
    LoginPage(driver).open(app_url).login(*credentials)
    leave = LeavePage(driver)
    leave.open_assign_leave()
    leave.assign_leave(
        employee,
        os.getenv("TEST_LEAVE_TYPE", "CAN - Personal"),
        (date.today() + timedelta(days=7)).strftime("%Y-%m-%d"),
        (date.today() + timedelta(days=7)).strftime("%Y-%m-%d"),
    )
    assert "success" in driver.page_source.lower() or "assigned" in driver.page_source.lower()


@pytest.mark.workflow
def test_claim_module_entry_is_available(driver, app_url, credentials):
    # Claim is a separate module and can be permission-dependent in the public demo.
    LoginPage(driver).open(app_url).login(*credentials)
    dashboard = DashboardPage(driver)
    claim = ( "xpath", "//span[normalize-space()='Claim']" )
    if driver.find_elements(*claim):
        dashboard.click(claim)
        assert "claim" in driver.current_url.lower() or "claim" in driver.page_source.lower()
    else:
        pytest.skip("Claim module is not enabled for the public demo Admin account.")
