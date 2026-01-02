import time


from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.location = (By.CSS_SELECTOR, "ul.sc-p6ayv6-1.gOMCrp li")
        self.logo_found =(By.XPATH,"//*[local-name()='use' and @href='/chunks/icons/common-icons-91da45f5.svg#icon-bms-logo-dark']")
        self.section = (By.XPATH, "//div[@class='sc-133848s-1 sc-lnhrs7-6 sc-lnhrs7-8 bSUVYF logzmt iLOnlM']")
        self.scroll = (By.XPATH,"//body/div[@id='super-wrapper']/div[@id='super-container']/div[@role='main']/div[@class='sc-133848s-2 sc-b1h692-4 ccqrhI iehua']/div[@class='sc-b1h692-8 iAwyta']/div[4]/div[1]/div[1]")
        self.live_events = (By.XPATH, "//div[@class='sc-133848s-1 sc-lnhrs7-6 sc-lnhrs7-8 bSUVYF lcRSLp iLOnlM']")
        self.trending = (By.XPATH,"//div[contains(@class,'sc-1ljcxl3-0')]//a[@class='sc-133848s-11 sc-1ljcxl3-1 ctsexn kfmJGT']")
        # self.selectivemovies =(By.XPATH,"//div[contains(@class,'sc-1ljcxl3-0')]//a[@class='sc-133848s-11 sc-1ljcxl3-1 ctsexn kfmJGT']//div[@class='sc-7o7nez-0 dZWVtK']")
        self.show=(By.XPATH,"//a[@href='/list-your-show/']")
        self.scroll_to=(By.XPATH,"//div[@data-testid='info-item-container']//p[contains(text(),'Parties')]")
        self.list_button=(By.XPATH,"//div[@id='bottomSheet-model-close']//button//p")
        
    def select_city(self):
        time.sleep(3)
        l=self.driver.find_elements(*self.location)
        for i in l:
            if i.text=="Kolkata":
                self.wait.until(EC.element_to_be_clickable(i)).click()
                time.sleep(3)
                break

    def logo(self):
        logo = self.driver.find_element(*self.logo_found)
        assert logo.is_displayed(),"logo not found"
        print("Logo is visible")
    def header(self,count):
        for i in range(count):
            arrow = self.wait.until(EC.element_to_be_clickable(self.section))
            arrow.click()
        time.sleep(3)
    def scroll_up(self):
        scrolling= self.driver.find_element(*self.scroll)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrolling)
        time.sleep(3)
    def eventslist(self,count):
        for i in range(count):
            arrow_right = self.wait.until(EC.element_to_be_clickable(self.live_events))
            arrow_right.click()
        time.sleep(2)
    def listyourshow(self):
        self.wait.until(EC.element_to_be_clickable(self.show)).click()
        time.sleep(2)
        scrolled = self.driver.find_element(*self.scroll_to)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrolled)
        self.wait.until(EC.element_to_be_clickable(self.scroll_to)).click()
        self.wait.until(EC.element_to_be_clickable(self.list_button)).click()
        time.sleep(3)
        #self.driver.switch_to.window(self.driver.window_handles[0])

    # def trendingMovies(self):
    #     for i in range(7):
    #         self.driver.execute_script("window.scrollBy(0, 200);")
    #         time.sleep(1)

        # scrol= self.driver.find_element(*self.trending)
        # self.driver.execute_script("arguments[0].scrollIntoView();", scrol)


        #trending_section=self.driver.find_elements(*self.trending)
        # movieList=[]
        # print("Trending Movies are:")
        # print(len(trending_section))
        # for i in trending_section:
        #     print(i.text)

        # for i in trending_section:
        #     text = i.find_element(*self.selectivemovies).text
        #     if text:
        #         movieList.append(text)
        # for movie in movieList:
        #     print(movie)
        #
        # return movieList


