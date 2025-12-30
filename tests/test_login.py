import pytest
from pages.login_page import LoginPage
from utils.excel_reader import read_excel
import allure

@pytest.mark.smoke
def test_valid_login(driver, config):
    login = LoginPage(driver)
    login.open(config["base_url"])
    login.login("testuser", "password")
    assert "Dashboard" in driver.title

@pytest.mark.parametrize("data", read_excel("testdata/login_data.xlsx"))
def test_valid_login_with_excel(driver, config, data):
    login = LoginPage(driver)
    login.open(config["base_url"])
    login.login(data["username"], data["password"])
    assert "Dashboard" in driver.title

@pytest.mark.parametrize("data", read_excel("testdata/login_data.xlsx"))
@allure.feature("Login Feature")
@allure.story("Valid Login Scenarios")
def test_valid_login_with_allure_report(driver, config, data):
    login = LoginPage(driver)
    
    with allure.step(f"Open URL: {config['base_url']}"):
        login.open(config["base_url"])
    
    with allure.step(f"Login with user: {data['username']}"):
        login.login(data["username"], data["password"])
    
    with allure.step("Verify Dashboard page opened"):
        assert "Dashboard" in driver.title


# “Only known flaky tests are retried, not the entire suite.”
# @pytest.mark.flaky(reruns=2, reruns_delay=2)
# def test_valid_login(driver, config, data):
#     ...