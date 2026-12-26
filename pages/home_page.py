from pages.base_page import BasePage


class HomePage(BasePage):
    URL = "https://www.decathlon.co.il/"

    def open(self):
        self.goto(self.URL)
        return self

    def is_loaded(self):
        return "decathlon" in self.page.url.lower()