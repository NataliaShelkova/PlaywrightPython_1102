from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.page_title = page.locator('[data-test="title"]')
        self.cart_items = page.locator(".cart_item")

    def get_page_title(self):
        return self.page_title.inner_text()

    def get_cart_items_count(self):
        return self.cart_items.count()

