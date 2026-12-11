from playwright.sync_api import Page
from pages.InventoryPage import InventoryPage

class LoginPage:

    # init
    def __init__(self, page: Page) -> None:
        # locators
        self.page = page
        self.username = page.locator('[data-test="username"]')
        self.password = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        # credential section locators
        self.login_credentials = page.locator('[data-test="login-credentials"]')
        self.login_password = page.locator('[data-test="login-password"]')
        self.error_message = page.locator('[data-test="error"]')

        # Methods

    def open(self) -> None:
        self.page.goto("/")

    def login_standard_user(self) -> InventoryPage:
        self.username.fill("standard_user")
        self.password.fill("secret_sauce")
        self.login_button.click()
        return InventoryPage(self.page)

    def login_user(self, username: str, password: str) -> InventoryPage:
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
        return InventoryPage(self.page)

    # NO ASSERTS

    # getters are used to perform actions on the page and they have a return value
    def get_login_credentials(self) -> str:
        return self.login_credentials.text_content()

    def get_login_password(self) -> str:
        return self.login_password.text_content()

    def get_error_message(self) -> str:
        return self.error_message.text_content()
   
