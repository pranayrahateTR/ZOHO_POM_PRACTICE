import time

from pages.basepage import BasePage


class calendar_page(BasePage):
    def __init__(self, page):
        super().__init__(page)

    def view_calendar_page(self):
        (time.sleep(10))
