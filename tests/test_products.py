from pages.login_page import LoginPage
from playwright.sync_api import expect


def test_products_count(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    products = page.locator(".inventory_item")

    expect(products).to_have_count(6)


def test_product_name(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    product = page.get_by_text("Sauce Labs Backpack")

    expect(product).to_be_visible()

