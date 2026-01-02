import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SelectMovies:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.movies = (By.XPATH, "//a[@href='/explore/movies-kolkata?cat=MT']")
        self.a = (By.XPATH, "//a[contains(@href,'ET00407893')]//img")
        self.trailer = (By.XPATH, "//span[contains(text(),'Trailers')]")
        self.MOVIE_CARD = (By.XPATH, "//a[contains(@href,'/movies/')]")
        self.movie_name = (By.XPATH, "//a[contains(@href,'/movies/')]//div[@data-content]")
        self.avatartrailer = (By.XPATH, "//h5[contains(text(),'മലയാളം')]")

    def verifyMovies(self):
        movie_cards = self.wait.until(EC.presence_of_all_elements_located(self.MOVIE_CARD))
        assert len(movie_cards) > 0, "No movies are displayed on home page"
        print("The movies are:")
        return movie_cards

    def movieDetails(self):
        movie_cards = self.verifyMovies()
        movie_names = []
        for i in movie_cards:
            visible_text = i.text.strip() if i.text else ""
            attribute = i.get_attribute("data-content") or ""
            attribute = attribute.strip()
            name = visible_text or attribute
            if name:
                print(name)
                movie_names.append(name)
        return movie_names

    def select_movies(self):
        self.wait.until(EC.element_to_be_clickable(self.movies)).click()
        print("Successfully clicked")
        time.sleep(3)

    def find_movie(self):
        a = self.driver.find_element(*self.a)
        self.driver.execute_script("arguments[0].scrollIntoView(true)", a)
        self.wait.until(EC.element_to_be_clickable(a)).click()
        print("Movie successfully clicked")
        time.sleep(5)

    def Trailer(self):
        self.wait.until(EC.element_to_be_clickable(self.trailer)).click()
        print("trailer clicked")
        time.sleep(4)
        b = self.driver.find_element(*self.avatartrailer)
        self.driver.execute_script("arguments[0].scrollIntoView(true)", b)
        # self.wait.until(EC.element_to_be_clickable(b)).click()
        print("Trailer successfully clicked")
        time.sleep(5)