from .orderHistory import OrderHistoryPage


class DashboardPage:
    def __init__(self,page):
        self.page=page


    def selectOrderNavLink(self):
        # navigate to order history page
        self.page.get_by_role("button",name="ORDERS").click()
        orderHistory = OrderHistoryPage(self.page)
        return orderHistory





