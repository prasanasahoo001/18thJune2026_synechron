import json
from playwright.sync_api import Playwright, sync_playwright
import pytest

filepath = "C:\\Playwright_Python\\Advance session_Playwright_2026\\APItesting_2026\\grocery_api\\data_global.json"

@pytest.fixture(scope="session")
def playwright():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="function")
def before_each_test(playwright: Playwright):
    # Load the global data from the JSON file
    with open(filepath, "r") as file:
        data = json.load(file)
    request = playwright.request.new_context(base_url=data["base_url"])
    yield request
    request.dispose()  # Dispose of the request context after each test