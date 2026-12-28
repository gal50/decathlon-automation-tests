
class LoginPage:
    def __init__(self, page):
        self.page = page
    def enter_email(self, email):
        self.page.locator(".icon.-user").click()
        self.page.locator("#input-email").fill(email)
        self.page.locator("#lookup-btn").click()
        self.page.keyboard.press("Tab")

    def get_error_text(self):
        return self.page.locator(".textfield-error").inner_text()