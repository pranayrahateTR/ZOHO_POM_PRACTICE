import allure
import pytest
from playwright.sync_api import sync_playwright, Page
import os
from datetime import datetime
import tkinter as tk

from utilities import configReader


def take_screenshot(page, screenshot_name="screenshot", subfolder="screenshots"):
    """
    Reusable function to take screenshots with timestamp

    Args:
        page: Playwright page object
        screenshot_name: Base name for the screenshot (default: "screenshot")
        subfolder: Folder name to store screenshots (default: "screenshots")

    Returns:
        str: Path where screenshot was saved
    """
    # Generate timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Create the screenshot directory path
    screenshot_dir = os.path.join(os.getcwd(), subfolder)
    os.makedirs(screenshot_dir, exist_ok=True)

    # Create full file path with timestamp
    screenshot_path = os.path.join(screenshot_dir, f"{screenshot_name}_{timestamp}.png")

    # Take screenshot
    page.screenshot(path=screenshot_path, full_page=True)

    print(f"Screenshot saved: {screenshot_path}")
    return screenshot_path


@pytest.fixture(scope="function")
def browser():
    with sync_playwright() as p:
       # browser_instance=p.chromium.launch(args=["--disable-notifications", "--start-maximized"],headless=False)
        #Code for Launching Edge Browser#
        browser_instance = p.chromium.launch(
            headless=False,
            args=["--start-maximized"],
            channel="msedge")
        yield browser_instance
        browser_instance.close()

@pytest.fixture(autouse=True)
def setup_function(page):
    page.goto(configReader.readConfig("basic info","testsiteurl"), wait_until="domcontentloaded") #Reading URL from Contest.py file
    page.wait_for_load_state("load")  # Wait for page to be fully loaded

@pytest.fixture(scope="function")
def page(browser):

    context = browser.new_context(no_viewport=True)
    # global page
    page = context.new_page()
    # page.set_viewport_size({"width": 1920, "height": 1080})
    yield page
    page.close()
    context.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to make test result available to fixtures"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(scope="function")
def capture_screenshot_on_failure(request, page):
    yield
    item = request.node
    # Check if the test failed
    if hasattr(item, "rep_call") and item.rep_call.failed:
        try:
            # Create screenshot directory if it doesn't exist
            os.makedirs("screenshot", exist_ok=True)
            screenshot_data = page.screenshot(path="screenshot/fullpage.png")
            allure.attach(screenshot_data, name="failurescreenshot",
                          attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            print(f"Could not capture screenshot: {e}")


@pytest.fixture(autouse=True)
def set_default_timeout(page: Page):
    """
    Automatically applies to all tests that use 'page'.
    Sets timeout for all tests without explicitly calling it.
    """
    page.set_default_timeout(300000)
    page.set_default_navigation_timeout(300000)

@pytest.fixture
def set_default_viewport(page: Page):
    page.set_viewport_size({"height":1920, "width":1080})
