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