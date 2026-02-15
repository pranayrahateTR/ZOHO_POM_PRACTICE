import time

import allure
import pytest

from pages.All_apps_Page import All_apps
from pages.homepage import HomePage
from testcases.BaseTest import BaseTest
from utilities import dataProvider


class Test_LoginPage(BaseTest):
    # @allure.feature("Go to login")
    # @allure.severity(allure.severity_level.CRITICAL)
    # def test_gotologin(self,page):
    #     with allure.step("Executing Go to Login test"):
    #         hp=HomePage(page)
    #         hp.do_login()
    #         time.sleep(3)

    @allure.feature("login test")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("LoginID,Password",dataProvider.get_data("logindata"))
    def test_doLogin(self,page,LoginID,Password):
        with allure.step("Executing Do Login test"):
            hp = HomePage(page)
            hp.goto_loginpage().doLogin(LoginID,Password).do_logout()

    @allure.feature("select app test")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("LoginID,Password",dataProvider.get_data("logindata"))
    @pytest.mark.parametrize("All_Apps", dataProvider.get_data("All_apps_test"))
    def test_select_apps(self,page,LoginID,Password,All_Apps):
        with allure.step("Executing Do Login test"):
            hp = HomePage(page)
            hp.goto_loginpage().doLogin(LoginID,Password)
            ap=All_apps(page)

            ap.verify_element_text("verify_text_on_All_Apps", "expected_all_apps_text")

            # ap.goto_crm_page().crm_page()


            if All_Apps=="calendar":
                ap.goto_calendar_page()
                time.sleep(10)

            elif   All_Apps=="cliq":
                ap.goto_cliq_page()

            elif All_Apps=="crm":
                ap.goto_crm_page()

            elif All_Apps=="Desk":
                ap.goto_Desk_page()

            elif All_Apps=="Mail":
                ap.goto_mail_page()

            elif All_Apps=="Meeting":
                ap.goto_meeting_page()
            elif All_Apps=="Pdf Editor":
                ap.goto_pdf_editor_page()
            elif All_Apps=="People":
                ap.goto_people_page()
            elif All_Apps=="Projects":
                ap.goto_projects_page()
            elif All_Apps=="Sheet":
                ap.goto_sheet_page()
            elif All_Apps=="Show":
                ap.goto_show_page()
            elif All_Apps=="Workdrive":
                ap.goto_workdrive_page()
            elif All_Apps=="Writer":
                ap.goto_writer_page()





