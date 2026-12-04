from playwright.sync_api import Page
 
 
def test_firstcase(page: Page):
    page.goto("https://www.saucedemo.com/")

from playwright.sync_api import Page, expect


def test_example_codegen(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("[data-test=\"username\"]").click()
    page.locator("[data-test=\"username\"]").fill("standard_user")
    page.locator("[data-test=\"password\"]").click()
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator("[data-test=\"login-button\"]").click()    

