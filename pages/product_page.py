
class ProductPage:
   def __init__(self, page):
       self.page = page
   def get_title(self):
       return self.page.locator(".product-info_title.u-typo-title-m.js-title").inner_text()