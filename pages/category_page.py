from pages.base_page import BasePage

class CategoryPage(BasePage):
    def __init__(self, page): 
        self.page = page
    def get_title(self):
        return self.page.locator("main h1").inner_text()
    def get_products_count(self):
        return self.page.locator("main article").count()