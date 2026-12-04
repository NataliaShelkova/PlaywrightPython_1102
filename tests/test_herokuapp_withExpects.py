import re
from pathlib import Path

from playwright.sync_api import Page, expect


def test_basic_element(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    expect(page.get_by_role("button", name="Add Element")).to_be_visible()
    page.get_by_role("button", name="Add Element").click()
    expect(page.get_by_role("button", name="Delete")).to_be_visible()
    page.get_by_role("button", name="Add Element").click()
    expect(page.get_by_role("button", name="Delete").nth(1)).to_be_visible()
    page.get_by_role("button", name="Add Element").click()
    expect(page.get_by_role("button", name="Delete").nth(2)).to_be_visible()
    page.get_by_role("button", name="Delete").nth(2).click()
    page.get_by_role("button", name="Delete").nth(1).click()
    page.get_by_role("button", name="Delete").click()
    expect(page.get_by_role("button", name="Add Element")).to_be_visible()

def test_basic_element_opt(page: Page) -> None:
    delete_button = page.get_by_role("button", name="Delete")
    add_element_button = page.get_by_role("button", name="Add Element")  

    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    add_element_button.click()
    expect(delete_button).to_be_visible()
    add_element_button.click()
    expect(delete_button.nth(1)).to_be_visible()
    add_element_button.click()
    expect(delete_button.nth(2)).to_be_visible()
    delete_button.nth(2).click()
    delete_button.nth(1).click()
    delete_button.click()
    expect(add_element_button).to_be_visible()
    expect(delete_button).to_have_count(0)

def test_basic_elements_with_loops(page: Page) -> None:
    delete_button = page.get_by_role("button", name="Delete")
    add_element_button = page.get_by_role("button", name="Add Element")

    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    expect(add_element_button).to_be_visible()
    add_element_button.click()
    expect(delete_button).to_be_visible()

    add_element_button.click()
    expect(delete_button.nth(1)).to_be_visible()

    while delete_button.count() > 0:
        delete_button.first.click()


def test_fill_and_press_enter(page: Page) -> None:
    username = page.get_by_role("textbox", name="Username")
    password = page.get_by_role("textbox", name="Password")
    login_button = page.get_by_role("button", name="Login")

    page.goto("https://the-internet.herokuapp.com/login")
    username.fill("tomsmith")
    password.fill("SuperSecretPassword!")
    login_button.click()
    expect(
        page.get_by_role("heading", name="Welcome to the Secure Area.")
    ).to_be_visible()

def test_checkbox(page: Page) -> None:
    checkbox1 = page.get_by_role("checkbox").first
    checkbox2 = page.get_by_role("checkbox").last
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox1.check()
    checkbox2.uncheck()
    expect(checkbox1).to_be_checked()
    expect(checkbox2).to_be_checked(checked=False)

def test_example_dropdown(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/dropdown")
    page.locator("#dropdown").select_option("1")
    expect(page.locator("#dropdown")).to_be_visible()
    page.locator("#dropdown").select_option("2")
    expect(page.locator("#dropdown")).to_be_visible()

def test_example_dropdown_optimized(page: Page) -> None:   
    dropdown = page.locator("#dropdown")
    page.goto("https://the-internet.herokuapp.com/dropdown")
    dropdown.select_option("1")
    expect(dropdown). to_be_visible()
    dropdown.select_option("2")
    expect(dropdown). to_be_visible()

def test_file_upload(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/upload")
    page.locator("#file-upload").click()
    page.locator("#file-upload").set_input_files("test_data/example.txt")
    page.get_by_role("button", name="Upload").click()
    expect(page.get_by_text("example.txt")).to_be_visible()

def test_example_hovers(page: Page) -> None: # original code from codegen 
    page.goto("https://the-internet.herokuapp.com/hovers")
    page.get_by_role("img", name="User Avatar").first.hover()
    expect(page.get_by_role("heading", name="name: user1")).to_be_visible()
    page.get_by_role("img", name="User Avatar").nth(1).hover()
    expect(page.get_by_role("heading", name="name: user2")).to_be_visible()
    page.get_by_role("img", name="User Avatar").nth(2).hover()
    expect(page.get_by_role("heading", name="name: user3")).to_be_visible()

#hovers mine 
def test_example_hovers(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/hovers")

    # Declare variables
    avatars = page.get_by_role("img", name="User Avatar")

    user1 = page.get_by_role("heading", name="name: user1")
    user2 = page.get_by_role("heading", name="name: user2")
    user3 = page.get_by_role("heading", name="name: user3")

    # Hover over first avatar
    avatars.first.hover()
    expect(user1).to_be_visible()

    # Hover over second avatar
    avatars.nth(1).hover()
    expect(user2).to_be_visible()

    # Hover over third avatar
    avatars.nth(2).hover()
    expect(user3).to_be_visible()

#drag and drop mine 
def test_drag_and_drop(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/drag_and_drop")

    # Declare variables
    column_a = page.locator("#column-a")
    column_b = page.locator("#column-b")

    # Verify initial positions
    expect(column_a).to_contain_text("A")
    expect(column_b).to_contain_text("B")

    # Drag column A and drop it onto column B
    column_a.drag_to(column_b)

    # Verify boxes are swapped
    expect(column_a).to_contain_text("B")
    expect(column_b).to_contain_text("A")

 #hovers
def test_hover(page: Page) -> None:
    hover_image = page.get_by_role("img").first
    page.goto("https://the-internet.herokuapp.com/hovers")
    hover_image.hover()
    expect(hover_image).to_be_visible()
    hover_image.click()
    expect(hover_image).to_be_visible()

# drag and drop
def test_drag_and_drop(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/drag_and_drop")
    a = page.locator("#column-a")
    b = page.locator("#column-b")
    a.drag_to(b)
    expect(a).to_have_text("B")
    b.drag_to(a)
    expect(a).to_have_text("A")

  
