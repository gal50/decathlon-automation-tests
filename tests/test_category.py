class TestCategoryPage:
    def test_category_has_products(self):
        self.page.goto("https://www.decathlon.co.il/7778-אוהלים")
        assert "אוהלים" in self.category_page.get_title()
        assert self.category_page.get_products_count() >0