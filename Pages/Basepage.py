from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from utilities.waits import Waits
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self,driver):
        self.driver=driver
        self.waits=Waits(driver)

    def enter_text(self,locator,text):
        enter_text=self.waits.wait_for_visible(locator)
        enter_text.clear()
        enter_text.send_keys(text)

    def click(self,locator):
        self.waits.wait_for_click(locator).click()

    def isdisplayed(self,locator):
        return self.waits.wait_for_visible(locator).is_displayed()

    def isenabled(self,locator):
        return self.waits.wait_for_click(locator).is_enabled()

    def get_text(self,locator):
        element=self.waits.wait_for_visible(locator)
        return element.text

    def url_validation(self,text):
        try:
            self.waits.wait_for_url_contains(text)
            return True
        except:
            return False

    def open_url(self,url):
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    def is_clickable(self,locator):
            self.waits.wait_for_click(locator)

    def scroll_to(self,locator):
        actions=ActionChains(self.driver)
        actions.scroll_to_element(locator).perform()

    def type_enter(self):
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

    def find_elements_(self,locator):
        return self.driver.find_elements(*locator)


