class TestLoginpage:
     def test_invalid_email_shows_eror(self):
        self.page.goto("https://www.decathlon.co.il/")
        self.login_page.enter_email("abc")
        error = self.login_page.get_error_text()
        assert "לא תקין" in error
