import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


@pytest.mark.smoke
def test_home_url_loads(driver, app_url):
    LoginPage(driver).open(app_url)
    assert "orangehrm" in driver.current_url.lower()


@pytest.mark.smoke
def test_main_menu_items_are_visible_and_clickable(driver, app_url, credentials):
    LoginPage(driver).open(app_url).login(*credentials)
    dashboard = DashboardPage(driver)
    assert dashboard.is_visible(dashboard.USER_DROPDOWN)
    for item in dashboard.MENU_ITEMS:
        locator = dashboard.menu_locator(item)
        element = dashboard.waits.clickable(locator)
        assert element.is_displayed(), f"{item} menu is not visible"
        # Avoid navigating away repeatedly; clickability is verified by the wait.
