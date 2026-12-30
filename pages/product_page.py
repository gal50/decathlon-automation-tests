
class ProductPage:
   def __init__(self, page):
       self.page = page
   def get_title(self):
       return self.page.locator(".product-info_title.u-typo-title-m.js-title").inner_text()
   def add_to_cart(self):
       self.page.locator('[data-testid="add-to-cart-button"]').click()
   def get_added_message(self):
       return self.page.locator(".popin-header__notification").inner_text()
   