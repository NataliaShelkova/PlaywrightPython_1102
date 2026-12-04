import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")#navigate 
    page.locator("[data-test=\"username\"]").click() #located the username field 
    page.locator("[data-test=\"username\"]").fill("standard_user") #act or interact (by filling in the username)
    page.locator("[data-test=\"password\"]").click()
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator("[data-test=\"login-button\"]").click()
    expect(page.locator("[data-test=\"title\"]")).to_be_visible() #assert or checking that locator is present on the page 
