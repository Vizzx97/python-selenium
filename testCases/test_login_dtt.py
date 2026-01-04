import os
import time

import pytest
from selenium import webdriver
from Utilities.customLogger import LogGen
from pageObjects.LoginPage import Login
from Utilities.readProperties import ReadConfig
from Utilities import XLUtils

class Test_002_ddt_login:

    path =".//testData/LoginData.xlsx"
    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen.loggen()

    def test_login_ddt(self,setup):
        self.logger.info("*****************Test_002_test_login_ddt*******************")
        self.driver = setup
        self.logger.info("Opening URL")
        self.driver.get(self.baseURL)
        self.lp=Login(self.driver)
        self.rows = XLUtils.getRowCount(self.path,'Sheet1')
        self.logger.info(f"Number of rows in excel is:{self.rows}")
        lst_status=[]

        for r in range(2,self.rows+1):
            self.user = XLUtils.readData(self.path,'Sheet1',r,1)
            self.password = XLUtils.readData(self.path,'Sheet1',r,2)
            self.exp = XLUtils.readData(self.path, 'Sheet1', r, 3)

            self.logger.info("entering email id")
            self.lp.enter_Email(email=self.user)
            time.sleep(3)
            self.logger.info("entering password")
            self.lp.enter_password(password=self.password)
            time.sleep(3)
            self.logger.info("clicking login button")
            self.lp.click_login()
            time.sleep(15)
            act_title = self.driver.title
            if act_title =="Dashboard / nopCommerce administration":
                if self.exp == "Pass":
                    self.logger.info("****************Test Passed************************")
                    self.logger.info("clicking logout button")
                    self.lp.click_logout()
                    lst_status.append("Pass")
                elif self.exp == "Fail":
                    self.logger.info("****************Test failed************************")
                    self.logger.info("clicking logout button")
                    self.lp.click_logout()
                    lst_status.append("Fail")
            elif act_title != "Dashboard / nopCommerce administration":
                if self.exp == "Pass":
                    self.logger.info("****************Test failed************************")
                    lst_status.append("Fail")
                elif self.exp == "Fail":
                    self.logger.info("****************Test Passed************************")
                    lst_status.append("Pass")
        if "Fail" not in lst_status:
            self.logger.info("###########################DDT test Passed###############################")
            self.driver.close()
            assert True
        else:
            self.logger.info("###########################DDT test Failed###############################")
            self.driver.close()
            assert False
        self.logger.info("*****************Test_002_test_login_ddt completed*******************")