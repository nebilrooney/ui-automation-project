class CheckoutPage:

    def __init__(self, page):
        self.page = page

    def fill_customer_information(self, first_name, last_name, postal_code):
        self.page.get_by_placeholder("First Name").fill(first_name)
        self.page.get_by_placeholder("Last Name").fill(last_name)
        self.page.get_by_placeholder("Zip/Postal Code").fill(postal_code)

    def continue_checkout(self):
        self.page.get_by_role("button", name="Continue").click()

    def finish_checkout(self):
        self.page.get_by_role("button", name="Finish").click()
