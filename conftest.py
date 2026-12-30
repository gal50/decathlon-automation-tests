import pytest
from pages.home_page import HomePage
from pages.category_page import CategoryPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage


@pytest.fixture(scope="class", autouse=True)
def setup_page_class(request, browser):
    context = browser.new_context(
        viewport={"width": 1440, "height": 900},
        locale="he-IL",
        timezone_id="Asia/Jerusalem",
    )
    page = context.new_page()

    request.cls.page = page
    request.cls.home_page = HomePage(page)
    request.cls.category_page = CategoryPage(page)
    request.cls.login_page = LoginPage(page)
    request.cls.product_page = ProductPage(page)
    request.cls.home_page.open()

    yield

    context.close()
