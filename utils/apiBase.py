import os

from dotenv import load_dotenv
from playwright.sync_api import Playwright
# Load .env file once to get user credentials
load_dotenv()
user_cred={
    "email":os.getenv("EMAIL"),
    "password":os.getenv("PASSWORD")
}

payLoad = {"orders": [{"country": "India", "productOrderedId": "6960eac0c941646b7a8b3e68"}]}

class APIUtils:
    def getToken(self, playwright: Playwright):
        email=user_cred["email"]
        password=user_cred["password"]
        payload = {"userEmail":email, "userPassword":password}
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("api/ecom/auth/login",
                                            data=payload)
        assert response.ok
        print("token=",response.json().get("token"))
        responseBody = response.json()
        return responseBody["token"]

    def createOrder(self,playwright:Playwright):
        token=self.getToken(playwright)
        api_request_context=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response=api_request_context.post(url="api/ecom/order/create-order",
                                 data=payLoad,
                                 headers={"Authorization":token,"Content-Type": "application/json"}
                                 )
        assert response.ok
        responseBody = response.json()
        # responseBody["orders"] will return list of order we need first order only.
        orderId = responseBody["orders"][0]
        return orderId





