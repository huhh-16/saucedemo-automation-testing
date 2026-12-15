from playwright.sync_api import expect
def test_checkout_information_page(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    logged_in_page.get_by_role(
        "button", name="Checkout"
    ).click()

    expect(logged_in_page).to_have_url(
        "https://www.saucedemo.com/checkout-step-one.html"
    )

    expect(
        logged_in_page.get_by_text("Checkout: Your Information")
    ).to_be_visible()

def test_checkout_with_valid_information(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    logged_in_page.get_by_role("button", name="Checkout").click()

    logged_in_page.get_by_placeholder("First Name").fill("ABC")
    logged_in_page.get_by_placeholder("Last Name").fill("XYZ")
    logged_in_page.get_by_placeholder("Zip/Postal Code").fill("44600")

    logged_in_page.get_by_role("button", name="Continue").click()

    expect(logged_in_page).to_have_url(
        "https://www.saucedemo.com/checkout-step-two.html"
    )

    expect(
        logged_in_page.get_by_text("Checkout: Overview")
    ).to_be_visible()

def test_checkout_missing_first_name(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    logged_in_page.get_by_role("button", name="Checkout").click()

    logged_in_page.get_by_placeholder("Last Name").fill("Shrestha")
    logged_in_page.get_by_placeholder("Zip/Postal Code").fill("44600")

    logged_in_page.get_by_role("button", name="Continue").click()

    expect(
        logged_in_page.locator("[data-test='error']")
    ).to_contain_text("First Name is required")

def test_checkout_missing_last_name(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    logged_in_page.get_by_role("button", name="Checkout").click()

    logged_in_page.get_by_placeholder("First Name").fill("Aneesh")
    logged_in_page.get_by_placeholder("Zip/Postal Code").fill("44600")

    logged_in_page.get_by_role("button", name="Continue").click()

    expect(
        logged_in_page.locator("[data-test='error']")
    ).to_contain_text("Last Name is required")

def test_checkout_missing_postal_code(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    logged_in_page.get_by_role("button", name="Checkout").click()

    logged_in_page.get_by_placeholder("First Name").fill("Aneesh")
    logged_in_page.get_by_placeholder("Last Name").fill("Shrestha")

    logged_in_page.get_by_role("button", name="Continue").click()

    expect(
        logged_in_page.locator("[data-test='error']")
    ).to_contain_text("Postal Code is required")

def test_checkout_order_summary(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    logged_in_page.get_by_role("button", name="Checkout").click()

    logged_in_page.get_by_placeholder("First Name").fill("ABC")
    logged_in_page.get_by_placeholder("Last Name").fill("XYZ")
    logged_in_page.get_by_placeholder("Zip/Postal Code").fill("44600")

    logged_in_page.get_by_role("button", name="Continue").click()

    expect(
        logged_in_page.get_by_text("Checkout: Overview")
    ).to_be_visible()

    expect(
        logged_in_page.locator(".inventory_item_name")
    ).to_have_text("Sauce Labs Backpack")

    expect(
        logged_in_page.locator(".inventory_item_price")
    ).to_have_text("$29.99")

def test_checkout_total_calculation(logged_in_page):
    product = logged_in_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role("button", name="Add to cart").click()

    logged_in_page.locator(".shopping_cart_link").click()

    logged_in_page.get_by_role("button", name="Checkout").click()

    logged_in_page.get_by_placeholder("First Name").fill("ABC")
    logged_in_page.get_by_placeholder("Last Name").fill("XYZ")
    logged_in_page.get_by_placeholder("Zip/Postal Code").fill("44600")

    logged_in_page.get_by_role("button", name="Continue").click()

    expect(
        logged_in_page.locator(".summary_subtotal_label")
    ).to_have_text("Item total: $29.99")

    expect(
        logged_in_page.locator(".summary_tax_label")
    ).to_have_text("Tax: $2.40")

    expect(
        logged_in_page.locator(".summary_total_label")
    ).to_have_text("Total: $32.39")