# tests/test_navigation.py

import pytest
from Pages.menu_page import MenuPage

# Base URL for the site under test
URL = "https://www.qatesthub.info/"

# Menu options and their expected text, just like in your Robot test
MENU_OPTIONS = {
    "Home": "QA Testing Hub",
    "News": "QA News",
    "E-books": "E-books",
    "Blog": "Blog",
    "Events": "Events",
    "Contact": "Contact Information",
}

@pytest.mark.parametrize("menu, expected_text", list(MENU_OPTIONS.items()))
def test_navigation_menu(page, menu, expected_text):
    """
    Test navigation using the MenuPage object.
    """

    # Create an instance of the Page Object
    menu_page = MenuPage(page)

    # Open the site
    menu_page.goto(URL)

    # Click the desired menu option
    menu_page.click_menu(menu)

    # Verify the expected text appears on the page
    menu_page.verify_page_contains(expected_text)
