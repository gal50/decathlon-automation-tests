
class ProductPage:
   def __init__(self, page):
       self.page = page
   def get_title(self):
       return self.page.locator(".product-info_title.u-typo-title-m.js-title").inner_text()
   def add_to_cart(self):
       self.page.locator('[data-testid="add-to-cart-button"]').click()
   def get_added_message(self):
       return self.page.locator(".popin-header__notification").inner_text()
   def get_price(self):
       return float (self.page.locator(".product-prices.js-product-prices.u-stack-xs").get_attribute("data-price-amount"))
   def remove_product_from_cart(self):
       self.page.wait_for_selector('[data-testid="item-0-actions"] button')
       self.page.locator('[data-testid="item-0-actions"] button:visible').first.scroll_into_view_if_needed()
       self.page.locator('[data-testid="item-0-actions"] button:visible').first.click()
   def get_empty_cart_message(self):
       return self.page.locator('[data-testid="empty-cart-content"]').inner_text()  
   def select_size(self):
       self.page.locator('select[name="size-selector"]').select_option(index=1)
        
   
    