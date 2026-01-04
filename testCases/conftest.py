import os
from email.policy import default
import pytest_html
from datetime import datetime
import pytest
from selenium import webdriver
from Utilities.customLogger import LogGen

logger = LogGen.loggen()

@pytest.fixture
def setup(browser):
    if browser == 'chrome':
        driver = webdriver.Chrome()
        logger.info("==============🚀 Launching Chrome Browser===============")
    elif browser == 'firefox':
        driver = webdriver.Firefox()
        logger.info("==============🚀 Launching Firefox Browser===============")
    else:
        logger.error(f"❌ Unsupported browser: {browser}")
        raise ValueError("Browser not supported")
    yield driver
    logger.info("============== 🧹 Closing Browser ==============")
    driver.quit()

def pytest_addoption(parser):
    """
    This will get value from CLI / hooks
    """
    parser.addoption("--browser",action="store",default="chrome", help="Browser to run test")

@pytest.fixture()
def browser(request):
    """
    This will return the browser value to set up method
    """
    return request.config.getoption("--browser")

#HTML REPORT
# ================= HTML REPORT METADATA =================

def pytest_configure(config):
    reports_dir = "reports"
    browser = config.getoption("--browser")
    os.makedirs(reports_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_path = os.path.join(reports_dir, f"report_{browser}_{timestamp}.html")
    config.option.htmlpath = report_path

@pytest.mark.optionalhook
def pytest_metadata(metadata):
    """
    Hook to add / remove environment info in HTML report
    """
    # Add custom metadata
    metadata["Project Name"] = "Python Selenium Automation"
    metadata["Tester"] = "Pratheek"
    metadata["Execution Time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Remove unwanted default metadata
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("setup")
        if driver:
            screenshots_dir = "reports/screenshots"
            os.makedirs(screenshots_dir, exist_ok=True)

            file_path = os.path.join(screenshots_dir, f"{item.name}.png")
            driver.save_screenshot(file_path)

