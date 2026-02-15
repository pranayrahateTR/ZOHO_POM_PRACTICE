from pages import loginpage
from pages.basepage import BasePage
from pages.loginpage import LoginPage


class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    def goto_loginpage(self):
        self.click("loginbtn_XPATH")

        return LoginPage(self.page)

    # def do_SignUp(self):
    #     self.click("signupbtn_XPTH")
