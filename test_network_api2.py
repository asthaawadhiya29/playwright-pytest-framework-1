# mocking request before it reaches to server and getting response from server based on unauthorized new request.
import os

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page
# Load .env file once to get user credentials
load_dotenv()
user_cred={
    "email":os.getenv("EMAIL"),
    "password":os.getenv("PASSWORD")
}
def intercept_request(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6992ec7b1fe6115f6a89b03c")

@pytest.mark.smoke
def test_network_api2(page:Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*",intercept_request)
    page.locator("//input[@id='userEmail']").fill(user_cred["email"])
    page.locator("#userPassword").fill(user_cred["password"])
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    print(page.locator(".blink_me").text_content())
