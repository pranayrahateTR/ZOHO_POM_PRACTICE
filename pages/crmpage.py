from pages.basepage import BasePage


class crm_page(BasePage):

    def __init__(self, page):
        super().__init__(page)

    def crm_page(self):
        self.click("profile_CSS")
        self.click_by_text("Signout_button_text")
