import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ActivitySection:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.click_activities=(By.XPATH,"//a[@href='/explore/activities-kolkata?cat=AT']")
        self.activity_card=(By.XPATH,"//a[@href='https://in.bookmyshow.com/activities/biswa-bangla-gate/ET00095456']")
    def click_activity(self):
        self.wait.until(EC.element_to_be_clickable(self.click_activities)).click()
        time.sleep(2)

    def activity_bbg(self):
        self.wait.until(EC.element_to_be_clickable(self.activity_card)).click()
        time.sleep(4)

