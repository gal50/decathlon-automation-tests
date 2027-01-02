from pages.base_page import BasePage

class CategoryPage(BasePage):
    def __init__(self, page): 
        self.page = page
    def get_title(self):
        return self.page.locator(".u-typo-title-l.listing-page_title").inner_text()
    def get_products_count(self):
        return self.page.locator("main article").count()
    def get_product_names (self):
        return self.page.locator ("main article h2").all_text_contents()
    def get_product_prices(self):
        price_elements = self.page.locator('main article [data-testid="current-price"]')
        prices = []
        for i in range(price_elements.count()):
            value = price_elements.nth(i).get_attribute("data-value")
            prices.append(float(value))
        return prices
    def sort_by_lowest_price(self):
        self.page.locator(".js-sort-by").select_option(value="price_asc")
        self.page.wait_for_timeout(3000)

    def click_first_product(self):
        self.page.locator("main article .js-product-card-link").first.click()
       
    def go_to_cart(self):
        self.page.locator('[data-testid="action-navigate-to-cart"]').first.click()
    


    
    

