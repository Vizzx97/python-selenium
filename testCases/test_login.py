import os
import time

import pytest
from selenium import webdriver
from Utilities.customLogger import LogGen
from pageObjects.LoginPage import Login
from Utilities.readProperties import ReadConfig

class Test_001_login:

    baseURL = ReadConfig.getApplicationURL()
    email = ReadConfig.getUserEmail()
    password = ReadConfig.getUserPassword()

    logger = LogGen.loggen()

    def test_Homepage_title(self,setup):
        self.logger.info("*****************Test_001_test_Homepage_title*******************")
        self.driver = setup
        self.logger.info("Opening URL")
        self.driver.get(self.baseURL)
        self.logger.info("fetching title")
        actual_title = self.driver.title
        print(os.getcwd())
        self.logger.info("verifying title")
        if actual_title == "nopCommerce demo store. Login":
            assert True
            self.driver.close()
            self.logger.info("*****************test passed******************")
        else:
            self.driver.save_screenshot(".\\screenshots\\"+"test_homepage_title.png")
            self.driver.close()
            self.logger.error("******************test failed*********************")
            assert False

    def test_login(self,setup):
        self.logger.info("*****************Test_002_test_login*******************")
        self.driver = setup
        self.logger.info("Opening URL")
        self.driver.get(self.baseURL)
        self.lp=Login(self.driver)
        self.logger.info("entering email id")
        self.lp.enter_Email(email=self.email)
        time.sleep(3)
        self.logger.info("entering password")
        self.lp.enter_password(password=self.password)
        time.sleep(3)
        self.logger.info("clicking login button")
        self.lp.click_login()
        time.sleep(15)
        act_title = self.driver.title
        self.logger.info("clicking logout button")
        self.lp.click_logout()
        if act_title =="Dashboard / nopCommerce administration":
            assert True,f"Expcted title : nopCommerce demo store. Home page title"
            self.driver.close()
            self.logger.info("*****************test passed******************")
        else:
            self.driver.save_screenshot(".\\screenshots\\"+"test_login.png")
            self.driver.close()
            self.logger.error("******************test failed*********************")
            assert False
