import os

import pytest
from dotenv import load_dotenv


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome",help="browser selection")
    parser.addoption("--url_name", action="store", default="https://rahulshettyacademy.com/client", help="server selection")

# accessible to all tests and automatically takes parameters with the help of request to return those parameters
@pytest.fixture(scope='session')
def user_credentials(request):
    return request.param

@pytest.fixture
# we are not saying scope=session because we want it to run for all users, if put scope=session, it won't open new page for new user.
def browserInstance(playwright,request):
    browser_name = request.config.getoption("browser_name")
    url_name = request.config.getoption("url_name")
    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto(url_name)
    yield page
    context.close()
    browser.close()

# Load .env file once to get user credentials
# load_dotenv()
# these creds are for standalone tests, framework creds are in credentials.json file.
# this will only work when the standalone test are triggered using pytest command because conftest file runs when pytest command is triggered.
# @pytest.fixture
# def user_cred():
#     """
#     Returns a single dictionary with credentials
#     """
#     return {
#         "email": os.getenv("EMAIL"),
#         "password": os.getenv("PASSWORD"),
#     }
# for now I will load this env file in each testscript where user creds are needed so that I do not have to change test function arguments and individual test can also be triggered without having to use pytest command.
