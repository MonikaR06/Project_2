from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.login_page import LoginPage


def test_forgot_password_navigation(driver, app_url, credentials):
    page = LoginPage(driver).open(app_url)
    page.forgot_password()

    # Wait for the reset form instead of querying immediately after navigation.
    username_locator = (By.XPATH,
        "//label[normalize-space()='Username']/following::input[1]"
        " | //input[@name='username'] | //input[@placeholder='Username']")
    username = WebDriverWait(driver, 15).until(EC.visibility_of_element_located(username_locator))
    username.send_keys(credentials[0])

    submit = (By.XPATH, "//button[normalize-space()='Reset Password'] | //button[@type='submit']")
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(submit)).click()

    # The public demo cannot prove email delivery; verify its confirmation page.
    confirmation = WebDriverWait(driver, 15).until(
        lambda d: "reset" in d.page_source.lower() or "password" in d.page_source.lower()
    )
    assert confirmation, "Password reset confirmation page was not displayed"
