from Pages.search import DuckDuckGoSearchPage
from Pages.result import DuckDuckGoResultPage
from TestData import data
import time
import logging


def test_negative(browser):

    
    logging.info("Negative test started")


    # Search for the phrase
    search_page = DuckDuckGoSearchPage(browser)
    logging.info(f"Searching for: {data.search_text}")
    search_page.search(data.search_text)
    time.sleep(2)

    # Verify that results appear
    result_page = DuckDuckGoResultPage(browser)

    link_count = result_page.link_div_count()
    logging.info(f"Number of search results: {link_count}")

    assert link_count == 0, "Results were found"
    logging.info("No search results were found")
    assert result_page.no_results_message().is_displayed(), "No results message is not displayed"

    browser.save_screenshot("no_results_page.png")

    logging.info("No results message is displayed")
    logging.info("Negative test passed!")

  
