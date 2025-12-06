from selenium import webdriver
from selenium.webdriver.common.by import By


class Login:

    textbox_email_xpath = "//input[@id='Email']"
    textbox_password_id = "Password"
    button_login_xpath = "//button[@type='submit']"
    button_logout_linktext = "Logout"

    def __init__(self, driver):
        self.driver = driver

    def enter_Email(self,email):
        self.driver.find_element(By.XPATH, self.textbox_email_xpath).clear()
        self.driver.find_element(By.XPATH, self.textbox_email_xpath).send_keys(email)

    def enter_password(self,password):
        self.driver.find_element(By.ID, self.textbox_password_id).clear()
        self.driver.find_element(By.ID, self.textbox_password_id).send_keys(password)

    def click_login(self):
        self.driver.find_element(By.XPATH, self.button_login_xpath).click()

    def click_logout(self):
        self.driver.find_element(By.LINK_TEXT, self.button_logout_linktext).click()
