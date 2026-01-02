from email.policy import default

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