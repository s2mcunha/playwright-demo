# Playwright Demo

This project demonstrates web automation testing using [Playwright](https://playwright.dev/python/) with Python, following the Page Object Model (POM) pattern. The tests cover navigation through the menu of the [QA Testing Hub](https://www.qatesthub.info/) website.

## Project Structure

```
playwright-demo/
├── Pages/
│   └── menu_page.py        # Page Object for the navigation menu
├── Tests/
│   └── test_navigation.py  # Automated navigation tests
├── report.html             # HTML test report (generated)
├── requirements.txt        # Project dependencies
└── ...
```

## Prerequisites

- Python 3.8+
- [pip](https://pip.pypa.io/en/stable/)
- Browsers supported by Playwright

## Installation

1. **Clone the repository**  
   ```sh
# Playwright Demo

This project demonstrates web automation testing using [Playwright](https://playwright.dev/python/) with Python, following the Page Object Model (POM) pattern. The tests cover navigation through the menu of the [QA Testing Hub](https://www.qatesthub.info/) website.

## Project Structure

```
playwright-demo/
├── Pages/
│   └── menu_page.py        # Page Object for the navigation menu
├── Tests/
│   └── test_navigation.py  # Automated navigation tests
├── report.html             # HTML test report (generated)
├── requirements.txt        # Project dependencies
└── ...
```

## Prerequisites

- Python 3.8+
- [pip](https://pip.pypa.io/en/stable/)
- Browsers supported by Playwright

## Installation

1. **Clone the repository**  
   ```sh
   git clone <repository-url>
   cd playwright-demo
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```sh
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers:**
   ```sh
   python -m playwright install
   ```

## Running the Tests

To run all tests:
```sh
pytest
```

To run a specific test file:
```sh
pytest Tests/test_navigation.py
```

## Generating an HTML Report

To generate an HTML report of the test results:
```sh
pytest --html=report.html --self-contained-html
```
The `report.html` file will be created in the project root. Open it in your browser to view the test results.

## Test Structure

- Tests are located in `Tests/test_navigation.py` and use the Playwright `page` fixture.
- The `MenuPage` Page Object encapsulates navigation menu actions.
- Each test validates that clicking a menu item displays the correct page heading.

## Notes

- For step-by-step logs, add logging statements (e.g., `logging.info()`) in your Page Object methods or test functions.
- The default pytest-html report shows only test results, not detailed Playwright action logs.

## References

- [Playwright Python Documentation](https://playwright.dev/python/)
- [pytest](https://docs.pytest.org/)   cd playwright-demo
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```sh
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers:**
   ```sh
   python -m playwright install
   ```

## Running the Tests

To run all tests:
```sh
pytest
```

To run a specific test file:
```sh
pytest Tests/test_navigation.py
```

## Generating an HTML Report

To generate an HTML report of the test results:
```sh
pytest --html=report.html --self-contained-html
```
The `report.html` file will be created in the project root. Open it in your browser to view the test results.

## Test Structure

- Tests are located in `Tests/test_navigation.py` and use the Playwright `page` fixture.
- The `MenuPage` Page Object encapsulates navigation menu actions.
- Each test validates that clicking a menu item displays the correct page heading.

## Notes

- For step-by-step logs, add logging statements (e.g., `logging.info()`) in your Page Object methods or test functions.
- The default pytest-html report shows only test results, not detailed Playwright action logs.

## References

- [Playwright Python Documentation](https://playwright.dev/python/)
- [pytest](https://docs.pytest.org/)