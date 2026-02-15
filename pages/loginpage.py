import time

from pages.All_apps_Page import All_apps
from pages.basepage import BasePage

class LoginPage(BasePage):
    def __init__(self,page):
        super().__init__(page)

    def doLogin(self,LoginID,Password):
        self.type("emailid_XPATH",LoginID)
        self.click("Nextbtn_XPATH")

        self.type("Password_XPATH",Password)
        self.click("Singinbtn_XPATH")
        time.sleep(2)
        return self


    def do_logout(self):
        self.click("Logout_XPATH")
        time.sleep(2)
        self.click("Signoutlink_XPATH")
        return All_apps(self.page)