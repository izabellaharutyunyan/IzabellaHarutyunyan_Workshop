from selenium.webdriver.common.by import By
import logging

class DuckDuckGoResultPage:
    
    link_divs = (By.XPATH, '//a[@class="eVNpHGjtxRBq_gLOfGDr LQNqh2U1kzYxREs65IJu"]')
    search_input = (By.ID,'search_form_input')
    no_results = (By.XPATH, '//span[contains(., "No results found for")]')


    def __init__(self, browser):
        self.browser = browser

    def no_results_message(self):
        logging.info("Checking no results message")
        return self.browser.find_element(*self.no_results)

    def link_div_count(self):
        link_divs = self.browser.find_elements(*self.link_divs)
        count = len(link_divs)
        logging.info(f"Search results count: {count}")
        return count    

    # def search_input_value(self):
    #     search_input = self.browser.find_element(*self.search_input)
    #     return search_input.get_attribute('value')
            
