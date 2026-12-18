from playwright.sync_api import Page
from pages.LoginPage import LoginPage
from pages.InventoryPage import InventoryPage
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