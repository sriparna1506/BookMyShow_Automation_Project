import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Event:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)
        self.event_section=(By.XPATH,"//a[@href='/explore/events-kolkata?cat=CT']")
        self.music=(By.XPATH,"//a[@href='https://in.bookmyshow.com/events/satrangi-re-by-sonu-nigam-kolkata/ET00455982']")

    def click_event(self):
        self.wait.until(EC.element_to_be_clickable(self.event_section)).click()
        time.sleep(1)
    def event_card(self):
        for i in range(10):
             self.driver.execute_script("window.scrollBy(0, 200);")
             time.sleep(1)