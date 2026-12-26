class TestCategoryPage:
    def test_category_has_products(self):
        self.page.goto("https://www.decathlon.co.il/7778-אוהלים")
        assert "אוהלים" in self.category_page.get_title()
        assert self.category_page.get_products_count() >0

        
    def test_product_names_are_not_empty(self):
        self.page.goto("https://www.decathlon.co.il/7778-אוהלים")
        names = self.category_page.get_product_names()
        assert len(names) > 0
        for name in names:
            assert name.strip() != ""