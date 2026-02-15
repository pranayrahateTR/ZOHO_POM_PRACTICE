import time

from pages.basepage import BasePage
from pages.calendar_page import calendar_page
from pages.crmpage import crm_page


class All_apps(BasePage):
    #constructor calliing
    def __init__(self,page):
        super().__init__(page)

#method for going to each apps on the page

    def goto_calendar_page(self):
        self.click("logo_Calendar")
        return calendar_page(self.page)



    def goto_cliq_page(self):
        self.click("logo_cliq")
        time.sleep(10)

    def goto_crm_page(self):
        time.sleep(10)
        self.click("logo_crm")
        time.sleep(2)
        return crm_page(self.page)

    def goto_Desk_page(self):
        self.click("logo_support")


    def goto_mail_page(self):
        self.click("logo_mail")

    def goto_meeting_page(self):
        self.click("logo_meeting")

    def goto_pdf_editor_page(self):
        self.click("logo_pdfeditor")
        time.sleep(2)

    def goto_people_page(self):
        self.click("logo_people")

    def goto_projects_page(self):
        self.click("logo_projects")

    def goto_sheet_page(self):
        self.click("logo_sheet")

    def goto_show_page(self):
        self.click("logo_show")

    def goto_workdrive_page(self):
        self.click("logo_workdrive")

    def goto_writer_page(self):
        self.click("logo_writer")