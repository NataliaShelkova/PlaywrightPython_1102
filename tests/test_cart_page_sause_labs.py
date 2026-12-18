import pytest
from playwright.sync_api import Page
from pages.LoginPage import LoginPage
from pages.InventoryPage import InventoryPage
from pages.CartPage import CartPage


def test_cart_page_loads(page: Page):
    # Arrange
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login_standard_user()
    # Act
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    cart_page = inventory_page.click_cart_icon()
    # Assert
    assert cart_page.get_page_title() == "Your Cart"


def test_add_item_to_cart_and_check_cart_items_count(page: Page):
    # Arrange
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login_standard_user()
    # Act
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    cart_page = inventory_page.click_cart_icon()
    # Assert
    assert cart_page.get_cart_items_count() == 1


def test_add_item_to_cart_and_remove_it(page: Page):
    # Arrange
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login_standard_user()
    # Act
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    cart_page = inventory_page.click_cart_icon()
    # Assert
    assert cart_page.get_cart_items_count() == 1
    # Act
    cart_page.click_remove_item("Sauce Labs Backpack")
    # Assert
    assert cart_page.get_cart_items_count() == 0


def test_add_two_items_to_cart_and_check_cart_items_count(page: Page):
    # Arrange
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login_standard_user()
    # Act
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.add_product_to_cart("Sauce Labs Bike Light")
    cart_page = inventory_page.click_cart_icon()
    # Assert
    assert cart_page.get_cart_items_count() == 2

def test_add_two_items_to_cart_and_remove_one_item(page: Page):
    # Arrange
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login_standard_user()
    # Act
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.add_product_to_cart("Sauce Labs Bike Light")
    cart_page = inventory_page.click_cart_icon()
    # Assert
    assert cart_page.get_cart_items_count() == 2
    cart_page.click_remove_item("Sauce Labs Backpack")
    # Assert
    assert cart_page.get_cart_items_count() == 1
    assert cart_page.get_cart_items() == ["Sauce Labs Bike Light"]


def test_add_all_items_to_cart_and_check_cart_items_count(page: Page):
    # Arrange
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login_standard_user()
    # Act
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.add_product_to_cart("Sauce Labs Bike Light")
    inventory_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
    inventory_page.add_product_to_cart("Sauce Labs Fleece Jacket")
    inventory_page.add_product_to_cart("Sauce Labs Onesie")
    cart_page = inventory_page.click_cart_icon()
    # Assert
    assert cart_page.get_cart_items_count() == 5