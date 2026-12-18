from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.page_title = page.locator('[data-test="title"]')
        self.cart_items = page.locator(".cart_item")
        self.cart_item_names = self.cart_items.locator(
            '[data-test="inventory-item-name"]'
        )
        self.cart_remove_buttons = self.cart_items.locator(
            'button[data-test^="remove"]'
        )

    def get_page_title(self):
        return self.page_title.inner_text()

    def get_cart_items_count(self):
        return self.cart_items.count()

    def get_cart_items(self) -> list[str]:
        return self.cart_item_names.all_text_contents()

    def click_remove_item(self, product_name: str) -> None:
        product_card = self.cart_items.filter(has_text=product_name)
        product_card.locator('button[data-test^="remove"]').click()

