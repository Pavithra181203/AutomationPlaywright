import pytest
from playwright.sync_api import sync_playwright, expect

class TestLevelupTesting:

    def setup_method(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.page.goto("https://automationexercise.com/login")

    def test_verify_valid_login(self):
        # Enter email
        self.page.fill("input[data-qa='login-email']", "paviramesh1812@gmail.com")

        # Enter password
        self.page.fill("input[data-qa='login-password']", "Pavi1812@")

        # Click login button
        self.page.click("button[data-qa='login-button']")

        # Wait for "Logged in as" and verify
        logged_in = self.page.locator("//a[contains(text(),'Logged in as')]")
        logged_in.wait_for(state="visible", timeout=10000)

        logged_in_text = logged_in.text_content()
        assert "Logged in as" in logged_in_text, "Login failed"

    def test_verify_product_search(self):
        # Click Products tab
        self.page.click("//a[@href='/products']")

        # Wait for search box
        self.page.locator("#search_product").wait_for(state="visible", timeout=10000)

        # Enter product name
        self.page.fill("#search_product", "saree")

        # Click Search button
        self.page.click("#submit_search")

        # Wait for search results and verify
        searched_products = self.page.locator("//h2[contains(text(),'Searched Products')]")
        searched_products.wait_for(state="visible", timeout=10000)

        assert searched_products.is_visible(), "Search results are not displayed"
        print("Search for Saree completed successfully")

    def teardown_method(self):
        self.page.close()
        self.context.close()
        self.browser.close()
        self.playwright.stop()