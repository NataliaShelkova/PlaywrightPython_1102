from playwright.sync_api import Page
from pages.LoginPage import LoginPage
from pages.InventoryPage import InventoryPage
from pages.CartPage import CartPage
import pytest

# login using login PO
# test product sort options
# assert option was selected


# parametrize the sort options
@pytest.mark.parametrize(
    "sort_options",
    [
        ("az"),
        ("za"),
        ("lohi"),
        ("hilo"),
    ],
)
def test_product_sort(page: Page, sort_options: str):
    # Arrange
    login_page = LoginPage(page)
    login_page.open()
    # Act - storing the inventory page in a variable
    inventory_page = login_page.login_standard_user()

    # click on the sort dropdown and select the sort option
    inventory_page.sort_products_by(sort_options)
    # assert that the sort option was selected
    assert inventory_page.get_selected_sort_option() == sort_options

def test_sort_dropdown_count_and_values(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login_standard_user()
    sort_dropdown_options = inventory_page.get_sort_dropdown()
    # assert
    assert len(sort_dropdown_options) == 4
    # assert #2
    assert sort_dropdown_options == ["az", "za", "lohi", "hilo"]

   

# add backpack to cart and assert cart badge is 1
def test_add_backpack_to_cart_and_assert_cart_badge_is_1(page: Page):
    # Arrange
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login_standard_user()

    # Act
    inventory_page.add_product_to_cart("Sauce Labs Backpack")

    # Assert
    assert inventory_page.get_cart_count() == 1

    #go to cart page and assert the cart items are the same as the added product 
def test_go_to_cart_page_and_assert_cart_items_are_the_same_as_the_added_product(page: Page):
    # Arrange
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login_standard_user()

    # Act
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    #go to cart page and assert the cart items are the same as the added product 
    cart_page = inventory_page.click_cart_icon()
    assert cart_page.get_page_title() == "Your Cart"
    assert cart_page.get_cart_items_count() == 1
    assert cart_page.get_cart_items()[0] == "Sauce Labs Backpack"
    