import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Offers:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.gift_link=(By.XPATH,"//a[@href='/giftcards']")
        self.card=(By.XPATH,"//ul//li[17]")


    def click_giftcards(self):
        self.wait.until(EC.element_to_be_clickable(self.gift_link)).click()
        time.sleep(4)
        print("Gift Card clicked")
    def choose_giftcards(self):
        for i in range(4):
            self.driver.execute_script("window.scrollBy(0, 200);")
            time.sleep(1)
        self.wait.until(EC.element_to_be_clickable(self.card)).click()
        time.sleep(4)
        print("Gift Card clicked")



