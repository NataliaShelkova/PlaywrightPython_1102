from playwright.sync_api import Page
from pages.LoginPage import LoginPage
from pages.InventoryPage import InventoryPage


def test_login_credentials(page: Page):
    login_page = LoginPage(page)
    #Act
    login_page.open()
    #Assert
    credentials = login_page.get_login_credentials()
    password = login_page.get_login_password()
#compare the expected values with the actual values 
    assert "standard_user" in credentials
    assert "secret_sauce" in password


# test succesful login with standard user
def test_login_successful(page: Page):
    # AAA
    login_page = LoginPage(page)
    login_page.open()
    login_page.login_standard_user()
    inventory_page = InventoryPage(page)
    inventory_page_title = inventory_page.get_title()
    assert "Products" == inventory_page_title
    assert "https://www.saucedemo.com/inventory.html" == page.url

