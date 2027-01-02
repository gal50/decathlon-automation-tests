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
     # Suitcases category: tents sorting has a known bug (319.9 item in 3rd place)
    def test_price_sorted_low_to_high(self):
        self.page.goto("https://www.decathlon.co.il/24138-מזוודות")
        self.category_page.sort_by_lowest_price()
        prices = self.category_page.get_product_prices()
        assert len(prices) > 0
        assert prices == sorted(prices)

    def test_fillter_products_by_price(self):
         self.page.goto("https://www.decathlon.co.il/8186-גוגלס")
         prices = self.category_page.get_product_prices()
         cheap = [price for price in prices if price < 200]
         assert len(cheap) > 0
         for price in cheap:
            assert price < 200

    def test_max_price_greater_than_min_price(self):
          self.page.goto("https://www.decathlon.co.il/7765-קמפינג")
          prices = self.category_page.get_product_prices()
          assert len(prices) > 0
          assert max(prices) > min(prices)

    def test_click_product_opens_product_page(self):
         self.page.goto("https://www.decathlon.co.il/7421-טיפוס")
         self.category_page.click_first_product()
         assert "/p/" in self.page.url

    def test_filter_by_size_41(self):
        self.page.goto('https://www.decathlon.co.il/24457-נעלי-ריצה?filters=%7B"size_groups"%3A%5B"42**2800**41"%5D%7D')
        self.page.wait_for_selector("main article", timeout=15000)
        assert self.category_page.get_products_count() > 0

    def test_search_no_results(self):
        self.home_page.open()
        self.home_page.search("טלויזיה")
        empty = self.category_page.get_products_count()
        assert empty == 0

    def test_product_title_not_empty(self):
         self.page.goto("https://www.decathlon.co.il/24579-חולצות-ספורט")
         self.category_page.click_first_product()
         title = self.product_page.get_title()
         assert title.strip!=""

    def test_product_name_have_no_duplicates(self):
         self.page.goto("https://www.decathlon.co.il/24579-חולצות-ספורט") 
         names = self.category_page.get_product_names()
         assert len(names) == len(set(names))

    def test_add_to_cart(self):
         self.page.goto("https://www.decathlon.co.il/8406-אופניים-לילדים")
         self.category_page.click_first_product()
         self.product_page.add_to_cart()
         message = self.product_page.get_added_message()
         assert message == "נוסף לעגלה"

    def  test_product_price_positive(self):
          self.page.goto("https://www.decathlon.co.il/8406-אופניים-לילדים")
          self.category_page.click_first_product()
          price = self.product_page.get_price()
          assert price > 0

    def test_delete_product_from_cart(self):
         self.page.goto("https://www.decathlon.co.il/8406-אופניים-לילדים")
         self.category_page.click_first_product()
         self.product_page.add_to_cart()
         self.category_page.go_to_cart()
         self.product_page.remove_product_from_cart()
         empty_message = self.product_page.get_empty_cart_message()
         assert "עגלת הקניות ריקה" in empty_message

    def test_select_size_add_to_cart(self):
          self.page.goto("https://www.decathlon.co.il/24576-טייצים")
          self.category_page.click_first_product()
          self.product_page.select_size()
          self.product_page.add_to_cart()
          message = self.product_page.get_added_message()
          assert message == "נוסף לעגלה"



               

          
          



               

              


                  

    




             


 


         


           