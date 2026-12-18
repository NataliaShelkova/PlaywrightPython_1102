
from playwright.sync_api import Page, expect
from pages.LoginPage import LoginPage
import pytest


@pytest.fixture
def inventory_page(page: Page):
    login_page = LoginPage(page)
    login_page.open()

    return login_page.login_standard_user()


def test_add_one_item_to_cart(inventory_page):

    # Arrange
    product_name = "Sauce Labs Backpack"

    # Act
    inventory_page.add_product_to_cart(product_name)

    # Assert
    assert inventory_page.get_cart_count() == 1


def test_add_multiple_items_to_cart(inventory_page):

    # Arrange
    products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    ]

    # Act
    for product in products:
        inventory_page.add_product_to_cart(product)

    # Assert
    assert inventory_page.get_cart_count() == 2


def test_cart_icon_displays_correct_count(inventory_page):

    # Arrange
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.add_product_to_cart("Sauce Labs Bike Light")

    # Assert
    expect(inventory_page.cart_badge).to_have_text("2")


def test_click_cart_icon_navigates_to_cart_page(inventory_page):

    # Arrange
    inventory_page.add_product_to_cart("Sauce Labs Backpack")

    # Act
    cart_page = inventory_page.click_cart_icon()

    # Assert
    expect(cart_page.page_title).to_have_text("Your Cart")
    assert cart_page.get_cart_items_count() == 1
