from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page) -> None:
      self.page = page
      self.title = page.locator('[data-test="header-title"]')

    def get_title(self) -> str:
        return self.title.text_content()