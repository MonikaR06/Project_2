from selenium.common.exceptions import TimeoutException
from utils.waits import Waits


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.waits = Waits(driver)

    def click(self, locator):
        self.waits.clickable(locator).click()

    def type_text(self, locator, value, clear=True):
        element = self.waits.visible(locator)
        if clear:
            element.clear()
        element.send_keys(value)

    def text(self, locator):
        return self.waits.visible(locator).text

    def is_visible(self, locator):
        try:
            return self.waits.visible(locator).is_displayed()
        except TimeoutException:
            return False
