from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.checkout_title = page.locator('[data-test="title"]')

    def get_checkout_title(self) -> str:
        return self.checkout_title.text_content()