
class TestHomePage:
    
    def test_home_page_title(self):
        self.home_page.open()
        title = self.home_page.get_title()
        assert title.strip()!=""