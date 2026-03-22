from playwright.sync_api import Playwright

payLoad = {"orders": [{"country": "India", "productOrderedId": "6960eac0c941646b7a8b3e68"}]}

class APIFrameworkUtils:
    def getToken(self, playwright: Playwright,user_credentials):
        user_Email=user_credentials["userEmail"]
        user_Password=user_credentials["userPassword"]
        payload = {"userEmail": user_Email, "userPassword":  user_Password}
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("api/ecom/auth/login",
                                            data=payload)
        assert response.ok
        print("token=",response.json().get("token"))
        responseBody = response.json()
        return responseBody["token"]

    def createOrder(self,playwright:Playwright,user_credentials):
        token=self.getToken(playwright,user_credentials)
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





