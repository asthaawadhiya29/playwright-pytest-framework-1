from .orderDetails import OrderDetails


class OrderHistoryPage:
    def __init__(self,page):
        self.page=page

    # Verify that order id is on order history page and view order details
    def selectOrder(self,orderId):
        row=self.page.locator("tr").filter(has_text=orderId)
        row.get_by_role("button",name="View").click()
        orderDetails=OrderDetails(self.page)
        return orderDetails
