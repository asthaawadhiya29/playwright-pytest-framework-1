import time

from playwright.sync_api import Page, expect


def test_UIChecks(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # Hide/Display & placeholder
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button",name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    # Alertboxes
    # Anonymous functions are function without names, we can use one liner function with the help of lambda keyword
    page.on("dialog",lambda dialog:dialog.accept())
    page.get_by_role("button",name="Confirm").click()
    time.sleep(4)

#     Frame handling -> frames are not part of parent page, they are separate html page embedded in parent html.

    pageFrame=page.frame_locator("#courses-iframe")
    pageFrame.get_by_role("link",name="All Access plan").click()
    expect(pageFrame.locator("body")).to_contain_text("Happy Subscibers!")

# Assignment-1- Check price of rice=37
# In this case the table is dynamic if more products will be added,rice row may change
# if more columns are added, price column may change
# so we need to identify rice row and price column
def test_UITables(page:Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(0,page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
            priceColumn=index
            print(f"price column: {priceColumn}")
            break
    riceRow=page.locator("tr").filter(has_text="Rice")
    expect(riceRow.locator("td").nth(priceColumn)).to_have_text("37")
# Mousehover
def test_mouseHovering(page:Page):
  page.goto("https://rahulshettyacademy.com/AutomationPractice/")
  page.locator("//button[@id='mousehover']").hover()
  page.locator("//a[@href='#top']").click()



