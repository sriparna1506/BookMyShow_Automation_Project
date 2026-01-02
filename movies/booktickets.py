import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Booktickets:
    def __init__(self,driver):
        self.driver= driver
        self.wait = WebDriverWait(self.driver, 10)
        self.a = (By.XPATH, "//a[@href='https://in.bookmyshow.com/movies/kolkata/dhurandhar/ET00452447']")
        self.ticket = (By.XPATH, "//span[text()='Book tickets']")
        self.b=(By.XPATH,"//div[contains(text(),'Continue')]")
        self.aboutmovie=(By.XPATH,"//section[@id='component-1']//span")
        self.cast=(By.XPATH,"//section[@id='component-6']")
        self.castname=(By.XPATH,"//section[@id='component-6']//a//h5")

    def scroll_movie(self):
        movie = self.wait.until(EC.element_to_be_clickable(self.a))
        self.driver.execute_script("arguments[0].scrollIntoView(true)", movie)
        self.wait.until(EC.element_to_be_clickable(movie)).click()
        time.sleep(5)
    def about(self):
        about_section= self.driver.find_element(*self.aboutmovie).text
        print(about_section)

    def scroll_cast(self):
        movie = self.wait.until(EC.presence_of_element_located(self.cast))
        self.driver.execute_script("arguments[0].scrollIntoView(true)", movie)
        print(("Casts :"))
        cast_section= self.wait.until(EC.visibility_of_all_elements_located(self.castname))
        for i in cast_section:
            print(i.text)
        time.sleep(5)

    def book_ticket(self):
        Ticket=self.wait.until(EC.visibility_of_element_located(self.ticket))
        Ticket.click()
        self.wait.until(EC.element_to_be_clickable(self.b)).click()
        time.sleep(3)




