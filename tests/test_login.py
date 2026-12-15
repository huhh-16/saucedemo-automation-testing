
from playwright.sync_api import expect


# TC01: Successful login
def test_valid_login(page):

    page.goto("https://www.saucedemo.com/")

    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")

    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(page.get_by_text("Products")).to_be_visible()
    expect(page.locator(".inventory_item")).to_have_count(6)

    page.screenshot(path="screenshots/valid_login.png")


# TC02: Locked-out user
def test_locked_out_user(page):

    page.goto("https://www.saucedemo.com/")

    page.get_by_placeholder("Username").fill("locked_out_user")
    page.get_by_placeholder("Password").fill("secret_sauce")

    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url("https://www.saucedemo.com/")

    error = page.locator('[data-test="error"]')

    expect(error).to_be_visible()
    expect(error).to_contain_text("locked out")

    page.screenshot(path="screenshots/locked_out_login.png")


# TC03: Incorrect password
def test_invalid_password(page):

    page.goto("https://www.saucedemo.com/")

    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("incorrect_password")

    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url("https://www.saucedemo.com/")

    error = page.locator('[data-test="error"]')

    expect(error).to_be_visible()

    expect(error).to_contain_text(
        "Username and password do not match"
    )

    page.screenshot(path="screenshots/invalid_password.png")

