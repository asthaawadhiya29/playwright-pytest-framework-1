import os
import time

from dotenv import load_dotenv
from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils
# Load .env file once to get user credentials
load_dotenv()
user_cred={
    "email":os.getenv("EMAIL"),
    "password":os.getenv("PASSWORD")
}

def test_e2e_api(playwright:Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    # create order
    apiUtilsObj=APIUtils()
    orderId=apiUtilsObj.createOrder(playwright)
    print("orderId=",orderId)

    page.goto("https://rahulshettyacademy.com/client")
    page.locator("//input[@id='userEmail']").fill(user_cred["email"])
    page.locator("#userPassword").fill(user_cred["password"])
    page.get_by_role("button",name="Login").click()

#   Verify that order id is on order history page and view order details
    page.get_by_role("button",name="ORDERS").click()
    row=page.locator("tr").filter(has_text=orderId)
    row.get_by_role("button",name="View").click()
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    context.close()





