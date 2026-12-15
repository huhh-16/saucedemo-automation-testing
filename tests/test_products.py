from playwright.sync_api import expect


def test_product_listing(logged_in_page):

    products = logged_in_page.locator(".inventory_item")

    # Verify six products are displayed
    expect(products).to_have_count(6)

    # Verify Products heading is visible
    expect(logged_in_page.get_by_text("Products", exact=True)).to_be_visible()

    # Verify Sauce Labs Backpack is visible
    expect(logged_in_page.get_by_text("Sauce Labs Backpack", exact=True)).to_be_visible()

def test_sort_price_low_to_high(logged_in_page):
        sort_dropdown = logged_in_page.locator(
            ".product_sort_container"
        )

        # Select Price (low to high)
        sort_dropdown.select_option("lohi")

        # Verify the selected sorting option
        expect(sort_dropdown).to_have_value("lohi")

        products = logged_in_page.locator(".inventory_item")

        # Verify the first product
        expect(
            products.first.locator(".inventory_item_name")
        ).to_have_text("Sauce Labs Onesie")

        # Verify the last product
        expect(
            products.last.locator(".inventory_item_name")
        ).to_have_text("Sauce Labs Fleece Jacket")


def test_sort_price_high_to_low(logged_in_page):
    sort_dropdown = logged_in_page.locator(
        ".product_sort_container"
    )

    # Select high to low
    sort_dropdown.select_option("hilo")

    # Verify sorting option
    expect(sort_dropdown).to_have_value("hilo")

    # Locate all products
    products = logged_in_page.locator(".inventory_item")

    # Verify first product
    expect(
        products.first.locator(".inventory_item_name")
    ).to_have_text("Sauce Labs Fleece Jacket")

    # Verify last product
    expect(
        products.last.locator(".inventory_item_name")
    ).to_have_text("Sauce Labs Onesie")

def test_sort_name_a_to_z(logged_in_page):

    sort_dropdown = logged_in_page.locator(
        ".product_sort_container"
    )

    # Select Name (A to Z)
    sort_dropdown.select_option("az")

    # Verify selected sorting option
    expect(sort_dropdown).to_have_value("az")

    # Locate all products
    products=logged_in_page.locator(".inventory_item")

    # Verify first product
    expect(
        products.first.locator(".inventory_item_name")
    ).to_have_text("Sauce Labs Backpack")

    # Verify last product
    expect(
        products.last.locator(".inventory_item_name")
    ).to_have_text("Test.allTheThings() T-Shirt (Red)")

def test_sort_name_z_to_a(logged_in_page):

    sort_dropdown = logged_in_page.locator(
        ".product_sort_container"
    )

    # Select Name (Z to A)
    sort_dropdown.select_option("za")

    # Verify selected sorting option
    expect(sort_dropdown).to_have_value("za")

    # Locate all products
    products=logged_in_page.locator(".inventory_item")

    # Verify first product
    expect(
        products.first.locator(".inventory_item_name")
    ).to_have_text("Test.allTheThings() T-Shirt (Red)")

    # Verify last product
    expect(
        products.last.locator(".inventory_item_name")
    ).to_have_text("Sauce Labs Backpack")



