from playwright.sync_api import Page
from pages.CartPage import CartPage


class InventoryPage:
    def __init__(self, page: Page) -> None:
        # locators
        self.page = page
        self.title = page.locator('[data-test="title"]')

        # sort container
        self.sort_dropdown = page.locator('[data-test="product-sort-container"]')
        self.sort_options = self.sort_dropdown.locator("option")

        # inventory items
        self.inventory_items = page.locator('[data-test="inventory-item"]')
        self.inventory_item_names = self.inventory_items.locator(
            '[data-test="inventory-item-name"]'
        )
        self.inventory_item_prices = self.inventory_items.locator(
            '[data-test="inventory-item-price"]'
        )
        self.inventory_item_descriptions = self.inventory_items.locator(
            '[data-test="inventory-item-description"]'
        )

        # inventory add and remove buttons
        self.inventory_item_add_to_cart_buttons = self.inventory_items.locator(
            'button[data-test^="add-to-cart"]'
        )
        self.inventory_item_remove_from_cart_buttons = self.inventory_items.locator(
            'button[data-test^="remove"]'
        )

        # cart icon and badge
        self.cart_icon = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')

    # Methods
    # sort products by name (az, za, lohi, highlow)
    def sort_products_by(self, sort_option: str):
        self.sort_dropdown.select_option(sort_option)

    # find product item by text
    def find_product_item_by_text(self, product_name: str):
        return self.inventory_item_names.get_by_text(product_name)

    # add product to cart
    def add_product_to_cart(self, product_name: str) -> None:
        product_card = self.inventory_items.filter(has_text=product_name)
        product_card.locator("button[data-test^='add-to-cart']").click()

    # remove product from cart
    def remove_product_from_cart(self, product_name: str) -> None:
        product_card = self.inventory_items.filter(has_text=product_name)
        product_card.locator("button[data-test^='remove']").click()

    def click_cart_icon(self) -> CartPage:
        self.cart_icon.click()
        return CartPage(self.page)

    # Getter methods (returning locators)
    def get_title(self) -> str:
        return self.title.inner_text()

    def get_cart_count(self) -> int:
        if self.cart_badge.count() == 0:
            return 0
        return int(self.cart_badge.inner_text())

    def get_sort_dropdown(self) -> list[str]:
        return self.sort_options.evaluate_all(
            "options => options.map(option => option.value)"
        )

    def get_product_count(self) -> int:
        return self.inventory_items.count()

    def get_selected_sort_option(self) -> str:
        return self.sort_dropdown.input_value()

    def get_item_names(self):
        return self.inventory_item_names.all_text_contents()

    def get_item_descriptions(self):
        return self.inventory_item_descriptions.all_text_contents()


