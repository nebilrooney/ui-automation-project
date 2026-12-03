import pytest
from pages.login_page import LoginPage


def test_login_with_pom(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert page.url.endswith("inventory.html")


@pytest.mark.parametrize("password", [
    "wrong123",
    "123456",
    "incorrect"
])
def test_login_wrong_password(page, password):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", password)

    error_message = page.locator("[data-test='error']").inner_text()

    assert "Username and password do not match" in error_message

@pytest.mark.parametrize("username", [
    "wrong_user",
    "unknown_user",
    "invalid_user"
])


def test_login_wrong_username(page, username):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login(username, "secret_sauce")

    error_message = page.locator("[data-test='error']").inner_text()

    assert "Username and password do not match" in error_message



def test_login_empty_fields(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("", "")

    error_message = page.locator("[data-test='error']").inner_text()

    assert "Username is required" in error_message


def test_login_empty_password(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "")

    error_message = page.locator("[data-test='error']").inner_text()

    assert "Password is required" in error_message



def test_login_empty_username(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("", "secret_sauce")

    error_message = page.locator("[data-test='error']").inner_text()

    assert "Username is required" in error_message


def test_login_locked_out_user(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    error_message = page.locator("[data-test='error']").inner_text()

    assert "Sorry, this user has been locked out" in error_message

   