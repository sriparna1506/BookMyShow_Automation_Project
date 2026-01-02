
import pytest
from selenium import webdriver

from homepage.home import HomePage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://in.bookmyshow.com/")
    print(driver.title)
    print(driver.current_url)

    yield driver
    driver.quit()
@pytest.fixture
def setup_city(driver):
    homepg = HomePage(driver)
    homepg.select_city()
    return homepg
