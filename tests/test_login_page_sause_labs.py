from playwright.sync_api import Page
from pages.LoginPage import LoginPage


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

#test successfull login with standard user
def test_login_successfull(page: Page):
    #AAA
    login_page = LoginPage(page)
    login_page.open()
    login_page.login_standarduser()
    #Assert
    assert page.url == "https://www.saucedemo.com/inventory.html"