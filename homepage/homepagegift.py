import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Gift:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)
        self.namesend = (By.XPATH, "//input[@id='senderName']")
        self.receiver = (By.XPATH, "//input[@id='recipientName']")
        self.email=(By.XPATH,"//input[@id='recipientEmail']")
        self.receiver_mobile=(By.XPATH,"//input[@id='recipientMobile']")
        self.message=(By.XPATH,"//textarea[@id='giftcardMessage']")
        self.date=(By.XPATH,"//input[@id='dateOfGiftcard']")


    def  sender_name(self,name):
        self.driver.find_element(*self.namesend).send_keys(name)
        time.sleep(1)
    def receiver_name(self,received):
        self.driver.find_element(*self.receiver).send_keys(received)
        time.sleep(1)
    def receiver_email(self,emailsend):
        self.driver.find_element(*self.email).send_keys(emailsend)
        time.sleep(1)
    def mobile_number(self,mobile):
        self.driver.find_element(*self.receiver_mobile).send_keys(mobile)
        time.sleep(1)
    def gift_message(self,messages):
        self.driver.find_element(*self.message).send_keys(messages)
        time.sleep(1)
    def calendar(self):
        self.driver.find_element(*self.date).click()
        time.sleep(1)