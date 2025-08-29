# pages/menu_page.py

from playwright.sync_api import Page, expect

class MenuPage:
    """Page Object for interacting with the top navigation menu."""

    def __init__(self, page: Page):
        # Store the Playwright 'page' instance for later use
        self.page = page

    def goto(self, url: str):
        """Navigate to the base URL."""
        self.page.goto(url)

    def click_menu(self, menu_name: str):
        """
        Click a menu item by name.
        Example: 'Home', 'News', 'E-books', etc.
        """
        self.page.click(f"xpath=//a[normalize-space()='{menu_name}']")

    def verify_page_contains(self, text: str):
        """
        Verify that the given text is visible in a heading on the page.
        """
        expect(
            self.page.locator("h1, h2, h3, h4, h5, h6", has_text=text)
        ).to_be_visible()