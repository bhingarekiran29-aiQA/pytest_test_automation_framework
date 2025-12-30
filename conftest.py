import pytest
import os
from selenium import webdriver
from dotenv import load_dotenv
from utils.config_reader import load_config
import allure

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="dev")

@pytest.fixture(scope="session")
def config(request):
    env = request.config.getoption("--env")
    return load_config(env)

@pytest.fixture
def driver(request):
    load_dotenv()
    browser = os.getenv("BROWSER", "chrome")
    if browser == "chrome":
        driver = webdriver.Chrome()
    yield driver

    # take screenshot on failure
    for item in request.node.items if hasattr(request.node, "items") else []:
        if item.rep_call.failed:
            screenshot = driver.get_screenshot_as_png()
            allure.attach(screenshot, name="screenshot", attachment_type=allure.attachment_type.PNG)

    driver.quit()
