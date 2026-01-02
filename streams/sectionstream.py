import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Streams:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.click_stream=(By.XPATH,"//a[@href='/explore/c/stream?cat=Online Streaming Events']")
        self.upcoming = (By.XPATH, "//a[@href='https://in.bookmyshow.com/movies/kolkata/nuclear-now/ET00478731']")

    def streaming(self):
        self.wait.until(EC.element_to_be_clickable(self.click_stream)).click()
        time.sleep(4)
        print("Clicked")
    def stream_card(self):
        # card = self.wait.until(EC.visibility_of_element_located(self.upcoming))
        # self.driver.execute_script("arguments[0].scrollIntoView();", card)
        # card.click()
        # time.sleep(4)
        for i in range(8):
            self.driver.execute_script("window.scrollBy(0, 300);")
            time.sleep(1)