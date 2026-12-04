import re
from playwright.sync_api import Page, expect

# def test_basicelements(page: Page) -> None:
#     page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
#     page.get_by_role("button", name="Add Element").click()
#     expect(page.get_by_role("button", name="Delete")).to_be_visible()
#     page.get_by_role("button", name="Add Element").click()
#     expect(page.get_by_role("button", name="Delete").nth(1)).to_be_visible()
#     page.get_by_role("button", name="Add Element").click()
#     expect(page.get_by_role("button", name="Delete").nth(2)).to_be_visible()
#     page.get_by_role("button", name="Delete").nth(2).click()
#     page.get_by_role("button", name="Delete").nth(1).click()
#     page.get_by_role("button", name="Delete").click()
#     expect(page.get_by_role("button", name="Add Element")).to_be_visible()


def test_basic_elements_optimized(page: Page) -> None:
    delete_button = page.get_by_role("button", name="Delete")
    add_element_button = page.get_by_role("button", name="Add Element")

    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")

    assert add_element_button.is_visible()
    add_element_button.click()
    # Testing the delete button is visible
    assert delete_button.is_visible()

    add_element_button.click()
    assert delete_button.nth(1).is_visible()
    add_element_button.click()
    assert delete_button.nth(2).is_visible()
    delete_button.nth(2).click()
    delete_button.nth(1).click()
    delete_button.click()
    assert add_element_button.is_visible()
    assert delete_button.count() == 0


def test_basic_elements_with_loops(page: Page) -> None:
    delete_button = page.get_by_role("button", name="Delete")
    add_element_button = page.get_by_role("button", name="Add Element")

    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    assert add_element_button.is_visible()
    add_element_button.click()
    assert delete_button.is_visible()

    add_element_button.click()
    assert delete_button.nth(1).is_visible()

    while delete_button.count() > 0:
        delete_button.first.click()

    assert add_element_button.is_visible()
    assert delete_button.count() == 0


def test_fill_and_press_enter(page: Page) -> None:
    username = page.get_by_role("textbox", name="Username")
    password = page.get_by_role("textbox", name="Password")
    login_button = page.get_by_role("button", name="Login")

    page.goto("https://the-internet.herokuapp.com/login")
    username.fill("tomsmith")
    password.fill("SuperSecretPassword!")
    login_button.click()
    assert page.get_by_role("heading", name="Welcome to the Secure Area.").is_visible()


def test_dropdown(page: Page) -> None:
    dropdown = page.get_by_role("combobox")
    page.goto("https://the-internet.herokuapp.com/dropdown")
    dropdown.select_option("Option 1")
    assert dropdown.input_value() == "1"
    dropdown.select_option("Option 2")
    assert dropdown.input_value() == "2"


def test_file_upload(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/upload")
    page.locator("#file-upload").click()
    page.locator("#file-upload").set_input_files("test_data/example.txt")
    page.get_by_role("button", name="Upload").click()
    assert page.get_by_text("example.txt").is_visible()


# hovers
def test_hover(page: Page) -> None:
    hover_image = page.get_by_role("img").first
    page.goto("https://the-internet.herokuapp.com/hovers")
    hover_image.hover()
    assert hover_image.is_visible()
    hover_image.click()
    assert hover_image.is_visible()


# drag and drop
def test_drag_and_drop(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/drag_and_drop")
    a = page.locator("#column-a")
    b = page.locator("#column-b")
    a.drag_to(b)
    assert a.text_content() == "B"
    b.drag_to(a)
    assert a.text_content() == "A"