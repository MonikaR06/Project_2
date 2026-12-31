
import logging

from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, WebDriverException

from pages.base_page import BasePage

logger = logging.getLogger("orangehrm")


class LoginPage(BasePage):
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ALERT = (By.CSS_SELECTOR, ".oxd-alert-content-text")
    FORGOT_LINK = (By.CSS_SELECTOR, "p.orangehrm-login-forgot-header")

    def open(self, url):
        logger.info("Opening OrangeHRM login page")

        try:
            self.driver.get(url)
        except (TimeoutException, WebDriverException) as exc:
            logger.warning(
                "Navigation timeout/error; checking login page: %s", exc
            )
            self.waits.visible(self.USERNAME)

        self.waits.visible(self.USERNAME)
        logger.info("OrangeHRM login page opened successfully")
        return self

    def login(self, username, password):
        logger.info("Entering username")
        self.type_text(self.USERNAME, username)

        logger.info("Entering password")
        self.type_text(self.PASSWORD, password)

        logger.info("Clicking Login button")
        self.click(self.LOGIN_BUTTON)

        logger.info("Login form submitted")

    def error_message(self):
        message = self.text(self.ALERT)
        logger.warning("Login validation message displayed: %s", message)
        return message

    def forgot_password(self):
        logger.info("Clicking Forgot Password link")
        self.click(self.FORGOT_LINK)
        logger.info("Forgot Password page opened")
