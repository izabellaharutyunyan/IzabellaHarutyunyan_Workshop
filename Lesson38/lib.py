from selenium import webdriver
import config 

class Helper:

    def browser(self):
        options = webdriver.ChromeOptions()
        options.add_argument('--headless=new')
        options.add_argument('--window-size=1920,1080')
        browser = webdriver.Chrome(options=options)
        return browser

    def navigate_to_page(self, browser):
        browser.get(config.url)
        
    def close_browser(self, browser):
        if browser:
            browser.quit()
