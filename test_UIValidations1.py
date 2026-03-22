from playwright.sync_api import Page, expect


def test_UIValidationDynamicScript(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username").fill("rahulshettyacademy")
    page.get_by_label("Password").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button",name="Sign In").click()
    iphoneProduct=page.locator("app-card").filter(has_text="iphone X")
    iphoneProduct.get_by_role("button").click()
    nokiaProduct=page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaProduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)

#     When a new window opens by clicking on link provided in the base page, we need to store new page info in separate object
#     because the page object will point to base page only.

def test_childWindowHandle(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
#     write closure
    with page.expect_popup() as newPage_info:
        # blinking text has two elements, we want to click 1st one or locator(".blinkingText").nth(0).click()
        # or we write locator("//a[contains(text(),'Free Access to InterviewQues/ResumeAssistance/Mate')]")
        page.locator(".blinkingText").first.click()
        childPage=newPage_info.value
        text=childPage.locator(".red").text_content()
        print(text)
        # text->Please email us at mentor@rahulshettyacademy.com with below template to receive response
        email=text.split("at")[1].strip().split(" ")[0]
        # split is separate words based on argument provided and strip() to cut spaces from begining and end
        assert email=="mentor@rahulshettyacademy.com"









