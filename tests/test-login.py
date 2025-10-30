import pytest
from selenium import webdriver
from config.settings import BASE_URL,CREDENTIALS
from page_objects.login_page import LoginPage
import time


@pytest.fixture

def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    time.sleep(10)


def test_login_valid_user(driver):
    page = LoginPage(driver)
    page.load(BASE_URL)
    page.login(CREDENTIALS["username"], CREDENTIALS["password"])
    dashboard_text = page.get_dashboard_text()
    assert dashboard_text == "Dashboard"

