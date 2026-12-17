import pytest
from lib import Helper


@pytest.fixture
def browser():
    helper = Helper()
    browser = helper.browser()
    helper.navigate_to_page(browser)
    yield browser
    helper.close_browser(browser)