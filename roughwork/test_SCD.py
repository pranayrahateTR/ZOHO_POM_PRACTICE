from playwright.sync_api import sync_playwright,Page
import pytest

@pytest.mark.smoke
def test_browser(page:Page):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        browsercontext=browser.new_context()
        page = browsercontext.new_page()
        page.goto("http://www.google.com/")
        page.locator("[name='q']").fill("q")


