from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__ (self,driver):
        self.driver = driver
        self.username = (By.NAME, "username")
        self.password = (By.NAME, "password")
        self.login_button = (By.CSS_SELECTOR, "button[type='submit']")
        self.dashboard_header =(By.XPATH, "//h6[text()='Dashboard']")

    def load (self, url):
            """open the login page"""
            self.driver.get(url)


    def login(self, user, pwd):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.username))
        self.driver.find_element(*self.username).send_keys(user)
        self.driver.find_element(*self.password).send_keys(pwd)
        self.driver.find_element(*self.login_button).click()

    def get_dashboard_text(self):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.dashboard_header)).text




