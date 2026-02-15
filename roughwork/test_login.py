import pytest
from playwright.sync_api import sync_playwright, Page


def test_login(page:Page,set_default_viewport):
    # with sync_playwright() as p:
    #     browser = p.chromium.launch( headless=False,slow_mo=2000)
    #
    #     browsercontext = browser.new_context()

        # page = browsercontext.new_page()

    page.set_viewport_size({"height":1920, "width":1080})
    page.goto("https://production.sureprep.com/")

    page.locator(".Cont-Btn").click()
    page.locator("#username").fill("pranay.rahate@thomsonreuters.com")
    page.locator("._button-login-id").click()
    page.wait_for_load_state("networkidle")
    page.locator("#username").fill("6124529")  # enter user name
    page.locator("#password").fill("Scrambler@400T")  # password

    page.locator('div[class="ping-checkbox-container stacked"]').click()  # clicking on the checkbox

    page.locator("#signOnButton").click()
    page.wait_for_timeout(12000)
    # exp_err=page.locator(".ping-error")
    # expect(exp_err).to_contain_text("We didn't recognize the username or password you entered. Please try again.")


    # page.locator("#signOnButton").click()

    # page.wait_for_timeout(10000)
    expected_domain = "Testing-07".upper()
    page.select_option("select", label=expected_domain)

    page.locator("#btnSubmit").click()
    page.wait_for_load_state("load")
    current_url = page.url
    print("Update URL ->", current_url)
    title = page.title()
    print("Title ->", title)

