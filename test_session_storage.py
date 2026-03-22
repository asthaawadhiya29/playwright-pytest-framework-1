import time

import pytest
from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils

@pytest.mark.smoke
def test_session(playwright: Playwright):
    apiUtilobj=APIUtils()
    getToken=apiUtilobj.getToken(playwright)
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    # script to inject token in session local storage
    page.add_init_script(f"""localStorage.setItem('token','{getToken}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button",name="ORDERS").click()
    expect(page.get_by_text("Your Orders")).to_be_visible()




