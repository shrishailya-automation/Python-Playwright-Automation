
from playwright.sync_api import expect


class ProductsPage:

    def __init__(self, page):
        self.page = page
        self.page_title = page.locator(".title")

    def get_page_title(self):
        return self.page_title.inner_text()

    def verify_products_page(self):
        expect(self.page_title).to_have_text("Products")
        return True
