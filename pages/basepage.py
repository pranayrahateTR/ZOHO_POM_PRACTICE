from utilities import configReader

import logging
import allure
from playwright.sync_api import expect

from utilities import generate_log
from utilities.generate_log import Logger

log=Logger(__name__,logging.INFO)

class BasePage:
    def __init__(self, page):
        self.page = page

    def click(self,locator, timeout=10):

       with allure.step(f"clicking on an element with locator: {locator}"):
           self.page.locator(configReader.readConfig("locators",locator)).click(timeout=timeout*1000)
           log.logger.info(f"clicking on an element with locator: {locator}")

    def type(self,locator,value):
        with allure.step(f"type on an element with locator: {locator} and value: {value}"):
            self.page.locator(configReader.readConfig("locators",locator)).fill(value)
            log.logger.info(f"typing on an element with locator: {locator} and value: {value}")

    def moveto(self,locator):
        with allure.step(f"moveto on an element with locator: {locator}"):
            self.page.locator(configReader.readConfig("locators",locator)).hover()
            log.logger.info(f"moving to an element with locator: {locator}")

    def click_by_text(self, locator, exact=True, timeout=10):
        """Click element by visible text. Locator should contain the text value in conf.ini"""
        text = configReader.readConfig("locators", locator)
        with allure.step(f"clicking on element with text: {text}"):
            self.page.get_by_text(text, exact=exact).click(timeout=timeout*1000)
            log.logger.info(f"clicked on element with text: {text}")

    def click_by_partial_text(self, locator, timeout=10):
        """Click element by partial text match. Locator should contain the text value in conf.ini"""
        text = configReader.readConfig("locators", locator)
        with allure.step(f"clicking on element containing text: {text}"):
            self.page.get_by_text(text, exact=False).click(timeout=timeout*1000)
            log.logger.info(f"clicked on element containing text: {text}")

    def click_by_role(self, locator, timeout=10):
        """Click element by ARIA role and name.
        In conf.ini, format should be: locator=role:name (e.g., button:Submit or link:Sign In)
        """
        role_and_name = configReader.readConfig("locators", locator)
        parts = role_and_name.split(":", 1)
        role = parts[0]
        name = parts[1] if len(parts) > 1 else None

        with allure.step(f"clicking on {role} with name: {name}"):
            if name:
                self.page.get_by_role(role, name=name).click(timeout=timeout*1000)
            else:
                self.page.get_by_role(role).click(timeout=timeout*1000)
            log.logger.info(f"clicked on {role} with name: {name}")

    def click_by_label(self, locator, timeout=10):
        """Click element associated with a label text. Locator should contain the label text in conf.ini"""
        label_text = configReader.readConfig("locators", locator)
        with allure.step(f"clicking on element with label: {label_text}"):
            self.page.get_by_label(label_text).click(timeout=timeout*1000)
            log.logger.info(f"clicked on element with label: {label_text}")

    def click_by_placeholder(self, locator, timeout=10):
        """Click element by placeholder attribute. Locator should contain the placeholder text in conf.ini"""
        placeholder_text = configReader.readConfig("locators", locator)
        with allure.step(f"clicking on element with placeholder: {placeholder_text}"):
            self.page.get_by_placeholder(placeholder_text).click(timeout=timeout*1000)
            log.logger.info(f"clicked on element with placeholder: {placeholder_text}")



    def verify_element_text(self, locator, expected_text_key, timeout=10):
        """Verify that a specific element contains expected text.
        Args:
            locator: The element locator key from conf.ini
            expected_text_key: The expected text key from conf.ini
        """
        element_locator = configReader.readConfig("locators", locator)
        expected_text = configReader.readConfig("locators", expected_text_key)
        with allure.step(f"verifying element {locator} has text: {expected_text}"):
            expect(self.page.locator(element_locator)).to_have_text(expected_text, timeout=timeout*1000)
            log.logger.info(f"verified element {locator} has text: {expected_text}")
            
    def verify_element_contains_text(self, locator, expected_text_key, timeout=10):
        """Verify that a specific element contains expected text (partial match).
        Args:
            locator: The element locator key from conf.ini
            expected_text_key: The expected text key from conf.ini
        """
        element_locator = configReader.readConfig("locators", locator)
        expected_text = configReader.readConfig("locators", expected_text_key)
        with allure.step(f"verifying element {locator} contains text: {expected_text}"):
            expect(self.page.locator(element_locator)).to_contain_text(expected_text, timeout=timeout*1000)
            log.logger.info(f"verified element {locator} contains text: {expected_text}")

    def verify_page_has_text(self, text, timeout=10):
        """Verify that specific text exists on the page (pass text directly, not from config).
        Args:
            text: The expected text string to verify
        """
        with allure.step(f"verifying page has text: {text}"):
            expect(self.page.get_by_text(text)).to_be_visible(timeout=timeout*1000)
            log.logger.info(f"verified page has text: {text}")

    def verify_page_contains_text(self, text, timeout=10):
        """Verify that page contains specific text (partial match, pass text directly).
        Args:
            text: The expected text string to verify
        """
        with allure.step(f"verifying page contains text: {text}"):
            expect(self.page.get_by_text(text, exact=False)).to_be_visible(timeout=timeout*1000)
            log.logger.info(f"verified page contains text: {text}")

    def verify_element_visible(self, locator, timeout=10):
        """Verify that an element is visible on the page.
        Args:
            locator: The element locator key from conf.ini
        """
        element_locator = configReader.readConfig("locators", locator)
        with allure.step(f"verifying element is visible: {locator}"):
            expect(self.page.locator(element_locator)).to_be_visible(timeout=timeout*1000)
            log.logger.info(f"verified element is visible: {locator}")