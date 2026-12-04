# UI Automation Testing Project

## Overview

This project contains automated UI tests for the SauceDemo website using Python, Playwright, and Pytest.

The project follows the Page Object Model (POM) design pattern to organize page interactions and improve test maintainability.

## Tools & Technologies

- Python
- Playwright
- Pytest
- pytest-playwright
- pytest-html
- Allure Reports
- GitHub Actions
- Page Object Model (POM)

## Project Structure

```text
ui-automation-project/
│
├── .github/
│ └── workflows/
│ └── tests.yml
│
├── pages/
│ ├── cart_page.py
│ ├── checkout_page.py
│ ├── login_page.py
│ └── products_page.py
│
├── tests/
│ ├── test_cart.py
│ ├── test_checkout.py
│ ├── test_login.py
│ └── test_products.py
│
├── allure-results/
├── report.html
├── requirements.txt
├── .gitignore
└── README.md
```

## Test Coverage

### Login Tests
- Valid login
- Invalid username and password
- Multiple invalid login scenarios using Pytest parametrization
- Empty username and password validation
- Locked-out user validation

### Products Tests
- Products count validation
- Product name validation

### Cart Tests
- Add product to cart
- Verify product in cart
- Remove product from cart
- Verify cart is empty after removal

### Checkout Tests
- Complete checkout process
- Verify successful order confirmation

## Test Reporting

- HTML test reports using pytest-html
- Allure test results and reports

## GitHub Actions

GitHub Actions is configured to run automated UI tests through the workflow in `.github/workflows/tests.yml`.

Allure report artifacts are generated and made available through workflow runs.

## Installation

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Run Tests

```bash
python -m pytest -v tests
```

## Generate Allure Results

```bash
python -m pytest --alluredir=allure-results
```

## Generate HTML Report

```bash
python -m pytest -v --html=report.html --self-contained-html tests
```

## Test Results

**16 tests passed successfully.**

