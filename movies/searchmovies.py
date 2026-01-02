import time


from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Searching:
    def __init__(self,driver):
        self.driver =driver
        self.wait = WebDriverWait(driver,10)
        self.searchbar =(By.XPATH,"//span[contains(text(),'Search for Movies')]")
        self.search_input = (By.XPATH,"//input[contains(@placeholder,'Search')]")
        #self.suggest=(By.XPATH,"//section//div//span[@class='sc-f42fb7-2 ieglPM']")


    def display_searchbar(self):
        searching=self.driver.find_element(*self.searchbar)
        assert searching.is_displayed()
        print("Searchbar is displayed")

    def search(self, moviename):
        self.wait.until(EC.element_to_be_clickable(self.searchbar)).click()
        search_box = self.driver.find_element(*self.search_input)
        time.sleep(4)
        search_box.clear()
        search_box.send_keys(moviename)
        time.sleep(4)
        # suggestions = self.wait.until(EC.visibility_of_all_elements_located(self.suggest))
        # print(len(suggestions))
        # for i in suggestions:
        #     if i.text== "Dhurandhar":
        #         i.click()
        #         break
        #
        # time.sleep(5)