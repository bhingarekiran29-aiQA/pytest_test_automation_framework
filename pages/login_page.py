from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators (configurable at top level)
    USERNAME_INPUT = "username"
    PASSWORD_INPUT = "password"
    LOGIN_BUTTON = "login"

    def open(self, url):
        self.driver.get(url)

    def login(self, username, password):
        self.driver.find_element("id", self.USERNAME_INPUT).send_keys(username)
        self.driver.find_element("id", self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element("id", self.LOGIN_BUTTON).click()
