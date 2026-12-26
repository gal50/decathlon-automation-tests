import re
from playwright.sync_api import expect


class TestHomePage:
    def test_homepage_loads(self):
        expect(self.page).to_have_title(
            re.compile(r"דקטלון|Decathlon", re.IGNORECASE)
        )
        assert self.home_page.is_loaded()