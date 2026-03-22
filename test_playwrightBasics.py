from playwright.sync_api import Page, expect, Playwright
import time
def test_Basics(playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://rahulshettyacademy.com/")

# chromium headless mode 1 single context
def test_playwrightShortcut(page:Page):
    page.goto("https://rahulshettyacademy.com/")

def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link",name="terms and conditions").click()
    page.get_by_role("button",name="sign In").click()
    # Incorrect username/password assertion
    expect(page.get_by_text("Incorrect username/password")).to_be_visible()



# run using firefox browser
def test_firefoxBrowser(playwright:Playwright):
    firefoxBrowser = playwright.firefox.launch(headless=False)
    context= firefoxBrowser.new_context()
    page=context.new_page()
    page.goto("https://rahulshettyacademy.com/")
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="sign In").click()
    # Incorrect username/password assertion
    expect(page.get_by_text("Incorrect username/password")).to_be_visible()




