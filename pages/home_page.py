from pages.base_page import BasePage


class HomePage(BasePage):
    URL = "https://www.decathlon.co.il/"

    def _init_(self, page):
        self.page = page

    def open(self):
        self.goto(self.URL)
        self.accept_cookies()
        return self

    def is_loaded(self):
        return "decathlon" in self.page.url.lower()

    def accept_cookies(self):
        button = self.page.locator("#didomi-notice-agree-button")
        try:
            button.wait_for(state="visible", timeout=5000)
            button.click()
        except Exception:
            pass

    def is_whatsapp_link_visible(self):
        return self.page.locator('a[href*="wa.me/"]').first.is_visible()

    def get_whatsapp_href(self):
        return self.page.locator('a[href*="wa.me/"]').first.get_attribute("href")

    def click_whatsapp(self):
        with self.page.expect_popup() as popup_info:
         self.page.locator('a[href*="wa.me/"]').first.click()
        popup = popup_info.value
        popup.wait_for_timeout(2000)
        return popup

    def search(self,term):
       self.page.locator(".page-header_search-trigger").click()
       self.page.locator("[name=query]").fill (term)
       self.page.keyboard.press("Enter")
       self.page.wait_for_timeout(5000)

    def get_title(self):
        return self.page.title()