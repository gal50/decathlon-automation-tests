import time
from playwright.sync_api import Page

class BasePage:

    def __init__(self, page:Page):
        self.page = page
    def goto(self, url):
        self.page.goto(url)

    def fill_text(self, locator, text):
        time.sleep(1)
        self.page.locator(locator).highlight()
        self.page.locator(locator).fill(text)

    def click(self, locator):
        time.sleep(0.5)
        self.page.locator(locator).highlight()
        self.page.locator(locator).click()

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()

