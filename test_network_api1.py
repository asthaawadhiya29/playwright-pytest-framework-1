import os

from dotenv import load_dotenv
from playwright.sync_api import Page
# Load .env file once to get user credentials
load_dotenv()
user_cred={
    "email":os.getenv("EMAIL"),
    "password":os.getenv("PASSWORD")
}
# Intercepting network response to check message on screen when there are no orders
fakePayloadOrderResponse={"data":[],"message":"No Orders"}
# API call from browser->api call contact server and return back response to browser(we are tweeking response with fake response)->browser use response to generate html
def intercept_response(route):
    route.fulfill(json=fakePayloadOrderResponse)

def test_Network_1(page:Page):
    email = user_cred["email"]
    password = user_cred["password"]
    page.goto("https://rahulshettyacademy.com/client")
    # route makes the playwright to listen to the given url and trigger event provided in second argument when the request was hit
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*",intercept_response)
    page.locator("//input[@id='userEmail']").fill(email)
    page.locator("#userPassword").fill(password)
    page.get_by_role("button", name="Login").click()

    #   Verify message when no orders are present
    page.get_by_role("button", name="ORDERS").click()
    order_text=page.locator(".mt-4").text_content()
    print(order_text)
