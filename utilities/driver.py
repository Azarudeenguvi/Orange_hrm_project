from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.options import Options as Chromeoptions
from selenium.webdriver.firefox.options import Options as Firefoxoptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from config.config import config

class DriverManager:
    def getdriver(self):
        browser=config.browser.lower()
        headless=config.Headless

        if browser=='chrome':
            options=Chromeoptions()
            options.add_argument('--incognito')
            options.add_argument('--start-maximized')
            driver=webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()),options=options)

        elif browser=='firefox':
            options = Firefoxoptions()
            options.add_argument('--incognito')
            options.add_argument('--start-maximized')
            driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=options)

        else:
            raise Exception("Browser not supported")

        return driver


