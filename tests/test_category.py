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

    def test_product_names_count_matches_products_count(self): 
        self.page.goto("https://www.decathlon.co.il/7778-אוהלים")
        names = self.category_page.get_product_names()
        assert len(names)==self.category_page.get_products_count()

    def test_product_prices_are_positive(self):
        self.page.goto("https://www.decathlon.co.il/7778-אוהלים")
        prices = self.category_page.get_product_prices()
        assert len(prices)==self.category_page.get_products_count()
        for price in prices:
            assert price > 0



           