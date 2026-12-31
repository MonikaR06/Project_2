from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):
    USER_DROPDOWN = (By.CSS_SELECTOR, "span.oxd-userdropdown-tab")
    LOGOUT = (By.XPATH, "//a[normalize-space()='Logout']")
    MENU_ITEMS = ["Admin", "PIM", "Leave", "Time", "Recruitment", "My Info", "Performance", "Dashboard"]

    def menu_locator(self, name):
        return (By.XPATH, f"//span[normalize-space()='{name}']")

    def menu_is_visible(self, name):
        return self.is_visible(self.menu_locator(name))

    def open_menu(self, name):
        self.click(self.menu_locator(name))

    def logout(self):
        self.click(self.USER_DROPDOWN)
        self.click(self.LOGOUT)
