from .dashboard import DashboardPage


class LoginPage:
    def __init__(self,page):
        self.page=page

    def navigate_to_login_page(self):
        self.page.goto("https://rahulshettyacademy.com/client/")

    def login(self,userEmail,userPassword):
        self.page.locator("//input[@id='userEmail']").fill(userEmail)
        self.page.locator("#userPassword").fill(userPassword)
        self.page.get_by_role("button", name="Login").click()
        dashboardPage=DashboardPage(self.page)
        return dashboardPage

