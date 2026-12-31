import os
import secrets
import string

import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.admin_page import AdminPage


def unique_username():
    suffix = "".join(secrets.choice(string.ascii_lowercase + string.digits) for _ in range(6))
    return f"qa_user_{suffix}"


@pytest.mark.workflow
@pytest.mark.skipif(not os.getenv("TEST_EMPLOYEE_NAME"), reason="Set TEST_EMPLOYEE_NAME to an existing employee before running this workflow.")
def test_create_user_then_login_and_find_in_admin_list(driver, app_url, credentials):
    employee = os.getenv("TEST_EMPLOYEE_NAME")
    username = unique_username()
    password = "Test@12345"

    LoginPage(driver).open(app_url).login(*credentials)
    DashboardPage(driver).open_menu("Admin")
    admin = AdminPage(driver)
    admin.add_user(username, password, employee)
    assert admin.is_visible(admin.SUCCESS_TOAST), "User creation confirmation was not displayed"

    DashboardPage(driver).logout()
    LoginPage(driver).login(username, password)
    assert DashboardPage(driver).is_visible(DashboardPage.USER_DROPDOWN), "New user could not log in"

    DashboardPage(driver).logout()
    LoginPage(driver).login(*credentials)
    DashboardPage(driver).open_menu("Admin")
    admin.search_user(username)
    assert username in driver.page_source, "Newly created user was not found in the Admin list"
