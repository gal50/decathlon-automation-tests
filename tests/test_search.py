class TestSerchpage:
    def test_search_finds_products(self):
        self.home_page.open()
        self.home_page.search("מזוודה")
        count = self.category_page.get_products_count()
        assert count > 0