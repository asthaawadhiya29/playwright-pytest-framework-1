# rewriting test_web_api.py in framework standards
import json
import time

import pytest
from playwright.sync_api import Playwright, expect

from pageObjects.login import LoginPage
from conftest import browserInstance
from utils.apiBaseFramework import APIFrameworkUtils
# testdata-> from json file->utils->access into tests
# if test fails when running from python then update path as-'playwright/data/credential.json'
with open('data/credentials.json') as f:
        # converting json file in python object
    testdata=json.load(f)
    user_credentials_list=testdata["user_credentials"]

# to run test from terminal using commands-
# pytest --browser_name chrome -m smoke -n 3 --tracing on --html=report.html
@pytest.mark.parametrize('user_credentials',user_credentials_list)
def test_e2e_api(playwright:Playwright,browserInstance,user_credentials,):
    userEmail=user_credentials["userEmail"]
    userPassword=user_credentials["userPassword"]
    # create order
    apiFrameworkUtilsObj = APIFrameworkUtils()
    orderId = apiFrameworkUtilsObj.createOrder(playwright, user_credentials)
    print("orderId=", orderId)
    # Login
    # browserintance is actually returning page therefore we are passing it as argument here
    loginPage=LoginPage(browserInstance)
    # we are providing url from conftest file
    # loginPage.navigate_to_login_page()
    # dashboard
    dashboardPage=loginPage.login(userEmail,userPassword)
    # orderhistory
    orderHistory=dashboardPage.selectOrderNavLink()
    # orderdetails
    orderDetails=orderHistory.selectOrder(orderId)
    orderDetails.verifyOrderMessage()







