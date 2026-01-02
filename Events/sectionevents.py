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
        card_event = self.driver.find_element(*self.music)
        self.driver.execute_script("arguments[0].scrollIntoView();", card_event)
        time.sleep(3)
        card_event.click()
        time.sleep(3)