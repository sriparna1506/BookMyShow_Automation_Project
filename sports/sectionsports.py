import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SportsSection:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.sport=(By.XPATH,"//a[@href='/explore/sports-kolkata?cat=SP']")
        self.cycling =(By.CSS_SELECTOR,".sc-ije77g-0.gBJQUA div")
        self.event=(By.XPATH,"//a[@href='https://in.bookmyshow.com/sports/kolkata-icc-men-s-t20-wc-2026/ET00473576']")

    def click_sports(self):
        self.wait.until(EC.element_to_be_clickable(self.sport)).click()
        time.sleep(3)
        print("Sports successfully clicked")
    # def click_cycling(self):
    #     l= self.driver.find_elements(*self.cycling)
    #     for i in l:
    #         if i.text=="Cycling":
    #             self.wait.until(EC.element_to_be_clickable(i)).click()
    #     time.sleep(5)
    def click_event(self):
        time.sleep(3)
        self.wait.until(EC.element_to_be_clickable(self.event)).click()
        time.sleep(5)


