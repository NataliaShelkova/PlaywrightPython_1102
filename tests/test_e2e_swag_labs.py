
import pytest
from playwright.sync_api import Page

@pytest.mark.parametrize(
    "username, password",
    [
        ("standard_user", "secret_sauce"),
        ("locked_out_user", "secret_sauce"),
        ("performance_glitch_user", "secret_sauce"),
    ],
)
def test_e2e_swag_labs_with_parametrization(
    page: Page, username: str, password: str
) -> None:

    page.goto("https://www.saucedemo.com/")

    page.locator('[data-test="username"]').fill(username)
    page.locator('[data-test="password"]').fill(password)
    page.locator('[data-test="login-button"]').click()

    if username == "locked_out_user":
        error_message = page.locator('[data-test="error"]').inner_text()

        assert error_message == (
            "Epic sadface: Sorry, this user has been locked out."
        )
        return

    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="checkout"]').click()

    page.locator('[data-test="firstName"]').fill("Testing")
    page.locator('[data-test="lastName"]').fill("Test")
    page.locator('[data-test="postalCode"]').fill("12345")

    page.locator('[data-test="continue"]').click()
    page.locator('[data-test="finish"]').click()

    confirmation_message = page.locator(
        '[data-test="complete-header"]'
    ).inner_text()

    assert confirmation_message == "Thank you for your order!"

