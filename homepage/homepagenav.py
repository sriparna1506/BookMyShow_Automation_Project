import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Navbar:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.corporates_link = (By.XPATH, "//a[normalize-space()='Corporates']")
        self.full_name = (By.XPATH, "//input[@id='name']")
        self.company_email = (By.XPATH, "//input[@id='email']")
        self.company_name = (By.XPATH, "//input[@id='company_name']")
        self.phone = (By.XPATH, "//input[@id='mobile_number']")

    def click_corporates(self):
        self.wait.until(EC.element_to_be_clickable(self.corporates_link)).click()
        self.wait.until(EC.visibility_of_element_located(self.full_name))

    def enter_full_name(self, username):
        self.driver.find_element(*self.full_name).send_keys(username)
        time.sleep(1)

    def enter_email(self, email):
        self.driver.find_element(*self.company_email).send_keys(email)
        time.sleep(1)

    def enter_company_name(self, name):
        self.driver.find_element(*self.company_name).send_keys(name)
        time.sleep(1)

    def enter_phone(self, number):
        self.driver.find_element(*self.phone).send_keys(number)
        time.sleep(2)
