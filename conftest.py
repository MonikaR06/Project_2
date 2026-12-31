
import logging
import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

load_dotenv()

ROOT = Path(__file__).parent

# Create project folders
for folder in ("reports", "logs", "screenshots"):
    (ROOT / folder).mkdir(exist_ok=True)

# Logging configuration
logging.basicConfig(
    filename=ROOT / "logs" / "execution.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    force=True,
)

logger = logging.getLogger("orangehrm")


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=os.getenv("BROWSER", "chrome")
    )

    parser.addoption(
        "--headless",
        action="store_true",
        default=os.getenv("HEADLESS", "false").lower() == "true"
    )


# Browser fixture
@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    browser_driver = None

    try:
        logger.info("Starting browser: %s", browser)

        if browser == "chrome":
            options = ChromeOptions()
            options.page_load_strategy = "eager"

            if headless:
                options.add_argument("--headless=new")

            options.add_argument("--window-size=1440,1000")
            options.add_argument("--disable-notifications")

            browser_driver = webdriver.Chrome(options=options)

        elif browser == "firefox":
            options = FirefoxOptions()
            options.page_load_strategy = "eager"

            if headless:
                options.add_argument("-headless")

            browser_driver = webdriver.Firefox(options=options)

        elif browser == "edge":
            options = EdgeOptions()
            options.page_load_strategy = "eager"

            if headless:
                options.add_argument("--headless=new")

            options.add_argument("--window-size=1440,1000")
            browser_driver = webdriver.Edge(options=options)

        else:
            raise ValueError(
                f"Unsupported browser: {browser}. "
                "Use chrome, firefox, or edge."
            )

        browser_driver.implicitly_wait(0)
        browser_driver.set_page_load_timeout(30)
        browser_driver.set_script_timeout(30)

        logger.info("Browser started successfully: %s", browser)

        yield browser_driver

    except Exception:
        logger.exception("Browser setup or test execution failed")
        raise

    finally:
        if browser_driver is not None:
            try:
                browser_driver.quit()
                logger.info("Browser session closed")
            except Exception:
                logger.exception("Error while closing browser")


# Application URL fixture
@pytest.fixture
def app_url():
    url = os.getenv(
        "ORANGEHRM_URL",
        "https://opensource-demo.orangehrmlive.com"
    )

    logger.info("Application URL configured")
    return url


# Login credentials fixture
@pytest.fixture
def credentials():
    username = os.getenv("ORANGEHRM_USERNAME", "Admin")
    password = os.getenv("ORANGEHRM_PASSWORD", "admin123")

    logger.info("Login credentials loaded")
    return username, password


# Test execution logging and screenshot handling
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "setup":
        logger.info(
            "========== TEST STARTED: %s ==========",
            item.name
        )

    if report.when == "call":

        if report.passed:
            logger.info("TEST PASSED: %s", item.name)

        elif report.failed:
            logger.error("TEST FAILED: %s", item.name)

            driver_instance = item.funcargs.get("driver")

            if driver_instance:
                screenshot_path = (
                    ROOT / "screenshots" /
                    f"{item.name}_failure.png"
                )

                try:
                    driver_instance.save_screenshot(
                        str(screenshot_path)
                    )

                    logger.error(
                        "Failure screenshot saved: %s",
                        screenshot_path
                    )

                except Exception:
                    logger.exception(
                        "Could not save failure screenshot"
                    )

    if report.when == "setup" and report.skipped:
        logger.warning("TEST SKIPPED: %s", item.name)

    if report.when == "teardown":
        logger.info(
            "========== TEST FINISHED: %s ==========",
            item.name
        )
