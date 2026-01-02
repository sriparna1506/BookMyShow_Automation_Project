import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Changelocation:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.city=(By.CSS_SELECTOR, "ul.sc-p6ayv6-1.gOMCrp li")
        self.select_movies = (By.XPATH, "//a[@href='/explore/movies-bengaluru?cat=MT']")


    def locate(self):
        time.sleep(3)
        l = self.driver.find_elements(*self.city)
        for i in l:
            if i.text == "Bengaluru":
                self.wait.until(EC.element_to_be_clickable(i)).click()
                time.sleep(3)
                break
    def go_to_movies(self):
        self.wait.until(EC.element_to_be_clickable(self.select_movies)).click()
        print("Successfully clicked")
        time.sleep(3)
    def scrolling(self):
        for i in range(15):
            self.driver.execute_script("window.scrollBy(0, 200);")
            time.sleep(1)

