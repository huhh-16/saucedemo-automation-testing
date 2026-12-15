from playwright.sync_api import expect


def test_add_product_to_cart(logged_in_page):

    # Locate the Backpack product card
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    # Locate Add to cart button inside the product card
    add_button = product.get_by_role("button", name="Add to cart")

    # Click the button
    add_button.click()

    # Verify button changes to Remove
    expect(
        product.get_by_role("button", name="Remove")
    ).to_be_visible()

    # Verify cart badge displays 1
    cart_badge = logged_in_page.locator(".shopping_cart_badge")
    expect(cart_badge).to_have_text("1")


def test_remove_product_from_cart(logged_in_page):

    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    add_button = product.get_by_role(
        "button", name="Add to cart"
    )
    add_button.click()

    expect(
        product.get_by_role("button", name="Remove")
    ).to_be_visible()

    remove_button = product.get_by_role(
        "button", name="Remove"
    )
    remove_button.click()

    cart_badge = logged_in_page.locator(".shopping_cart_badge")
    expect(cart_badge).not_to_be_visible()

def test_verify_cart_contents(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    add_button = product.get_by_role("button", name="Add to cart")
    add_button.click()

    logged_in_page.locator(".shopping_cart_link").click()

    cart_product = logged_in_page.locator(".cart_item").filter(
        has_text="Sauce Labs Backpack"
    )

    expect(cart_product).to_be_visible()

def test_cart_item_quantity(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    cart_item = logged_in_page.locator(".cart_item")

    quantity = cart_item.locator(".cart_quantity")

    expect(quantity).to_have_text("1")

def test_continue_shopping(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    logged_in_page.get_by_role(
        "button", name="Continue Shopping"
    ).click()

    expect(logged_in_page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

def test_remove_product_from_cart_page(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    cart_item = logged_in_page.locator(".cart_item")

    cart_item.get_by_role("button", name="Remove").click()

    expect(cart_item).to_have_count(0)
    expect(
        logged_in_page.locator(".shopping_cart_badge")
    ).not_to_be_visible()

def test_empty_cart(logged_in_page):
    logged_in_page.locator(".shopping_cart_link").click()

    cart_items = logged_in_page.locator(".cart_item")

    expect(cart_items).to_have_count(0)

    expect(
        logged_in_page.locator(".shopping_cart_badge")
    ).not_to_be_visible()

