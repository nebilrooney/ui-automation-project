from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from playwright.sync_api import expect


def test_checkout_success(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    products = ProductsPage(page)
    products.add_first_product_to_cart()

    cart = CartPage(page)
    cart.open()
    cart.checkout()

    checkout = CheckoutPage(page)
    checkout.fill_customer_information("John", "Smith", "12345")
    checkout.continue_checkout()
    checkout.finish_checkout()

    expect(page.get_by_text("Thank you for your order!")).to_be_visible()

